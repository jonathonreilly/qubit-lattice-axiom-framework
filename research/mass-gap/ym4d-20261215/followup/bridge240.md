# PB240. Fast gauge rotations on either vertex parity of long Wilson bridges

28 December 2026 UTC. Use [PB239 §1](bridge239.md)'s pinned SU(2) Wilson law, $N=n+1\ge2$, $w_i=i(N-i)$, $\beta\ge4$, even spatial side $s\ge8$. Write $B$ for the positive weighted gradient generator on the interior and $D(F)=\langle F,BF\rangle$. Keep both pins arbitrary. All constants below are absolute.

For either vertex parity $p$ let $P_p$ be conditional expectation given the orbits under **independent** site gauges at every vertex of parity $p$ on every interior row. Use the true conditional density along each orbit. Then for every smooth real $F$,
$$
 \boxed{\quad\|(I-P_p)F\|^2\le a D(F),\qquad
 a=C\exp(C\sqrt{\beta\log(2\beta)})\frac{\log(2N)}{N}.\quad}       \tag{1}
$$
No bound on the number of sites or on the rarity of $F$ enters. For $\beta\asymp\log m$ and $n=\lfloor m/\sqrt{\beta}\rfloor$, a centered unit witness of cost $O(\beta)$ must thus have **squared** distance $m^{-1+o(1)}$ or smaller from each of the two subspaces separately.

On centered functions set $J_p=\|P_p B^{-1} P_p\|$ for the exact inverse at these pins. If $\gamma$ is the gap at these pins,
$$
                 J_p\le1/\gamma\le J_p+a.                       \tag{2}
$$
Indeed $\|P_p B^{-1/2}\|^2=J_p$. Apply this to $B^{1/2} F$ and add (1). Consequently on the stated logarithmic schedule, an upper $J_p\le(2\beta-1/100)^{-1}$ uniformly in the pins for even **one** parity suffices for PB239 (2) eventually, since $a=o(\beta^{-2})$. Equivalently test $\langle h,B^{-1}h\rangle$ just on centered unit sources invariant under that parity. This retains all derivatives in the inverse. The operator obtained by restricting the trial functions as well would give the inequality in the wrong direction.

## 1. Exact spin chains along a parity

The stars of vertices of parity $p$ partition spatial links. Orient all six links of a star outwards, inverting incoming links at every time. This preserves their round metrics and temporal pairings. At each row write these six quaternions as $g_i u_{i,l}$, $1\le l\le6$, taking $u_{i,1}=1$. This gives product Haar in $g_i$ and the five other $u$'s. Spatial action is independent of $g$. With the $u$'s fixed, the law is a product over stars, with one fixed-end chain per star. Indeed the temporal pairing on that star is
$$
 \operatorname{Re}\left(\bar g_i g_{i+1}\sum_l u_{i+1,l}\bar u_{i,l}\right).
$$
Write the sum as $c_i q_i$, $0\le c_i\le6$, $q_i$ unit, arbitrary at zeros. Right multiplication $z_i=g_i r_i$, $r_0=1$, $r_{i+1}=q_i r_i$, gives the law proportional to
$$
               \exp\left(\beta\sum_{i=0}^{N-1} c_i z_i\cdot z_{i+1}\right)
                                                                  \tag{3}
$$
on the product of unit three-spheres, with transformed fixed ends. The squared derivative in one $z_i$ costs at most six times the sum of the six squared link derivatives by Cauchy. Thus it suffices to prove (1) for the variance of a single chain. Tensorization follows by conditioning in succession, or decomposing by subsets of independent stars.

## 2. A uniform short-block estimate without a barrier

For $b\ge1$ free spins in (3) the unweighted Poincaré constant is at most $(C\beta b)^{Cb}$. First consider
$U=-\sum c_i z_i\cdot z_{i+1}$. At a local minimum
$$
       \lambda_i z_i=c_{i-1} z_{i-1}+c_i z_{i+1}
$$
for each free spin. Split at zero couplings. Within each component the vectors span at most two dimensions by the recurrence from the first two vectors, including an attached fixed end if present. On free indices let $M$ have diagonal $\lambda_i$ and off-diagonals $-c_i$ between successive spins. A common unit vector perpendicular to the component, multiplied by arbitrary scalar velocities $v_i$ on the free sites, gives second variation $v^t M v$. Thus $M$ is positive semidefinite. For any competing configuration $y$ with the same pins, expanding and using the unit lengths gives
$$
       U(y)-U(z)=\tfrac12\sum_{i,j\ {\rm free}} M_{ij}
                              (y_i-z_i)\cdot(y_j-z_j).
$$
Hence every local minimum is global.

The minimizers are connected. In a component with free spins the tridiagonal nullspace has dimension at most one, by the first row and recurrence. If nonzero take a spanning vector $v$ with $v_1\ne0$ in local indexing. The full set of minima there is $y_i=z_i+v_i h$ subject to unit lengths. For $v_i\ne0$ this means $2(z_i/v_i)\cdot h+|h|^2=0$. Subtract the first equation from the others. The resulting linear subspace has dimension at least two since the $z_i$ span at most two dimensions. On that subspace the first equation cuts out a sphere or a point, hence a connected set. Invertible components give singletons. Every nonempty strict sublevel of $U$ is therefore path connected. Each of its open components attains a minimum in its interior by minimizing on the closure, since boundary points have the threshold value. All such minima belong to the same component.

Here are dimension costs for the Poincaré estimate. In maximum round distance use product balls of radius $\rho=(1000\beta b)^{-1}$ centered on a net of size $L\le(C/\rho)^{3b}$, by separate sphere packings. On each ball enlarged to radius $5\rho$ the oscillation of $\beta U$ is at most one by the bound $12$ on each spin derivative. Haar probability on these enlarged balls has Poincaré constant at most $C\rho^2$ by tensorization and round normal coordinates on one small ball (bounded metric and density ratios to the Euclidean ball). Each small ball occupies at least $c^b$ of its own enlarged volume.

Connect each center to a fixed global minimum in the strict sublevel $U<U(\mathrm{center})+1/\beta$. Follow this path by centers of intersecting covering balls that meet it, erasing repetitions, ending at a fixed ball containing the minimum. There are at most $L$ centers. Successive small balls fit inside the first one's enlargement. The squared difference of their Haar averages is at most $C^b\rho^2$ times the enlarged Haar mean squared gradient, by subtracting the enlarged average. The same bound controls the local mean square about the first small average. Multiply these bounds by the initial small ball's Gibbs mass. Every enlargement used has $\beta U$ at most $\beta U(\mathrm{initial\ center})+2$, so the product is bounded by $C^b\rho^2$ times the full Gibbs gradient integral (equal small volumes, common normalizer). On the initial ball itself the normalized Gibbs and Haar densities differ by at most a constant. Telescope to the fixed last average by Cauchy and sum over the initial balls. The cost is at most $C^b L^3$ times the full energy. This proves the stated estimate uniformly even for antipodal pins and vanishing couplings.

## 3. Replacing the path through a moving interval

Let $K(u,v)$ be the integrated weight of any $d$ consecutive bonds of (3) with ends $u,v$. Then
$$
                     \max K/\min K\le R=\exp(3\pi^2\beta/d).
$$
Simultaneous rotations make the maximum at each fixed $u$ the global maximum. From a maximizing second end move to any other by left multiplication by $\exp(A)$ with $|A|\le\pi$ imaginary. In the integral change the $j$th spin by $\exp(tjA/d)$ on the left, $0\le t\le1$. Each exponent summand has second derivative at least $-6\beta\pi^2/d^2$ since relative rotations advance by $tA/d$. Differentiating the log integral adds a nonnegative variance, and its first derivative at zero vanishes. Integrate twice.

Take $1\le d<N$ and independent paths $X,Y$ of law (3). For $0\le k\le N-d$ use hybrids $Z_k$ with $Y$ through $k$, $X$ from $k+d$ on, filling the gap with the actual conditional bridge. Set $Z_0=X$ and $Z_{N-d}=Y$, which have the right laws. Each hybrid density relative to (3) is at most $R^2$. Indeed the prefix and suffix under (3) have joint law proportional to the product of their separate unjoined weights times $K(u,v)$. The density of the product of their actual marginals divided by this joint law equals the product of two one-sided integrals of $K$ divided by $K$ times its overall integral, using normalized unjoined weights.

Successive hybrids agree off $I_k=\{k+1,\ldots,k+d\}$. Subtract the same conditional mean under (3) given that exterior. Then
$$
 E(F(Z_{k+1})-F(Z_k))^2\le4R^2 E\operatorname{Var}(F\mid I_k^c)
 \le4R^2(C\beta d)^{Cd}\sum_{i\in I_k}E|\nabla_i F|^2 .
$$
For $t_k=\min_{i\in I_k}w_i$, $\sum_k1/t_k\le 2\sum_i1/w_i=4H_{N-1}/N$ by the two ends of each block, where $H_j=\sum_{i=1}^j1/i$. Telescope from $X$ to $Y$ by weighted Cauchy with $t_k$. Each site enters at most $d$ blocks. This gives the desired variance bound with coefficient $8d H_{N-1}R^2(C\beta d)^{Cd}/N$. Take $d=\lfloor\sqrt{\beta/\log(2\beta)}\rfloor$. For $N\le d$ just use §2 on $N-1$ spins and $\min w_i=N-1$. This proves (1).

## 4. Two tests of the remaining step

The single-link sum in [PB239b §2](twist239.md) cannot reproduce its obstruction at long length. Fix a spatial link, denote its quaternion at time $i$ by $a_i$ and let $F=\sum_{N/4\le i\le3N/4} f_i(a_i)$ with arbitrary smooth real functions, including zero. For $N\ge C\beta$,
$$
                   D(F)\ge (cN^2/\beta)\operatorname{Var} F .
$$
Indeed center each $f_i$ against probability Haar, with resulting Haar norm $b_i$. Normalize each kernel in (3) to be bistochastic against Haar by rotational invariance. Every consecutive block of $\ell=\lceil 3\pi^2\beta\rceil$ bonds has kernel between $e^{-1}$ and $e$ by §3. Subtract $e^{-1}$ times the constant kernel and normalize the remainder to a bistochastic kernel. Thus each such block contracts centered sup norms by $1-e^{-1}$. After reserving a first block, every $j$-bond kernel for $j\ge\ell$ differs from one uniformly by $C e^{-cj/\beta}$.

Given the star data, each $a_i$ is orthogonal linear in $z_i$. Its middle-half marginal has Haar density between $e^{-3}$ and $e^3$ by the two outer kernels divided by the full one. For $i<j$ in this half and $j-i\ge\ell$, multiply the three kernels of lengths $i,j-i,N-j$ and divide by the full one. The constant product contributes zero to the pairing of the centered readings, leaving at most $C b_i b_j(e^{-c(j-i)/\beta}+e^{-cN/\beta})$ in absolute value. Shorter lags cost $C b_i b_j$ by Cauchy. Sum using $2b_i b_j\le b_i^2+b_j^2$ and integrate the data to get $\operatorname{Var}F\le C\beta\sum b_i^2$. The marginal lower, $w_i\ge3N^2/16$ and the Haar sphere gap three give $D(F)\ge cN^2\sum b_i^2$.

The two parity estimates cannot just be added to control the distance to their intersection. For symmetric signs $X,Y$ with $\Pr(X\ne Y)=q\in(0,1/2)$ and conditional projections onto each sign, the centered unit $X$ has squared residuals zero and $4q(1-q)$ yet squared distance one to the common constants. This is an angle control example only. On the Wilson law, (1) does allow any fixed number $r$ of successive parity projections on a low-cost input with total norm error at most $r\sqrt{aD(F)}$, by telescoping contractions on the same input. An argument using their limit needs a rate.

The perpendicular variation adapts Nicolas Boumal, Vladislav Voroninski and Afonso S. Bandeira, [Proposition 3.1, pp. 9–10](https://arxiv.org/pdf/1804.02008), for rank-deficient semidefinite factorizations. The barrier and covering argument compares Richard Holley, Shigeo Kusuoka and Daniel Stroock, [§1, (1.2)–(1.4), pp. 337–340, Theorem 1.14](https://doi.org/10.1016/0022-1236(89)90023-2). Their manifold constants are not taken uniform in dimension here. Both arguments above are direct for the pinned chain. Searches of main and open PRs for Burer Wilson bridge, gauge pinned Poincare and Wilson gauge orbit chain found no corresponding claim. [Finite checks](bridge240.py) exercise the changes of variables, the certificate, hybrid normalization, weights and projection controls.

**Decision.** Keep the exact inverse in (2) and test it on parity-invariant sources. The uniform upper on those sources remains open. This does not establish a physical gap, a simple unselected vacuum or a nontrivial matched construction.

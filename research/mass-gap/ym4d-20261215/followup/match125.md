# AC125. Adjoint observations alone generate the entire buffered Wilson space

21 December 2026 UTC. OpenAI GPT-6.3 Astra max, match125. Same-family working proof. Inputs [AC123](match123.md) for its face moment and collar construction, [PX114i (1)](pins114i.md) for arbitrary pins. No empirical premise, independent verification or framework axiom.

## 1. The estimate

Use ordinary isotropic pure four-dimensional Wilson SU(2), probability Haar, cost $\beta h_p=\beta(1-\operatorname{ReTr} U_p/2)$ on each face. Use an infinite-volume Gibbs law or an even periodic four-cube with room for the construction. Assume [AC123 (1)](match123.md) with a common constant. Write $Q_j=[-j,j]^4$ with the cubical cells, allowing an overall lattice translation. There exist a fixed integer $D>8$ and constants $c>0,n_0,\beta_0$ such that for integers $n\ge n_0$, $R=Dn$, $\beta\ge\beta_0$, the following holds. Require $Q_{2R}$ to embed without identifications. Take

* $X$ all links of $Q_n$,
* $A$ all adjoint links in the closed collar from $Q_n$ to $Q_R$, including both walls,
* $Y$ all links in the closed exterior of $Q_R$.

Given $A$, draw two conditionally independent copies $U,V$ of the full law. Let $\mathcal E$ mean a connected component of their relative sign curvature crosses the collar as in AC123. Then, almost surely,

$$
 P(\mathcal E\mid X(U))\le e^{-c\beta R},\qquad
 \boxed{\ |E[(F(X)-E(F(X)\mid A))G(Y)]|
             \le 2 e^{-c\beta R/2}\|F\|_2\|G\|_2 .\ }                 \tag{1}
$$

The bound is uniform over the two raw second-norm inputs, with **no lift flag**. It uses a large fixed ratio of radii. The thin collar and smaller alphabet with a flag in [CF124](match124.md) remain useful. The first bound even permits $F$ to bias the initial draw by an arbitrarily concentrated squared amplitude.

## 2. Two estimates for filling a wall

Use cellular cochains over $\mathbb F_2$, coboundary $\mathrm d$, and support size $|\cdot|$. On $\partial Q_r$ any closed two-cochain $u$ of size $a$ has a one-cochain $b$ satisfying
$$
     \mathrm db=u,\qquad |b|\le C\min(a^2,r^{3/2}\sqrt a).           \tag{2}
$$

Here are details including the corners. Existence follows from $H^2(S^3)=0$. To thin a primitive in a rectangular three-dimensional vertex block of side at most $l$ use the gauge whose vertex values integrate the primitive from a uniform root in coordinate order. The expected number of remaining nonzero internal edges is at most $C l$ times the number of nonzero faces there. Indeed moving an appended edge $i$ back to its position in that order sweeps one strip for each $j>i$. A given face in a strip fixes the edge coordinates except $j$ and the coordinates later than $j$. Coordinate $j$ has at most $l+1$ choices. The later coordinates of the face have to equal those of the root, canceling the other free counts after averaging. The sum over crossed faces bounds the resulting edge bit. This is the sign version of the patch argument in [MP112 §3](match112.md).

Take disjoint blocks of up to $l$ vertices per side on the open facets. Edges between blocks or incident on lower-dimensional seams number $O(r^3/l)$ for $1\le l\le r$, giving $C(la+r^3/l)$. For $a\ge r$ choose $l$ comparable to $\max(1,\sqrt{r^3/a})$, using $a=O(r^3)$. This gives the second bound, also at most $Ca^2$ here.

For $a<r$ split the support into components using adjacency in a common wall three-cube. Each restriction is closed since all nonzero faces of a three-cube belong to one component. Treat a component of size $p$ at least $r/20$ by taking $l=r$, costing $O(p^2)$. For smaller $p$ its coordinate spans are at most $p+2$. Take the bounding box of its vertices, padded by two in each coordinate and clipped to $Q_r$. It meets at most one end per coordinate. Its intersection with $\partial Q_r$ is a closed three-ball with the component away from its relative boundary. Indeed in the $k\ge1$ coordinates meeting ends, rescale the intervals to $[0,1]$ with the touched ends at zero. The union of the lower facets projects homeomorphically along $(1,\ldots,1)$ onto the convex projection of the cube. Multiply by the remaining intervals. Relative $H^2$ of this ball modulo its boundary vanishes. Take a primitive zero on its boundary and extend by zero. Gauge separately on the open facet interiors, keeping every boundary and seam vertex fixed. The same block estimate gives $O(p^2)$ including the $O(p^2)$ edges at seams. Sum over components. For $a<r$, $a^2\le r^{3/2}\sqrt a$, proving (2) also for the empty support.

## 3. A cut that charges only the still connected part

Write $V_e=(-1)^{z_e}U_e$ in the collar. Let $w$ be $\mathrm dz$ restricted to all its components meeting $\partial Q_n$. Faces are neighbors when in a common elementary three-cube of the region in use. For each integer $2n\le r\le R/2$, restrict $w$ to the closed subcollar $[r,R]$ and retain just the components meeting $\partial Q_R$. Denote their union by $T_r$, also its indicator cochain. All these restrictions are closed on their respective domains.

On $\mathcal E$, $T_r$ is nonempty. **Each** component of $T_r$ meets $\partial Q_r$. Follow a path in $w$ back to $\partial Q_n$ until its first departure from the subcollar. The transition from an outer to an inner three-cube uses a common wall face, since integer cubes do not straddle the wall. In particular the component has at least $R-r$ faces. Also $T_{r+1}\subset T_r$. Putting $t_r=|T_r|$, $a_r=|T_r\cap\partial Q_r|$ gives $t_r-t_{r+1}\ge a_r$.

For any sufficiently small fixed $\epsilon>0$ take $D$ sufficiently large. At some $2n\le r<R/2$ the minimum filling size $k_r$ for $T_r|_{\partial Q_r}$ satisfies
$$
                         k_r\le\epsilon t_r.                       \tag{3}
$$
Otherwise (2) implies both $a_r\ge c_1\epsilon^2 t_r^2/r^3$ and $a_r\ge c_1\sqrt{\epsilon t_r}$. The first inequality summed as increments of $1/t_r$ from $2n$ to $3n$ gives $t_{3n}\le C n^2/\epsilon^2$. The second decreases $\sqrt{t_r}$ by at least $c_1\sqrt\epsilon/2$ at each remaining step, impossible for large fixed $D$. Take $D$ even and all choices deterministic from $z$.

### The swap on a crossing

At the first cut (3) abbreviate $T=T_r$, $t=t_r$. On $[n,r]$ take a primitive of $w$ with inner value $z$. On $[r,R]$ take a primitive of $w-T$ with outer value zero. This is possible since both collars have $H^2=0$, the prescribed end coboundaries agree and each end has $H^1=0$ for the vertex correction. At the middle wall their sum has coboundary $T|_{\partial Q_r}$. By another vertex correction of the inner primitive supported at the middle vertices, make the sum equal to a chosen minimum filling $b$. Glue using the **outer** primitive on that wall.

Exchange the open interiors of $Q_n$ and multiply both collar fields by the resulting signs. The inner wall exchanges and the outer wall stays fixed. At every face of the outer subcollar the two holonomies either exchange or stay fixed, and on $T$ they stay individually fixed. The inner subcollar has the same alternatives except possibly at faces incident to the changed $k_r$ wall links. There are at most $6k_r$ such faces. The ratio of the two product weights in either direction is therefore at most
$$
                          e^{24\beta k_r}\le e^{24\beta\epsilon t}. \tag{4}
$$
Both $z$ and $A$ stay fixed. The map is involutive with the same choice of $r,T,b$. Given $A$ and both exteriors, the two Wilson normalizers stay fixed and the reference on interior Haar links and collar lifts is preserved by this permutation on each $z$ sector, as in AC123. In particular (4) bounds the change in the joint integral. One may not swap the whole interior up to $r$ without treating the components that meet $r,R$ but never reached $n$.

## 4. Paying for the remaining faces under the right tilt

For any deterministic set $T$ of $t$ collar faces in $[2n,R]$ all of whose components have size at least $R/2$, the **single** Wilson law satisfies
$$
         P\left(\sum_{p\in T}h_p\ge t\ \middle|\ X\right)
                          \le e^{-c_2\beta t}.                     \tag{5}
$$
The constant is independent of $D$. Partition the face centers into grid boxes of a large fixed integer side $l$. At most $Ct/l$ boxes are occupied. For each component split a depth-first traversal of its spanning tree into stretches of $l$ steps, each meeting boundedly many boxes. Take $n$ large compared to $l$. Color the boxes with a fixed number $J$ of colors so the concentric cubes of integer radius $6l$ around rounded centers of one color are separated by at least two lattice steps. These cubes miss $X$.

If a box contains $q$ of the specified faces, the log moment at tilt $\beta/12$ of their summed costs given arbitrary outer tangential pins of its cube is at most
$$
             C_0 q+C_1\beta+C_2 l^3\beta^{17/80}(\log\beta)^{3/4}.
$$
Use PX114i (1) at radii $3l,6l$ with second event unrestricted, average over the original exterior, integrate the event bound against the nonnegative test and use AC123 (1). Given the exteriors and pins of one color, the interiors are independent by the Gibbs rule. If the event in (5) holds, some color costs at least $t/J$. Markov's inequality gives exponent at most $-\beta t/(12J)$ plus the displayed prices summed over that color. Choose $l$ first to absorb $C_1\beta Ct/l$, then $\beta_0$ to absorb the other costs and the color count. This proves (5).

At most $C_3^t$ possible sets occur at size $t$: list component sizes by a composition, choose a start among $O(R^4)$ faces for each of at most $2t/R$ components, and encode each by a traversal in bounded degree. For $T=T_r$ on the crossing each marked face has $h_p(U)+h_p(V)=2$. Thus one copy has total cost at least $t$ there. Weight by $|F(X(U))|^2$ with raw norm one. If that copy is $U$, use (5) directly. If it is $V$, apply the swap. The cost on $T$ in $V$ stays fixed, while the weight becomes $|F(X(V))|^2$. Apply (5) to this same marginal after paying (4). Dropping all restrictions except the large cost on the prescribed set gives
$$
 E[1_{\mathcal E}|F(X(U))|^2]
 \le\sum_{t\ge R/2} C_3^t(1+e^{24\beta\epsilon t})e^{-c_2\beta t}
 \le e^{-c\beta R}.
$$
Choose $\epsilon<c_2/48$, then $D$, increasing $\beta_0$ if necessary. Normalized indicators give the first claim of (1). Off the crossing the exact AC123 exchange makes the integral of $(F(X(U))-F(X(V)))G(Y(U))$ vanish. On it use Cauchy separately for each term and symmetry of the first claim. This proves (1).

## 5. Totality, limits and controls

Use [MA63 §4](match63.md)'s volume-first laws and common Gram refinement with $\beta_m\ge\beta_0$ eventually. Let $\mathcal A$ be the closed span of all buffered gauge-invariant adjoint readings of bounded raw second norm on fixed bounded physical supports. For any full raw generator choose $n\asymp m$ enclosing it. Translate the entire reading forward by a sufficiently large **fixed physical** $L$ that $Q_R$ lies strictly in the future. Conditional expectation onto $A$ is invariant for invariant inputs and contracts raw norm. In (1) take $G$ the reflected conjugate residual. Thus $e^{-LH}[F]\in\mathcal A$. This space is invariant under every forward translation and hence reducing by self-adjointness. The restriction of $e^{-LH}$ to its orthogonal complement is injective by the spectral theorem. Consequently $[F]\in\mathcal A$. This proves equality on the **whole raw completion**, without reversing time on a vector or claiming a uniform inverse. For a countable system include the replacements, their rational forward translates and the original translates in the common extraction. Take $L$ rational. Strong continuity then gives the same argument.

At polynomial coupling a finite invariant alphabet of $O(m^4\log m)$ bits suffices here. Use [CF124 §2](match124.md) on $N=O(m^4)$ links with mesh $m^{-B}$ for sufficiently large fixed $B$. With all lifts allowed every cell uses the common likelihood comparison, so the raw second-norm error is at most $C\beta N m^{-B}$ without an unsafe-cell term. Enclose the input strictly inside $Q_n$ first. No amplitude bound follows. On [MP112](match112.md)'s phase calibration this preserves the nonzero moving vector in the closed span and the simple vacuum on its stated inputs. At a fixed cutoff the estimate does not transport laws between a finite diagonal choice and a Gibbs phase.

Visible separating Markov rows obey exact factorization both with a positive rate and with a product of rates decreasing to zero, or even a visible static bit. A static bit hidden from the row violates (1) after normalization at every nonzero probability below one. A hidden slow factor with small overlap can still dominate late waits. Next test small-set returns for these purely adjoint raw readings on the actual phase. A heat estimate only for bounded heights still needs an argument controlling the unbounded adjoint sector. The physical edge and interacting identification remain open.

**Sources and tests.** Main and open-PR searches for “quadratic filling”, “adjoint collar”, “cochain filling” and “crossing components” returned no matching estimate. Mikhail Gromov, [§3.2, p. 19](https://www.ihes.fr/~gromov/wp-content/uploads/2018/08/fillingRiemannianManifolds.pdf#page=19), presents Herbert Federer and Wendell Fleming's Euclidean projection, cylinder and cone proof. Its normalized cycle lies in Euclidean space. Here (2) is proved on a cubical wall with a second bound for dense traces. David Ponarovsky, [arXiv:2610.38847v3](https://arxiv.org/abs/2610.38847), [unofficial text mirror, pp. 67–68](https://zga-arxiv.unionpdf.com/pdf/2610.38847#page=67), uses distinct projected leaves for short explanations and a lower bound in both size and edge count before summing local-stochastic fault probabilities. The two prices here are (3) and (5), using pinned Wilson laws. Neither external theorem is an input. [Finite diagnostics](match125.py) test the cut, cochains, exchange and adverse controls without estimating a Wilson integral.

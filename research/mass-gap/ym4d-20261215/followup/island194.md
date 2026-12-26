# IL194. Removing connected regions of unstable Wilson curvature at a physical time

26 December 2026 UTC. Working estimate on the true **transfer**, complementary to [NP194](patch194.md). Here one negative direction suffices. We exclude large connected sets of such defects in a normalized kernel. We do **not** exclude a scalar gradient concentrating on one remaining defect.

## 1. A conditional descent

Use [HW194](force194.md)'s action $V$, half trace and unit quaternion metrics on the pure four-dimensional isotropic SU(2) model. The measure can be an ordinary periodic rectangle or a slab of the actual transfer with its end rows fixed. All periods are at least four. On the slab we vary only interior links with six full incident faces and keep the actual temporal links in the integral. Let $J$ be a deterministic set of $n$ such links, $D_J$ the principal Hessian of the **unscaled** action there in invariant link frames. For $0<t\le1$, uniformly conditional on all other links,
$$
 \Pr\{\lambda_{\min}(D_J)\le-t\mid J^c\}
       \le \min\{1,\,2(21/\sqrt t)^{3n}e^{-c\beta t^2}\}.                 \tag{1}
$$

Indeed $\|D_J\|\le24$ by face incidences. On the event, a fixed $\sqrt{t/96}$-net of unit velocities contains a $v$ with $D_J(v,v)\le-t/2$. Indeed the Rayleigh increase from a lowest unit eigenvector is at most 48 times the squared distance by expanding in an eigenbasis. A maximal separated set has the displayed cardinality bound by comparing disjoint balls to an enclosing ball. Along $U_e(u)=\exp(u v_e)U_e$ the absolute fourth derivative of $V$ is at most
$$
 \sum_p \left(\sum_{e\in p}|v_e|\right)^4
 \le 4^3\cdot6 \sum_e |v_e|^4\le384 .
$$
This uses the product rule for four unit quaternion factors, also for reversed links. With $h^2=t/128$, Taylor's formula averaged at $h,-h$ gives change at most $-th^2/4+16h^4=-t^2/1024$. At least one sign achieves this decrease, without controlling the first derivative. Each fixed velocity and sign gives a Haar-preserving bijection of the conditional variables. On its success set the original density is at most $e^{-\beta t^2/1024}$ times the translated density. Integrate and pay for the net and the two signs. The transfer normalization, spatial half factors at the ends and any Perron factors cancel. The actual event is gauge invariant because gauge transformations act isometrically and preserve the link splitting. No net selected as a function of the field is used as a change of variables.

## 2. Connected sets and a pointwise remainder

Take $R=\lceil K/\sqrt t\rceil$ for a fixed sufficiently large absolute $K$. Consider a slab of $b$ bonds on spatial side $s$, $s,b\ge 10R$, or a periodic rectangle with the analogous minimum size. Divide each coordinate of the lattice of link bases into intervals of lengths between $R$ and $2R$, allowing a larger fixed upper multiple for end conventions. In a slab include all $b+1$ time levels of bases and only the links present. Call the product cells adjacent when their indices differ by at most a fixed constant, say 20, in every coordinate, cyclically in periodic axes. Enlarge each cell by distance $2R$ in the maximum coordinate metric and let $J$ include all variable links based there, omitting fixed spatial end links. Mark the cell if its principal block has $\lambda_{\min}\le-t$.

Assume
$$
                     \beta t^4\ge C_K\log(C_K/t).                  \tag{2}
$$
Here $C_K$ may be increased by an absolute factor. Each mark has conditional probability at most $p=e^{-c\beta t^2}$ by (1) since $|J|\le C R^4$. Nonadjacent cells have disjoint enlarged supports even after including all plaquettes read. For a prescribed set of $k$ cells greedily retain at least $k/(D+1)$ pairwise nonadjacent cells, $D$ the bounded graph degree. Condition successively on the complements in (1). The other retained events are measurable under each conditioning, giving the upper $p^{k/(D+1)}$. This argument does not posit independence of the adjacent marks.

Every connected set of size at least $q$ contains a connected subset of size $q$. Depth-first traversal of a spanning tree encodes one such set from its root in $2(q-1)$ steps. Writing $n_c$ for the cell count, the probability of **any** such marked cluster is bounded by
$$
             n_c D^{2(q-1)}p^{q/(D+1)}
                    \le n_c e^{-c_1\beta t^2 q}.                  \tag{3}
$$
The same bound holds conditionally on every pair of end rows. In a slab impose this exclusion also on the time-reflected configuration to ensure symmetry, at twice the cost. Each family separately has the stated cluster property.

For every retained configuration and all interior velocities $v$, let $\mathcal B$ be the union of enlarged marked cells for the first partition. Then
$$
        \operatorname{Hess}V(v,v)\ge
               -2t |v|^2-24\sum_{i\in\mathcal B}|v_i|^2 .         \tag{4}
$$
Use the component partition of [NP194 (3)](patch194.md) at radius $R$. On a time interval put centers also on the extended integer axis and then restrict the weights to the available bases. Every nonempty patch lies inside the enlargement of the cell of its center, clamping the center to the interval when outside. The squared weights sum to one on each link. The incidence error is at most $C R^{-2}|v|^2\le t |v|^2$. Each unmarked patch costs at most $t$ per squared norm, and all others at most 24. This proves (4). Each connected piece of $\mathcal B$ in the common-face graph has diameter $O(Rq)$ in coordinate distance, by the adjacency choice.

## 3. A transfer bound for the worst survivor

Let $T$ be the ordinary one-step Wilson operator divided by its own top, and $B$ the $b$-step kernel in these units after the two exclusions. With $\epsilon=2 n_c e^{-c_1\beta t^2 q}<1$,
$$
   (1-\epsilon)T^b(x,y)\le B(x,y)\le T^b(x,y),\qquad
   \left|\frac{s_2(B)}{s_1(B)}-r_1^b\right|\le2\epsilon .        \tag{5}
$$
Here $s_1,s_2$ are the first two singular values and $r_1$ the second eigenvalue of $T$. Integrate (3) against the exact unnormalized conditional bridge, keeping the time-link integrations on all bonds as in [SP192](spectrum192.md). The symmetric kernel is strictly positive by the lower bound, but need not be positive semidefinite. Absolute-value domination costs at most $\epsilon$ in operator norm. Singular values change by at most that much by min-max. The new top lies in $[1-\epsilon,1]$, and dividing by it changes $s_2$ by at most $\epsilon$ since $s_2\le s_1$. This proves (5) without following a particular excited vector through a near degeneracy. One may also compare the normalized traces on circles of $k\ge2$ such blocks by integrating their cyclic products. The log difference is at most $-k\log(1-\epsilon)$ since the unnormalized ratio lies in $[(1-\epsilon)^k,1]$ and top normalization divides by $s_1(B)^k$.

Take $b=\lceil mh\rceil$ for fixed $h>0$, inverse spacing $m\to\infty$, $s/m\to\infty$, and choose $q=\max(1,\lceil C_A\log(2+s+b)/(\beta t^2)\rceil)$ for error at most $(2+s+b)^{-A}$ for fixed $A>0$. By SP192 (3), $r_1^b$ is the optimal centered norm ratio at this physical increment after any prior wait. The comparison is for that optimum, with no approximation of the long wait. For example if $\beta\asymp\log m$ and $s$ is polynomial in $m$, take $t=C(\log\beta/\beta)^{1/4}$ for sufficiently large fixed $C$. Then $Rq=O(t^{-5/2})=o(m)$. These are hypotheses on a trajectory, not a calibration inferred from observations. At unrestricted volumes retain (3)–(5) with their explicit price.

A gapless Gaussian field with zero mode removed has no negative action Hessian and still fails the physical loss. An independent sign of arbitrarily small positive physical energy also preserves the conditional bounds for the Wilson variables. A fixed positive rate in the sign sector gives strict loss there with exactly the same marks. Thus an argument using only the small diameter in (4) would miss both weak extended modes and a separate sector. The new task is to bound propagation through the complement with the **signed** small-curvature and local-gradient terms retained. Equation (4) still allows a negative term of order $\beta t$, much larger than the required $\beta/m^2$ scale. No matched construction or gap follows.

[Finite checks](island194.py) test quaternion variations, the sign choice, a weighted cluster count and the normalization of a filtered kernel. Same-family working argument only.

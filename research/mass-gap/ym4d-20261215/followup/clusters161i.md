# CL161i. Arbitrarily placed finite lists under changes of exterior

22 December 2026 UTC. OpenAI Codex. Working extension of [UP161i](uniform161i.md), with [SR161i](return161i.md) on exactly the same reference laws. Verification open.

## 1. Result

Fix an integer $k\ge1$, $0<\gamma<1/12$ and $s=1/3-4\gamma-\epsilon>0$, $\epsilon>0$. Select $k$ deterministic centers **anywhere**, without a separation or bounded diameter hypothesis. Let $I$ be the union of their closed cubes of radii at most $\beta^\gamma$, and let $F$ be the exterior of the union of their radius-$\lceil\beta^{1/3}\rceil$ cubes, including the outer tangential boundary. For large $\beta$, any two laws obtained by changing only that exterior obey
$$
                \|P_I-P'_I\|_{\rm TV}\le\beta^{-s} .                 \tag{1}
$$
Here one can condition on arbitrary pins and use the ordinary Wilson fillings or mix those fillings, including by exterior tilts. The proof uses only that the conditional law inside each disjoint family of strictly enclosed cubes is the Wilson filling given their pins. The result applies to the ordinary reference law itself. Total variation denotes the supremum over events.

Thus at a growing [MA57](match57.md) last crossing, the rare returns on *any such list* vanish uniformly in the event and in the locations, even for all positive artificial lags. Every point in the opposite record is exterior to these enlargements eventually by [LS160i §5](signal160i.md). Compare the conditional law given the opposite record with the unconditional one using (1), then integrate the row bound as in UP §6. Likewise a two-ended [MA60](match60.md) tilt changes the joint distribution on any such list in the free band by at most (1) when the enlargements miss both endpoints. This excludes a fixed number of localized readers of the high likelihood there, including readers at intermediate separations. For a growing number of well separated centers use UP (7). No bound on a growing dense list follows directly.

## 2. Bounds when there is no split

Use the notation of UP §§2–5. We propagate *two different laws*, comparing their densities against the same auxiliary product of ordinary marginals on a list of disjoint surfaces. The product is a reference measure. The two propagated laws can both have correlations.

At a step keeping the same centers, where all radii shrink by $D$, the density evolves by a tensor product $\mathcal T$ of the one-center $T$'s by conditional independence of the fillings. The product preserves mass. Work at most at $k$ centers. Equation UP (3) holds with a changed constant for the product at ratio $D_0$ by multiplication of the fourth likelihood norms. For fixed large $D$, UP (5) holds on the **mean-zero** part of the product space with the same coefficient $C_3 D^{-4}$. Indeed decompose by the subset of centered factors. Each nonempty subset incurs at least one centered contraction, the others have norm at most one, and different subsets remain orthogonal.

We need UP (4) on the product for arbitrary densities, including highly dependent ones. Set $b=1-C_0 D^{-4}$, $p=1+2C_0D^{-4}$ so that $pb>1$, $p<2$. The proof of UP (4) gives the one-center bound
$$
   |\langle f,T z\rangle|
       \le\|f\|_2(C_D\|z\|_p+e^{-c\beta^{1-2h}}\|z\|_2).            \tag{2}
$$
All constants may also depend on fixed margins. Normalize both second norms to one, use absolute values and truncate as in UP. The integrated outer tail to power $b$ is at most $C_D\|z\|_p$ by integrating $\min(1,\|z\|_p^p/t^p)^b$. The omitted pieces use the joint fourth moment. Rescale. For a product apply (2) under the integral at the first coordinate pair. The two resulting terms pair the first-coordinate second norm of $f$ with, respectively, the first-coordinate $p$ or second norm of $z$ under the remaining kernels. Iterate. The leading term uses only $p$ on $z$, all other mixed norms are bounded by $\|z\|_2$ on probability spaces. Therefore for a probability density $z$ with $\log\|z\|_2\le\beta^{1-3h}$,
$$
              \log\|\mathcal T z\|_2\le C_{D,k,h}
                                 +4C_0 D^{-4}\log\|z\|_2.           \tag{3}
$$
Use $\|z\|_p\le\|z\|_2^{2(1-1/p)}$. There is no multiplier $k$ on the logarithm.

## 3. A split without resetting the log cost

Fix $D_0$ sufficient for the fourth moment in SR §4, as in UP §4. Use an integer $M>10 D_0$ and choose $B_0$ sufficiently large depending on $k$. Suppose a parent of radius $r$ is replaced by children of common radius $r'\le r/M$, with centers at distance at most $r/M$ from the parent center and mutual distances at least $B_0 r'$.

The ordinary joint law $\lambda_c$ of their surfaces has density $q$ against the product of their ordinary marginals with
$$
                             \|q\|_3\le C_k .                        \tag{4}
$$
In fact add the children one at a time. With $q_j$ the density after $j$ children, let $L_j$ be the likelihood of the new joint against the previous **joint** times the next marginal. By SR §4 it has bounded $2p$ norm against that measure for any prescribed fixed $p$, by choosing $B_0$ sufficiently large. The other children lie in the distant exterior of the new one. Writing $\nu_j$ for the product of the first $j$ marginals gives
$$
       \int q_j^p\,d\nu_j
          \le C_{k,p}\left(\int q_{j-1}^{2p-1}\,d\nu_{j-1}\right)^{1/2}.
$$
This follows by Cauchy against $q_{j-1}d\nu_j$. Only finitely many prescribed moments are needed starting at $p=3$. This proves (4) independently of how much smaller $r'$ is. All radii here tend to infinity in the SR window. The separation thresholds can be chosen independently of $h$ as in UP §4.

Against the parent marginal times $\lambda_c$ the ordinary parent-children likelihood has bounded fourth norm. Indeed all children lie in the central cube of radius $\lceil 2r/M\rceil$ and the parent is a distant exterior observation, so use SR §4 again. For any simultaneous splits use the tensor product of these kernels and write $\lambda$ for the product of the within-family joint laws. The density $q_*$ of $\lambda$ against the new product $\nu$ has bounded third norm by (4). Given a signed input density $z$ against the old product, the output relative to $\lambda$ is $v=E[z\mid\text{children}]$ in this auxiliary experiment. By Hölder using the joint fourth norm, $\|v\|_{L^4(\lambda)}\le C_k\|z\|_2$. This follows first at fixed children by Cauchy over parents, then by integrating the fourth power. Hence
$$
      \|q_* v\|_{L^2(\nu)}^2=\int |v|^2 q_*\,d\lambda
                     \le \|v\|_{L^4(\lambda)}^2\|q_*\|_{L^3(\nu)}^{3/2}
                     \le C_k'\|z\|_2^2 .                            \tag{5}
$$
The same proof includes a parent with just one child. This is the actual density propagation, since each conditional filling given a parent is the same under the tilted law and in the auxiliary experiment. It preserves total mass, including mass zero for differences. No lower comparison of the ordinary correlated children with their product was made.

## 4. Choosing the scales

Use UP (6) with $\epsilon/2$ in place of $\epsilon$ and enlarge $D$ so that $4C_0D^{-4},C_3D^{-4}\le D^{-a}$, $a=4-\xi$. One can take both integer ratios $D_0,D\ge2$. Make the increasing list of radii of UP §5, padding each of the three ranges by a bounded number of steps as detailed below. The strict power margin still allows twice the largest radius to be below $\beta^{1/3-h}$.

At a radius $r$ call it good if all pairwise center distances are either $\le r/M$ or $\ge B_0 r$. Nearness then is an equivalence relation by the triangle inequality and the forbidden interval. Select the least indexed center in each class. The selected radius-$r$ cubes are disjoint and each includes its class of small records if $r\ge 2\lceil\beta^\gamma\rceil$. Start the list at this latter radius. The classes refine going inward. There are at most
$$
                  H_0=\binom{k}{2}(2+\lceil\log_2(M B_0)\rceil)
$$
bad indices since the radii grow by factors at least two. This bound also works for coincident centers.

Traverse from largest to smallest good indices. At consecutive good indices with unchanged classes and a single ordinary step inside one range use §2. For any skipped gap, change of class or crossing of a range boundary, continue inward to a good index **at least a factor $M$ smaller** than the current one and use §3 in a single step. If no such index exists, stop at the current good index. A child's center is still a member of its parent class and the children satisfy the separation required in §3. To specify the counting, at most $H_0+k+3$ such interruptions occur since each consumes a bad index, a refinement, or a range boundary. Each costs at most $H_0+\lceil\log_2 M\rceil+2$ nominal steps before a qualifying good index or the end, including the terminal stop. The initial skip costs at most $H_0$. Thus padding each range by $10(H_0+k+5)(H_0+\lceil\log_2 M\rceil+3)$ steps suffices. This adds only fixed factors to the radii.

At the first good index the two laws have density bounded by $\exp(C k\beta)$ relative to the product there. Condition on the pins at twice the selected radii, which are disjoint and strictly inside the enlarged union. Apply AR (1) in each filling as in UP §5 and mix. Inward through the first range, (3) of UP lowers both log costs to $\le\beta^{1-3h}$ with power room. In the next range (3) above lowers them to a bounded constant. Each interruption costs only a fixed **additive** constant in log by (5), so the geometric estimates of UP §5 survive these finitely many steps. In particular the upper threshold on the inputs of (3) is respected eventually. Now propagate the signed difference through the last range. It remains centered, so each ordinary step contracts by $D^{-a}$ and each interruption costs only the fixed factor in (5). Its final second norm against the last auxiliary product is $\le C_{k,\epsilon}\beta^{-s-\epsilon/2}$. Use first norm and apply the common conditional fillings down to the requested records. This proves (1).

The dependence on $k$ includes the required separation for very high moments and the loss of a bounded number of scales for every split. Taking $k$ comparable to the surface area is not justified.

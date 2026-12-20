# RH108a. A growing solid hole

20 December 2026 UTC. Working continuation of [RH108](hole108.md), including its surface assumptions and normalized Wilson SU(2) setting. Use also [BG107a (9)](bulk107extra.md). Independent verification open. This replaces fixed compactness and the fixed number of missing edges in RH108 by explicit powers. The powers can be small.

## 1. Scales and result

Let $\alpha=-\log_2\theta>0$ from the full taper of RH108 §2, decreasing it to lie in $(0,1)$ if needed. Let $a_0$ be an admissible positive exponent in BG107a (9), unrelated to lattice spacing. Choose
$$
 0<\kappa<\lambda<1,\qquad
 2\kappa<\gamma<\alpha(\lambda-\kappa),\qquad
 q=10+2\gamma,\qquad 0<\sigma<a_0/(4q).
$$
For instance one can take $\lambda=1/2,\ \kappa=\alpha/32,\ \gamma=\alpha/4$. Use $a_0<1$. At large $\beta$ put $R=\lfloor\beta^\sigma\rfloor$, $m=\lfloor R^\kappa\rfloor$, $L=\lceil C R^{q/a_0}\rceil$ for a sufficiently large fixed constant. Work at infinite stationary time first on a spatial torus of side $n>300 L$.

Delete all links contained in one prescribed closed spatial cube of side $m$ on row zero, retaining $S$ on the rest of that row. For **every** square-integrable row test,
$$
 \boxed{ E\operatorname{Var}(f\mid S)\le
   C\exp(C\beta R^{2\kappa-\gamma})d(f)
       +C\exp(-c\beta R^{-q})\|f\|^2. }                            \tag{1}
$$
Thus the cost in front of the physical Dirichlet form is stretched exponential with exponent strictly below one. For $aj\to D>0,\ a\downarrow0,\ an\to\infty$, on any running satisfying the size restriction and $\log j\gg\beta R^{2\kappa-\gamma}$ in the sense of a diverging ratio, every unit vector in $P\ge e^{-H/j}$ for fixed $H$ has squared residual tending to zero. This includes arbitrarily late renormalizations of any nonzero component in that band. It does not replace the actual energy test of a general normalized output by its initial weight. In particular a putative slow signal in that regime must admit prediction across the entire growing hole.

## 2. Cost relative to a frozen plane

Center the four-cube at a row vertex of the hole, using inner radius $3m$ to contain its collar. First use exactly identity row pins off the hole. Let $\Delta$ denote the action excess above the constrained minimum in the radius-$R$ cube at the actual boundary. Every improvement in a concentric smaller cube is at most $\Delta$. Thus both RH108 §2 minimizer recursions hold for the actual configuration with an extra additive $C\Delta$ on the right. The thin coefficient may be made $\le 2^{-p}$ for any fixed $p>4/(1-\lambda)$ by reducing the fixed taper fraction. Iterate from radius comparable to $R^\lambda$ up to $R$, with terminal bound $CR^4$. The result is $O(1+\Delta)$ there. The full taper down to $3m$ gives
$$
                         H_{3m}\le C(R^{-\gamma}+\Delta).          \tag{2}
$$
Both geometric sums on $\Delta$ are bounded. All radii eventually exceed the fixed taper thresholds and contain the whole hole.

Call $S$ good if in a gauge chosen using only $S$ its retained spatial links in the radius-$R$ row cube have distance at most $\eta=R^{-3-\gamma}$ from identity. Use the same strict-tolerance convention as RH108. Replacing them by identity changes each of the action and its constrained minimum by at most $CR^3\eta$, including changes of equatorial boundary pins. Thus (2) holds at the perturbed pins as well. A product of chord balls of radius $1/\beta$ around a minimizer has Haar mass at least $\exp(-CR^4\log\beta)$ and excess at most $CR^4/\beta$. Since $R^4\log\beta=o(\beta R^{-\gamma})$, integration over the free links yields, uniformly for good $S$ and arbitrary compatible outer boundary,
$$
                \Pr(H_{3m}>C_1 R^{-\gamma}\mid S)
                            \le \exp(-c\beta R^{-\gamma}).         \tag{3}
$$
Here the outer boundary was integrated last. All temporal plaquettes meeting deleted links are included in $H_{3m}$.

## 3. Distributing the remaining vertical links

Use coordinates $[0,m]^3$ on the hole and call direction three vertical. This is a spatial coordinate. In the chosen exterior gauge let $H$ be the action of spatial faces in the one-step collar **and** the cube. There is a representative $U^*$ under changes of gauge at strictly interior vertices satisfying
$$
          \sum_{e\ {\rm deleted}} |1-U^*_e|^2
                    \le C m^2(H+m^2\eta^2)                         \tag{4}
$$
when the right hand side is sufficiently small. Here are details, including the end of each column.

Every surface tangent link can be compared to the three retained links on one outward face. The sum of its squared defects over the surface is therefore bounded by $C E$, $E=H+m^2\eta^2$. In each strictly interior base column fix all vertical links from height zero through height $m-1$ to identity, leaving only its last bridge $B_j$ from $m-1$ to $m$. This uses just the $m-1$ strictly interior vertices. For each horizontal edge below the top, use the width-one strip down to height zero. Its squared defect is at most $Cm$ times the sum of face costs and squared defects on the bottom and any side vertical edges. Each face or boundary edge occurs $O(m)$ times over those strips. Thus the horizontal sum is $\le C m^2 E$.

Set $B_j=1$ for boundary columns as a convention. Comparing two neighboring interior bridges by the full-height width-one rectangle costs at most $Cm$ times the sum of face costs and top and bottom squared defects. At the boundary also include the squared side link defects on that column. This gives
$$
          \sum_{j\sim k}|B_j-B_k|^2\le C m E,\qquad
          \max_j |1-B_j|^2\le C m^2 E
$$
by paths of length $\le m$ from a side. The second bound permits the principal quaternion powers. With convention $U^*_{xy}=g_x^{-1}U_{xy}g_y$ use $g_{j,z}=B_j^{z/m}$ only at strictly interior vertices. Each interior column now has all vertical links $B_j^{1/m}$, costing $\le C m^{-1}\sum_j|1-B_j|^2\le C m^2 E$. Horizontal differences acquire at most $C|B_j-B_k|$ by uniform Lipschitz continuity near identity. Summing over heights gives (4).

## 4. Comparing the correct measures

First let $f$ be gauge invariant. At good $S$, use as coordinates $y$ the nonforest edges in the **axial** representative before distributing the bridges. Product Haar on deleted edges becomes product Haar in $y$ and in the interior vertex gauges $T$ taking the distributed representative back to the raw links. Indeed the original forest variables change triangularly to vertex gauges, and the distribution step only translates the latter at fixed $y$. Use any measurable extension of the powers away from identity. The reading depends on $S,y$ only. Define the cap by requiring the left side of (4) to be $\le C_2 m^2 R^{-\gamma}$ with $C_2$ sufficiently large. This is an $S,y$ condition. Its conditional mass is at least $1-e^{-c\beta R^{-\gamma}}$ by (3).

Let $Z$ add the two adjacent rows and rails to $S$. For at least half the $(Z,T)$ given good $S$, some $y_0$ in the cap has total incident face cost $\le C_1 R^{-\gamma}$ by (3). The event can be taken as positive conditional probability of those two inequalities, both of which use only $Z,T,y$. At that **same** $T$, every $y$ in the cap has total incident cost at most $Cm^2 R^{-\gamma}$ by (4)'s cap definition, the chord triangle inequality and bounded incidence. The conditional density of $y$ given $Z,T$ on the cap is at least $\exp(-C\beta m^2 R^{-\gamma})$ against probability Haar, since after discarding all unchanged terms its normalizing integral is at most one. No Jacobian depending on $y$ remains.

In contrast, bound the density of $y$ given $S$ from above using the original axial forest coordinates, conditioning on their original vertex gauges and $Z$. Around a mode in these coordinates a product of radius-$1/\beta$ balls costs $O(m^3)$ in the exponent. Thus the supremum is at most $\exp(Cm^3\log\beta)$, also after mixing. This avoids differentiating any power at its cut. Comparing on the cap and averaging over the successful half proves
$$
 \mu_S(\mathrm{cap})\operatorname{Var}_{\mu_S(\cdot\mid\mathrm{cap})} f
   \le 2e^{C\beta m^2 R^{-\gamma}+Cm^3\log\beta}
          E[\operatorname{Var}(f\mid Z,T)\mid S].                  \tag{5}
$$
Take $T$ in this expression to be the distributed coordinates, and define it arbitrarily for bad $S$. Since $X_1$ is retained, the integrated rightmost variance is at most $2d(f)$.

Finally, failure of the good row or of cap membership forces a spatial plaquette in the radius-$R$ row cube above $u=c_0 R^{-q}$ for suitably small fixed $c_0$. A coordinate tree uses at most $CR^2$ faces per fundamental loop by sorting the coordinate paths, so it gives a good exterior gauge when all costs are $\le u$. In the chosen gauge $H\le C m^3u$ then gives the cap by (4). Apply BG107a (9) at a pinned row at distance $L$ with the stated exponents, enlarging its constant, and sum over $O(R^3)$ faces. Its radius requirement $A^4\le\beta$ holds by the strict inequality on $\sigma$. As in RH108 (4) the weighted error is at most $4L d(f)+C e^{-c\beta R^{-q}}\|f\|^2$. Apply the cap-mean variance comparison there with (3) and (5), absorb the polynomial factors and $m^3\log\beta$ into the displayed exponential in (1), and project an arbitrary $f$ onto gauge invariants as in RH108. This proves (1).

A normalized sum of independent signs spread over $n^3$ sites has residual of order $(m/n)^3$ on this hole, for either massive or vanishing common refresh rate. In particular the need to compare multiple deletions is real. Combining (1) over many disjoint cubes by assuming independence of the row conditionals would lose the main issue. A next target is joint conditional variance for separated holes at fixed density, using bounds on the true two-time law to control mixed changes of their exterior means.


[Exact tests](growing108.py) and [output](GROWING108.txt) check the exponent inequalities at sample parameters and enumerate the strip multiplicities including the top plane. They supply no geometric or spectral premise.

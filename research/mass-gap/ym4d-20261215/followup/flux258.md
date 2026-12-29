# CF258. A gauge-invariant test after parallel updates

29 December 2026 UTC. Continuing [AR258](adverse258.md) on the same ordinary four-dimensional isotropic Wilson SU(2) model. [Exact geometry checks](flux258.py). This separate obstruction uses worst starts. It makes no assertion about the probability of these starts.

## 1. Constant curvature survives a short update schedule

Consider the actual Gibbs redraws on the stars of [NS258 §3](star258.md), with prescribed links held fixed. One layer may update any collection of disjoint stars sharing no face between different stars. Its conditional density factors given the exterior. Write $\mathcal K$ for a fixed sequence of layers. It preserves the Wilson law. Put $f_p(U)=\operatorname{Tr} U_p/2$ and $\rho(U,V)=\max_p |f_p(U)-f_p(V)|$.

For some $a>0$ and any sufficiently large fixed even integer $P$, take periods that are multiples of $P$. As $\beta\to\infty$, for **every** such schedule of at most $a\log\beta$ layers there are starts $U,V$ with the same prescribed links and $\rho(U,V)>0$ such that
$$
      \min_p\frac{|(\mathcal K f_p)(U)-(\mathcal K f_p)(V)|}
                        {\rho(U,V)}\ge 1-o(1).                         \tag{1}
$$
The error is uniform over these periods and schedules. This includes complete sweeps, since the star conflict graph has uniformly bounded degree and admits a bounded coloring. In particular simultaneous transport in the face-trace pseudometric cannot give any fixed strict worst-start coefficient on this time range. This conclusion holds also if attention is restricted to pairs with identical trace changes on all faces. No Markov property on the face traces is assumed.

**Starts.** Fix an imaginary unit $I$, $\theta=2\pi/P$. In coordinates numbered from zero use
$$
 U_j(x)=\exp\left(I\theta\sum_{i<j} x_i\right),\qquad V_j(x)=1.
$$
The periods make this well defined. Each positively ordered face of $U$ has value $\exp(I\theta)$, by taking first differences, even across seams. Every prescribed line has constant link along the line and trivial total holonomy. Gauge $U$ on those disjoint cycles to set its prescribed links to identity. This does not change any face trace or conditional update after the same change of variables. Thus $\rho=1-\cos\theta$.

**Conditional stationary point.** Before this gauge change every link is stationary for the action with coupling omitted. For a left Lie variation $X$ of the link the first variation of a face half trace is the real part of $\pm X\exp(I\theta)$ because the base field commutes and the factors may be cyclically moved. In each of three planes one face has each sign. This cancellation holds for all tangent directions. It persists after gauge transformation.

**Local minimum and concentration.** Undo the prescribed gauge when checking a particular star, using covariance. On its bounded lifted patch subtract the constant linear potential at its center by a vertex gauge linear in displacement, valued in the same circle subgroup. All incident links are then within $C\theta$ of identity, uniformly including patches crossing periodic seams. At identity exterior the unit-coupling star action has unique global minimum at identity. Each spin has a face that contains no other spin of the star. In exponential coordinates the Hessian at the minimum is at least $2I_{\rm id}$ by the two private faces at the center and five at each leaf, all remaining terms being positive semidefinite there.

Hence for all exterior data in a fixed small neighborhood there is a unique minimizer near identity, Lipschitz in the exterior data. Indeed choose a convex chart with uniform positive Hessian. Compactness gives a strictly positive action gap outside it at identity, persisting for sufficiently small perturbations. The implicit function theorem then gives the assertion. There are only finitely many local geometries. By stationarity this minimizer is the starting star at its starting exterior for $P$ sufficiently large. The same holds for $V$.

For such nearby exteriors, each redrawn link has expected chord distance $O(\beta^{-1/2})$ from its conditional minimizer. Subtract the minimum action. A ball of radius $\beta^{-1/2}$ gives a normalization lower $c\beta^{-27/2}$ by a uniform upper Hessian and a smooth positive Haar density. The distance integral is at most $C\beta^{-14}$ by the quadratic lower in the chart and the uniform gap outside. Thus for arbitrary exterior data the expected distance of a redrawn link to its starting value is bounded by
$$
                 C\left(\beta^{-1/2}+\sum_{j\in\partial B}|U_j^{\rm current}
                                          -U_j^{\rm start}|\right),             \tag{2}
$$
where $\partial B$ comprises exterior links on incident faces. Outside the neighborhood enlarge $C$ using the chord diameter two and a uniform margin for the starting exterior.

**Iteration.** For either start let $d_l$ be the maximum over links of their expected chord distances from their own start after $l$ layers. Taking expectations in (2) gives $d_{l+1}\le C_1(\beta^{-1/2}+d_l)$ for an absolute $C_1\ge2$ by the bounded boundary size, with $d_0=0$. Thus $d_l\le2C_1^l\beta^{-1/2}$. Take $a=1/(4\log C_1)$. Every half trace deviates in expectation by at most $4d_l$ by telescoping. This proves (1), even for mixtures of schedules chosen independently of the starts. For a coupling the expected maximum trace distance dominates each difference of expectations. The result also works for growing even $P=o(\beta^{1/8})$ with the indicated divisibility, since the error before division is $O(\beta^{-1/4})$.

## 2. What this rules out

The ordinary Wilson transfer in NS258 includes all temporal integrations, whereas $\mathcal K$ is a Monte Carlo update on four-dimensional histories. Its number of layers is not physical time. The obstruction prevents replacing the open-link metric in AR258 by the maximum elementary trace difference and simply seeking uniform contraction of the new metric. It does not exclude averaging signed responses on the actual Wilson distribution, using more layers or including additional observables. An independent hidden static sign or a bit of energy $2\pi/s$ leaves (1) intact and spoils a uniform physical loss. At $\beta=0$, by contrast, a full cover refreshes each free variable by independent Haar and wipes out every initial difference with the same prescribed links. Independent copies cannot improve (1), since one can vary just one coordinate.

This test follows the common-direction question in [the source record](sources258.md). Its signed variation keeps one shared flux on all incident faces. **Decision.** For NS258 (6) keep the actual probability of a coherent field in the law at each period. Neither extremal start comparison addresses the signed integral at matched running. No interacting calibration or continuum edge. Same-lineage working argument, independent review pending.

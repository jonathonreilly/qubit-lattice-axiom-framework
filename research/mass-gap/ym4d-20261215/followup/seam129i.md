# SC129i. The price of a spatial seam after integrating time links

21 December 2026 UTC. Working obstruction to improving the direct spatial reconnection in [FD129i §§2,3,5](decay129i.md). It concerns a particular comparison on common link labels. All constants below are absolute. No continuum conclusion.

Let $P$ be the pure isotropic SU(2) Wilson probability, cost $\beta(1-\operatorname{ReTr}U_p/2)$, probability Haar, on the ordinary torus with coordinates $t,u,y,z$ and even lengths $n,2L,Y,Z$, all at least four, $L\ge4$ even. Let $Q$ be the product of the two ordinary Wilson tori on the two halves in $u$, reconnecting only at their ends. Use identical positive-base link slots. Thus a forward $u$ link from $L-1$ goes to $L$ under $P$, to $0$ under $Q$. The analogous change at $2L-1$ is from $0$ to $L$. Use the original plaquette word, including orientations, as a function of the slots in both experiments.

Write $\mathcal A$ for the affinity $\int\sqrt{dP\,dQ}$ on the indicated observations and put
$$
           r(\beta)=\min\{\beta^2,\log(2+\beta)\},\qquad
           W=n Y Z.
$$
Then
$$
          \boxed{\qquad c W r(\beta)\le-\log\mathcal A
                            \le C W r(\beta) .\qquad}               \tag{1}
$$
This holds both on the complete paths and on the list of **just the spatial rows** with every time link integrated out.

In fact let $S$ be any set of triples $(t,y,z)$ at pairwise cyclic maximum distance at least two. Retain only the half traces $s_p$ of the original $u,y$ plaquettes based at these triples and $u=L-1$. Then
$$
                     c |S| r(\beta)\le-\log\mathcal A_S
                                  \le C |S| r(\beta).              \tag{2}
$$
A single time with every second $y,z$ suffices for an area exponent. Taking every second coordinate in all three directions gives $|S|=W/8$. A product of square roots dominates a minimum and Cauchy gives $\mathcal A^2/2\le\int\min(dP,dQ)$. Thus these estimates control the equal-prior optimal error as well, up to the constant factors and doubling of the exponent.

## 1. What the reconnected experiment shows

Under $Q$ the full marked words have independent Haar law. Indeed each uses one $y$ link based at $u=L$ from the second torus, all other links from the first. The $y$ links in the second torus have disjoint endpoints. Apply an independent Haar gauge at one endpoint of each there. Conditional on both original fields before this additional random gauge, all displayed words become independent Haar, and the transformed field still has law $Q$. The $s_p$ are therefore independent first coordinates on $S^3$. This gauge argument uses the two different incidences of the same slot list.

For a lower on $\mathcal A_S$, under $P$ condition on all links except these same $y$ links. No plaquette contains two of them. The conditional laws are independent with each density proportional to $\exp(\beta a\cdot x)$ on unit quaternions, $|a|\le6$, directly from the six staples. Multiplication by fixed neighboring links and inversion preserve Haar. At $\beta\le1$ each density differs from one by $O(\beta)$, so its divergence to Haar is at most $C\beta^2$ by the chi-square bound. At larger $\beta$ the maximum density is at most $C(1+\beta)^{3/2}$ by integrating within distance $(1+\beta)^{-1/2}$ of a maximizer. Divergence is bounded by the log maximum. Mix, project to half traces and use $-2\log\mathcal A_S\le D(P_S\Vert Q_S)$ by Jensen. This gives the upper in (2).

## 2. A signal in the original experiment

Set $F=\sum_{p\in S}s_p$, and let $\phi(v)$ be log partition under the original incidence with coefficient $v$ on $F$, all other half traces having coefficient $\beta$. Constants independent of the links are omitted. We have $\phi'(0)\ge0$.

Indeed reflect through the midpoints of the $u$ links from $L-1$ to $L$ and of those from $2L-1$ to $0$. At fixed crossing link values gauge them to identity by changing variables at the target vertices. The two sets of crossings have disjoint vertices, and all remaining link measures are Haar. Every crossing plaquette now reads the dot product of matching tangential links on the two halves. Terms within the halves occur in reflected pairs. On the crossing terms the kernels $\exp(b x\cdot x')$ at $b\ge0$ are positive semidefinite by the tensor series. Multiplication by one more crossing dot product preserves this property. Integration against the identical two half weights therefore gives nonnegative expectation for each omitted half trace. The removed subset can be arbitrary.

Fix an absolute $\beta_0>1$ to be chosen in §3. For $0\le v\le\beta\le\beta_0$,
$$
               \phi''(v)=\operatorname{Var}_v F
                                \ge d |S|,\qquad d=e^{-12\beta_0}/4.
$$
Condition on the complement of the selected $y$ links as above. Each density is at least $e^{-12\beta_0}$ against Haar. The conditional variance of a half trace is at least this fraction of its Haar variance, by minimizing the squared distance to constants. Add over the independent links. With $\tau=d\beta/2$ it follows that
$$
      \log E_P e^{-\tau F}
             =\phi(\beta-\tau)-\phi(\beta)
                         \le -d |S|\,\beta\tau/2 .
$$
The $Q$ log moment at $+\tau$ is at most $|S|\tau^2/2$ by symmetry and $\cosh\tau\le e^{\tau^2/2}$. Cauchy applied to the two densities with these opposite tilts gives
$$
           \log\mathcal A_S
                 \le\tfrac12 |S|(-d\beta\tau/2+\tau^2/2)
                 =-d^2\beta^2 |S|/16 .
$$

## 3. Large coupling

With $H_p=1-s_p$ the same unit-cube argument as [UC129i §2](uniform129i.md) gives
$$
                  \log E_P e^{(\beta/4)\sum_S H_p}
                                    \le C |S|\log(2+\beta).
$$
For clarity assign the mark at each selected base to the positive unit cube there, all others unmarked. In each direction apply Schatten Hölder on the whole product of the individual marked strip kernels, with exponent the even number of strips. Each factor gives the integral with that strip repeated in alternating reflected order, raised to the reciprocal of the number. Repeating in the remaining directions gives the geometric mean of the single-cube disseminated expectations. Each marked one has unnormalized integral at most one since each plaquette can occur in at most four incident cubes. The original integral has the small-ball lower used in UC129i. This proves the bound for arbitrary subsets, without assuming independence in $P$.

Put $\tau=\sqrt\beta$ for $\beta\ge16$. Convexity bounds $\log E_P e^{\tau\sum_S H_p}$ by $C |S|\log(2+\beta)/\sqrt\beta$. Under $Q$ the negative tilt has expectation at most $(C\tau^{-3/2})^{|S|}$ by Haar volume, since $H_p$ is half squared chord. Opposite-tilt Cauchy now gives $\log\mathcal A_S\le-c |S|\log(2+\beta)$ for $\beta\ge\beta_0$ with a sufficiently large absolute threshold. Together with §2 this proves (2) at all positive couplings.

## 4. The reverse price on the whole path

Projection increases affinity, so (2) gives the lower in (1). To bound the full-path cost for $\beta\le1$, sum the two directed relative entropies. Their normalizing logs cancel. Only $O(W)$ changed plaquette words appear, each multiplied by $\beta$. Each individual expectation under either law is $O(\beta)$ even for a word from the other incidence. Hold all but one link fixed and use the $O(\beta)$ difference of its density from Haar. Each word contains that link only once. This bounds the sum by $C W\beta^2$.

For $\beta\ge1$, consider the **whole tangential planes**, including the time links, at $u=0,L$. Partition each link into at most $C\beta^3$ measurable bins of chord diameter at most $\beta^{-1}$ by a finite sphere net. Under $P$ these plane lists have matching bin vectors with probability at least $\exp[-CW\log(2+\beta)]$. Indeed reflection through $u=L/2$ and $3L/2$ makes them conditionally independent with identical laws given the two separating planes. Sum the squared conditional bin probabilities and use Cauchy on the number of vectors.

On this event the action changes by at most $C W$ under reconnection. In each changed plaquette **only the target tangential link** is replaced, by its partner on the other plane. The other three slots coincide. The ratio of the two partition functions in the $u$ transfer is
$$
          Z_Q/Z_P=(\operatorname{Tr}T^L)^2/\operatorname{Tr}T^{2L}
                           \le \exp[C W\log(2+\beta)]
$$
by the period-four normalized bound of UC129i §4. Hence integrating just on that event gives the required affinity lower. This finishes (1).

## 5. Consequences for the rate attempt

The ordinary normalization alone has log price $o(W)$ when $L,n,Y,Z$ grow together at fixed coupling. In fact apply the argument of UC129i (4) in the $u$ direction with the shortest transverse length replacing $N$ and the other lengths even. The log ratio in §4 is at most twice the normalized log heat at $L$. The full spatial-history test still has price of order $W$ by (1). No subarea density comparison or change of measure with subarea relative entropy between these raw spatial histories is available. At strip length of order the spatial side this loss is of spatial volume order even after forgetting all time links.

The retained half traces are ordinary gauge-invariant plaquettes for $P$. Their words need not be closed loops for $Q$. The distinction is essential. The obstruction concerns using the same raw coordinates on both systems. It leaves open reconnection followed by a changed observation map, discarding every seam reading, or working directly with the normalized time transfer. A scalar pressure estimate can benefit from the normalization cancellation even though the full densities are separated.

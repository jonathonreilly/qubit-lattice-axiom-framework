# SA298. The two Wilson order posteriors almost never agree, even on a common array

30 December 2026 UTC. Working argument on [CH298 (1)–(5)](common298.md), [ST227 (2)](tilt227.md) and the collision estimate in [UF264 §4](fold264.md) using [JC254 (4)](join254.md). [Finite checks](seam298.py). Same-family scrutiny only. This attacks the signed Boolean ratio in CH298 §6.

## 1. A failure on typical arrays

Take the CH298 ordinary isotropic SU(2) thermal graphs with periods $s,t$ divisible by eight, $s,t,\beta\to\infty$, $\beta=O(\log N)$, $V=s^3$, $N=2tV$, $N\rho^4=O(1)$ and $\rho=(5/8)^q$. Keep all temporal links, integrated with probability Haar as in the actual transfer. Write $H$ for the common action, $C_i$ the action on the $6V$ temporal faces at the two seams for gluing $i$ (0 split, 1 joined). Put
$$
 B_{a,b}=\int e^{-H-a C_0-b C_1},\quad
 Q^{(0)}=B_{1,0},\quad Q^{(1)}=B_{0,1},\quad P=Q^{(1)}/Q^{(0)}.
$$
Hats denote the common-array averages of CH298. Given an array $z$, let $\pi_i$ be the posterior on all the bits proportional to $e^{-H-C_i}$. Its normalization against fair bits is $\widehat Q^{(i)}$. Then $W=e^{C_0-C_1}$ has $\pi_0$ mean $\widehat P=\widehat Q^{(1)}/\widehat Q^{(0)}$, but
$$
 \boxed{\log E_{\pi_0}(W/\widehat P)^2
       =12\beta V-\tfrac32 V\log\beta+O_P(V+\log\beta).}             \tag{1}
$$
Here and below the probability is over the product Haar arrays. For the posterior affinity $A=\sum\sqrt{\pi_0\pi_1}$ and overlap $D=\sum\min(\pi_0,\pi_1)$,
$$
             \log A,\ \log D=-\tfrac32 V\log\beta+O_P(V+\log\beta).    \tag{2}
$$
The observed arrays themselves have vanishing total variation distance by CH298 (2). The divergent cost in (1) belongs to direct reweighting **inside** that nearly identical observation. Given the array, $k$ independent split order draws give relative mean squared error $(E_{\pi_0}(W/\widehat P)^2-1)/k$. This does not price a different integrated estimator.

## 2. Mixed closings and their exact normalizations

At fixed $a,b>0$,
$$
      \log(B_{a,b}/Q^{(i)})=-\tfrac32 V\log\beta+O_{a,b}(V+\log\beta),
                    \qquad i=0,1.                                  \tag{3}
$$
For the lower at $i=0$, on each independent split circle the first spatial action and closing action are both $O(V)$ with probability at least $1/2$ by ST227. Quantize the first row at mesh $\beta^{-1/2}$. The spatial tree count of JC254 (4) uses $V+2$ free links and for each other link a distinct face with three known sides. The squared rounding radii have sum $O(V)$ on the good event. This gives at most $e^{CV}\beta^{3(V+2)/2}$ codes as in UF264. Only this spatial count is imported from the unprojected calculation. By Cauchy the independent good codes coincide with probability at least a quarter of the reciprocal. Then $C_1\le2C_0+CV$ by the chord triangle inequality. This proves the lower. Also $P\le1$ by the trace expansion, so it suffices for both denominators.

For the upper at $i=0$ integrate under the split law. Keep $e^{(1-a)_+ C_0}$ and retain from $e^{-b C_1}$ only one joined crossing over a spatial spanning tree. Average the split vertex gauges on the initial row whose spatial links are used on that wrong crossing. The entering temporal links on this crossing go to the **other** initial row in the split law. Thus only the spatial tree edges there change among the retained wrong faces. The split action and $C_0$ are invariant. Leaf integration yields $V-1$ factors $\int e^{-b\beta(1-\operatorname{Tr}U/2)}dU\le C_b\beta^{-3/2}$. Use ST227 (2) on $C_0$ at the fraction $(1-a)_+<1$ if positive. Reverse the roles and use the joined gauges for the other upper. This proves (3), in particular $-\log P=O(V+\log\beta)$.

## 3. Keeping the array while adding the seam terms

At each fixed $a,b>0$,
$$
                     \log(\widehat B_{a,b}/B_{a,b})=o_P(V).           \tag{4}
$$
First leave every link touching either initial row under exact Haar integration, masking just the other links. The latter form a common subgraph with the full vertex gauges at each of its vertices, since only the incidences at the two initial rows changed. Every normalized link density is bounded by $K=C_{a,b}(1+\beta)^{3/2}$ by CH298's one-link argument. The partially masked likelihood divided by its true integral differs from $R_0$ of CH298 by $o(1)$ in reference second norm. Here are the modifications in CH298 §§3–4. Only $O(V)$ faces are omitted, so their fixed-degree cost is $O_j(V/N)=o(1)$. Translation symmetry need not hold for $B_{a,b}$. Instead entropy and the cap lower on the integral give a sum of the ordinary common plaquette deficits at most $CN\log(2+\beta)/\beta$. On $j$ disjoint faces the squared error of the coefficient is at most $C_j$ times the sum of their deficits by bounded telescoping. Summing costs $O_j((N\rho^4)^j\log(2+\beta)/\beta)$. The factorial tail and the higher modes are unchanged. Positivity of the CH298 limit along every subsequence with convergent $N\rho^4$ shows the partial log likelihood is tight.

Insert the remaining $O(V)$ masks one link at a time. Conditional on the previous arrays the next ratio of partition sums is $A_{\rm link} f$ on an independent array, for a normalized single-link density $f$ between $e^{-C\beta}$ and $K$. Indeed conditional on every other matrix, even one integrated against a discrete measure, that link pays a bounded number of weighted faces, each linear in the quaternion up to a constant. Mixtures preserve the bounds. By CH298 (3) the ratio $X$ has mean one and $E(X-1)^2\le \rho K$. On $X\ge1/2$ bound $|\log X|\le2|X-1|$, and otherwise use the lower and Chebyshev. Thus $E|\log X|\le C(1+\beta)\sqrt{\rho K}=o(1)$ uniformly. Sum and apply Markov to prove (4).

## 4. The opposite extreme of the action

On just one initial row apply the alternating central gauge $(-1)^{x_1+x_2+x_3}$ in the **joined** geometry. It is periodic since $s$ is even. Implement the two endpoint signs on each link by multiplying only the last residue by their product. This transformation $G$ preserves the array law and acts simultaneously on every order. It preserves $H,C_1$. On one wrong crossing the two temporal links acquire opposite signs, on the other the far spatial edge changes sign. Thus all $6V$ split faces reverse trace and $C_0\mapsto12\beta V-C_0$. Exactly,
$$
 E_{\pi_0}W^2=e^{12\beta V}
          \frac{\widehat B_{1,2}(Gz)}{\widehat Q^{(0)}(z)}.
$$
Use (3)–(4) and CH298, which gives $\log\widehat P=\log P+o_P(1)$, to obtain (1). For (2) the affinity is $\widehat B_{1/2,1/2}/\sqrt{\widehat Q^{(0)}\widehat Q^{(1)}}$. The overlap lies between $\widehat B_{1,1}/\max_i\widehat Q^{(i)}$ and the affinity. This also checks the signs of the two normalizations.

## 5. Sparse adaptive changes fail too

Assume additionally $q=O(\beta)$. For every $0<\epsilon<3$, uniformly over couplings of the two order posteriors at a given array, the mass with Hamming distance at most $(3-\epsilon)V$ tends to zero in reference probability.

On each of the two joined seams take the $V-1$ temporal faces over a spatial spanning tree. Their $3V-2$ links form a forest in the split graph. The bottom tree with its attached temporal edges and the top tree are then in distinct circles. Under the split joint law of displays and posterior orders, on this forest the true links are independent Haar by gauges. Thus the arrays with the chosen bits there have their reference law with independent fair bits, since the density tilt on these links is one. For any **fixed** XOR change, the resulting joined tree holonomies are independent Haar by integrating the distinct top edges. Exponential Markov at parameter $1/\log^2\beta$ bounds the probability that their summed action is at most $V\log^2\beta$ by
$$
              e^V(C\log^2\beta/\beta)^{3(V-1)/2}.
$$
Changes of at most $(3/2-\epsilon/2)V$ of these $(3V-2)q$ bits cost at most $\exp((3/2-\epsilon/2)V\log\beta+O_\epsilon(V))$ by the binomial bound. Their union probability still vanishes. The two seam link sets are disjoint, so a successful sparse reassignment needs this event on at least one seam. Under the joined joint law both sums are below the threshold with probability tending to one by ST227. Pass each exceptional posterior probability to the reference arrays using the strictly positive subsequential limit of its $R_i$ from CH298. The two marginal exceptional probabilities bound the success of every coupling, even one designed using the entire array.

**Decision.** Retire direct split-posterior sampling of $W$ and sparse adaptive bit repair at this cost. Test intermediate simultaneous seam tilts or integrate the time interiors first. The $O(V+\log\beta)$ error in (3) still accommodates the massless comparison in CH298 §6. An analytically integrated independent bit of ratio $r^t\to1$ multiplies the purity by $(1+r^{2t})/(1+r^t)^2\to1/2$ at arbitrarily small stationary prior, leaving normalized array and order laws unchanged. No bound on the signed ratio at the required precision, physical edge, vacuum selection or nontrivial total construction follows. A fresh same-model read found no failing step in CH298. Its probability test at $41/50$ requires a **fixed** positive margin. No independent or formal standing.

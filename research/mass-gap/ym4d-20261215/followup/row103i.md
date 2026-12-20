# RC103i. Simultaneous comparison of the spatial plaquette radii

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof with [OA64 §2](outside64.md), the spatial part of [TP65 §2](pressure65.md) and the entropy rotation of [WP99 §4](winding99.md). Independent verification open. No framework premises.

Use the three-dimensional SU(2) Wilson probability on a periodic even side $s$, action $\beta\sum_p(1-\operatorname{Re}U_p)$, probability Haar. This is exactly an isolated spatial row with both temporal crossings removed. Let $V=s^3$, $\lambda=\sqrt\beta$, $J=\log(2\beta)$,
$$
     l=\lceil(\beta J)^{1/5}\rceil,\qquad
     \delta=J^{4/5}\beta^{-1/5}.
$$
Write $r_p=\lambda\theta(U_p)$ with principal quaternion angle. Take positive plaquettes once, so there are $3V$ indices. Let $P$ be the Euclidean projection onto ordinary real additive curls of periodic edge fields. For large $\beta$ and $s\ge 4l$ there is a coupling with three independent Gaussian fields of covariance $P$, collected in $Z_p\in\mathbb R^3$, such that
$$
                  \max_p E|r_p-|Z_p||^2\le C\delta .              \tag{1}
$$
Here the maximum is of individual expectations. No supremum of the random errors is bounded. The three variables of $Z_p$ will be used together. Their radii have a useful covariance summability that would be lost on treating the colour components separately.

## 1. An entropy estimate in open boxes

Partition each spatial axis into intervals with between $l$ and $2l$ vertices, using $\lfloor s/l\rfloor$ intervals with nearly equal lengths. Use the ordered coordinate tree from a corner in each open rectangular box. Set tree variables to identity, use $a_e=\lambda\log U_e$ on the remaining edges, and retain external links in the same endpoint frames. Reference Haar before the action stays product on these variables by tree integration as in TP65. The density per internal free triple is $c_\beta(\sin w/w)^2$ on $w=|a_e|/\lambda<\pi$, $c_\beta=(2\pi^2\lambda^3)^{-1}$.

Let $\mathbb P$ be the true law on these variables. Compare to $\mathbb Q$ with Haar external links and independent box Gaussians of energy
$Q=\frac12\sum_{\rm in}|F_p|^2$, $F_p=\sum_{e\in p}\pm a_e$,
using zero tree values. This is positive definite since a flat additive field on a box is a gradient. The internal face covariance per colour is the orthogonal projection onto box curls, since the section maps bijectively onto that image. Put $Z_0$ for the internal Gaussian integral with the $c_\beta$ factors. I claim
$$
          D(\mathbb P\Vert\mathbb Q)\le C V(J/l+l^4/\beta).        \tag{2}
$$

Under $\mathbb P$ the scaled chords of every spatial plaquette have bounded fourth norms by OA64 (2) for a single isolated row. The ordered tree fills each non-tree loop by at most $C l$ squares by commuting the last step backwards as in BX64. Thus $\|a_e\|_4\le C l$ by the triangle inequality and angle to chord comparison. The Gaussian bound holds as well by summing projected curls. The shifted action $H$ on internal faces has the expansion of IP103i §2. With $a_{p,i}$ the four signed readings in oriented order,
$$
 H_{\rm in}=Q+\lambda^{-1}\sum_{i<j}\sum_{p\ {\rm in}}
        F_p\cdot(a_{p,i}\times a_{p,j})+\mathcal E,\qquad
                 E|\mathcal E|\le C V l^4/\beta
$$
under either law. For each $i,j$ the expectation of the double sum over faces (with those two positions fixed) in the true law has absolute value at most $C l^2\sqrt{VD}$, with $D=D(\mathbb P\Vert\mathbb Q)$. To see it rotate the true list and two Gaussian copies by an orthogonal three-by-three matrix with first column $(1,1,1)^t/\sqrt3$. The augmented reference stays product, and the divergence stays $D$. Use $F$ from the first output and the two edge readings from the other two outputs. The squared norm of the first face conditional mean given the other outputs is bounded by twice the conditional divergence by the Gaussian exponential test. Cauchy, the chain rule and the fourth moments give the bound. On undoing the rotation multiply by $3^{3/2}$. Every noise pair contraction vanishes because all edge and face Gaussian covariances are scalar in colour. This is the zero-twist case of WP99 (7).

For the true partition $Z$ the density bound and the sign of omitted actions give
$$
         D\le\log Z_0-\log Z+\tfrac12 D+C V l^4/\beta .
$$
For the reverse comparison penalize in each Gaussian by adding half squares of all internal edge readings participating in external faces. There are $O(V/l)$ readings. Each costs $O(J)$ in log determinant and then has variance at most one. The covariance can only decrease. Independently in each box restrict to all $|a_e|\le\lambda$, losing probability at most $\beta^{-10}$ per box by the Gaussian tail bound with variance $\le C l^2$ and the polynomial box size. The law retains simultaneous sign symmetry. The sine log cost is $O(V l^2/\beta)$. Restrict all external links within chord $\beta^{-1}$ of identity by independent Haar, costing $O(V J/l)$ in log probability. External faces now have bounded mean shifted action each. The cubic has zero mean. Jensen as in WP99 §5, dropping the favorable penalty, gives $\log Z_0-\log Z\le C V(J/l+l^4/\beta)$. This proves (2) for every indicated side.

## 2. Transport and the periodic projection

The joint list $F$ under $\mathbb P$ has divergence at most (2) relative to the standard Gaussian on the internal image, by data processing. We use the squared-distance bound $2D$ for a coupling to a standard Gaussian in Euclidean coordinates on this image. Here is a direct justification. In one dimension let $T$ be the increasing quantile map from a standard Gaussian $G$ to the given law. In our application the input density in orthonormal image coordinates is positive in the interior of a bounded convex set and vanishes outside its closure. This follows from the link chart and the invertible linear section. The same interval property holds for the successive scalar conditionals on almost every prefix. The density is continuous and positive inside those intervals by integration of the bounded chart density at fixed finite sizes. The map is locally absolutely continuous and bounded. Changing variables and integrating by parts gives
$$
 D=\tfrac12 E|T(G)-G|^2+E[T'(G)-1-\log T'(G)] .
$$
The boundary term vanishes by boundedness, and $E T'$ is finite by integrating on compact intervals and increasing them. The entropy identity applies to almost every conditional by finite total divergence. Use successive conditional quantile transforms of independent standard normals and sum by chain rule. This proves the claimed transport bound. Recover the true internal field from $F$ and draw the external variables by their conditional law.

Write $P_b$ for the block projection on all internal curls, extended by zero on the omitted faces. The Gaussian just coupled is a standard Gaussian projected by $P_b$ in each colour. Complete it by independent standard normals on the orthogonal complement and apply $P$ to the resulting ambient standard Gaussian to get $Z$. Then
$$
                  \operatorname{Tr}(P_b-P)^2=O(V/l).              \tag{3}
$$
Indeed the restriction of any periodic curl to each box is a box curl. Hence $P_b P$ equals $P$ with the omitted rows set to zero. The trace of $P_b P$ differs from $\operatorname{Tr}P$ by at most the number of omitted faces. Also $\operatorname{Tr}P_b$ is the sum of the internal edge counts minus the vertex counts plus one per box, or $2V+O(V/l)$. On the torus $\operatorname{Tr}P=2(V-1)$, since at each nonzero Fourier index curl has rank two by exterior multiplication by the nonzero difference vector. At zero its rank vanishes. This proves (3), and symmetry gives the same diagonal value
$$
                   \sigma^2=P_{pp}=\tfrac23(1-1/V)               \tag{4}
$$
at every face.

For an internal plaquette the second norm of the error between $\lambda(U_p-1)$ in its assigned frame and the imaginary linear face is $O(l^2/\lambda)$ by multiplying the exponentials and using the fourth moments. For large arguments the same quadratic error bound follows from the Lipschitz exponential. The radius $r_p$ differs from the scaled chord by at most $C\lambda\theta(U_p)^2$, of second norm $O(1/\lambda)$ by OA64. Omitted radii have bounded second moment. Equations (2) and (3) therefore give
$$
                \sum_p E|r_p-|Z_p||^2\le C V\delta .
$$
Average the coupling over common translations and coordinate permutations, with the appropriate orientation signs on the additive forms. Both marginals are unchanged and the group is transitive on plaquette locations and orientations. This proves (1).

The comparison gives no uniform norm bound on the full transfer. In particular, summing a radius error over unrestricted destinations at fixed $\beta$ would still cost a spatial volume factor.

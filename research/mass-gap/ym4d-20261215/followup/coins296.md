# CC296. A countable row record with all links resampled

30 December 2026 UTC. Same-family working comparison on the actual Wilson transfer. [Finite checks](coins296.py). No empirical premise.

## 1. Independent choices at every private link

Use the stationary open temporal-gauge triple $(L,X,R)$ of [AR250 §1](all250.md), $\beta\ge2$, $8\mid s$, $N=3s^3$, isotropic pure four-dimensional SU(2), probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$ per face. The full row law uses the two Perron ends, both spatial half weights and the true squared divisor. On invariant functions its Markov operator $P$ includes temporal gauge integration. Work at fixed cutoff and side.

For each prescribed color $C$ sharing no spatial face there is a **countable** record $W$ such that given $W$ the whole middle row has a product law of Haar restrictions or fair mixtures of two such restrictions, independent of the neighboring rows. No continuous spins occur in $W$. For every invariant square-integrable $f$,
$$
 \frac12 E\operatorname{Var}(f(X)\mid L,R,X_{C^c})
 \ \le\ E\operatorname{Var}(f(X)\mid W)
 \ \le\ \left\langle f,\frac{1-P^2}{1+P^2}f\right\rangle.             \tag{1}
$$
The same record works for every input. A uniform choice among six colors included in $W$ gives the sum of the six lower terms divided by six. [AR250 (3)](all250.md) already treats a continuous product release with a gradient lower and has additional thermal estimates. Here the lower on the chosen conditional variance is direct and each spin is released inside a cell of positive Haar measure.

Given $Z=(L,R,X_{C^c})$ the color has independent densities $w_i(x)/m_i$ where $w_i=e^{\beta H_i\cdot x}$, $H_i$ the sum of six staples in quaternion coordinates, and $m_i=\int w_i$. Draw *two* independent candidates $a_i,b_i$ per link from this conditional law. Choose one using a private fair coin. Equivalently, start with an actual row as the first candidates and randomly relabel the two per link with fresh coins. The conditional law of $X$ given the ordered pairs and $Z$ uses the fair choices independently. Before those choices the joint density of the other row spins and the pairs given $L,R$ is proportional to
$$
   \prod_{p\ {\rm off}\ C} e^{-\beta h_p}
            \prod_{i\in C}\frac{w_i(a_i)w_i(b_i)}{m_i} .             \tag{2}
$$
The first product uses the spatial and two temporal face lists incident on this row but missing the color. The **single** denominator per link comes from integrating the original spin once before generating the pair. Omitting it changes the distribution of the exterior.

For every positive continuous factor $g$ in (2), freeze $L,R$. Use a fixed nested partition of the quaternion sphere of mesh at most $c2^{-j}/\beta$ at level $j\ge0$, for instance by dyadically subdividing ambient coordinate cubes starting at the next dyadic precision above $\beta$. Keep positive-measure cells with a boundary convention modulo null sets. On the product cells of the spins of this factor let $g_j$ be its infimum there, $g_{-1}=0$. Assign a random level with probabilities $(g_j-g_{j-1})/g$ at the realized sample, independently per factor. They sum to one. The unnormalized joint density with all levels fixed is a product of nonnegative cell constants.

Retain only the maximum level at each variable and that variable's cell at that level, including both ordered candidates, never the choice coins. On the product of these final cells every compatible assignment of factor levels has constant density. Summing the assignments proves the claimed conditional product law even after conditioning on $L,R$. Each factor has bounded arity and $\log g$ Lipschitz constant $O(\beta)$, since varying one link changes each staple by at most the chord change and the same log comparison passes through $m_i$. Thus the conditional tail above $j$ is $1-g_j/g\le C2^{-j}$. Each variable touches a bounded number of factors. The expected whole description uses $O(N\log(2\beta))$ bits by unary levels and the cube indices, even at prescribed neighboring rows. This is an expected length, not a finite alphabet or a claim that the posterior is cheap to sample.

To prove the lower, reveal also $Z$ and every precise candidate. Conditional on $Z$ decompose $f$ in the product of the constant and centered spaces of the private variables. The squared prediction norm for a term supported on subset $S$ is multiplied by $2^{-|S|}$ after averaging the candidates. For a centered one-link reading this follows from averaging two independent values. Tensor products and orthogonality give the assertion for all terms. Thus at least half the original conditional variance is lost. Hiding the continuous data can only increase the loss. For the upper, by conditional independence the prediction given $W$ is at least as good as any predictor using just $L,R$. Try $a(L)+a(R)$ with $a=P(1+P^2)^{-1}f$. The neighbor covariance uses $P^2$, yielding (1).

## 2. One shared choice across the entire row

At any integer $M\ge1$ take a stationary anchor and $r\ge2$ conditionally independent true forward paths of length $M+1$ from it. For each endpoint at step $M$ introduce the same dyadic decomposition using $C=\varnothing$ conditional on both immediate neighbors. Retain all $r$ cell records and hide a single uniform index selecting one **whole** endpoint $Y$. For their list $U$,
$$
 (1-1/r)\langle f,(I-P^{2M})f\rangle
    \le E\operatorname{Var}(f(Y)\mid U)
    \le \langle f,(I-P^{2M})f\rangle .                              \tag{3}
$$
Indeed, exposing all exact endpoints leaves the variance of one uniform choice. Given the anchor its expectation is $1-1/r$ times the one-end conditional variance. For the other side the endpoints given the records have their separate product-cell laws even after conditioning on the anchor, by the path Markov property. Predicting with the anchor costs the right side. The variational estimate is unchanged on every true centered normalized survivor after every wait. This is a mixture of $r$ product laws, generally **not** a product. The anchor and paths are not in the record.

For $r=2$ a single stationary path at times $-M,M$ around a central row supplies the two endpoints by reversibility, keeping one further step beyond both. Repeating one endpoint invalidates the lower. The description costs $O(rN\log(2\beta))$ expected bits and the construction uses $r$ independent conditional paths of length $M+1$. At $r=\lceil\sqrt M\rceil$ the gain is only relative error $1/r$. The (3) variance on a unit sign with ratio $e^{-1/m}$ is bounded away from zero at $M/m\to A>0$. For $e^{-2\pi/s}$ with $s/m\to\infty$ it tends to zero, and a hidden static sign gives zero. These are comparison laws using exact endpoint choices, not SU(2) phases.

**Decision.** (3) discriminates these controls but still requires the full conditional paths. Do not infer an edge from the alphabet. For cheaper choices that could replace these endpoints, (1) uses a single pair of neighbors but the exterior can predict a collective sign. Test a lower on the actual $M^2$ parity schedule of [PP295 (6)](pairs295.md), including the adverse [CU295](cubic295.md) geometry, before treating private choices as a substitute. Keep the [SG296](shift296.md) all-state bound and the [source distinctions](sources296.md). Nontrivial total matching, simple limiting vacuum and a uniform physical loss are open.

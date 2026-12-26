# Two competing phases inside the real integral

26 December 2026 UTC. Same-family exploratory argument. The test concerns [the signed exterior estimate (1)](sources204b.md) with the true period subtraction and the positive part **after** subtraction. The first implication applies to the stated Wilson marginals if its fluctuation hypothesis holds. The example realizes the hypothesis in a different isotropic local model. No empirical or framework input.

## 1. A sufficient condition for failure

Write $N=VB$ and $t=jB$ for $j=1,2$. Work at a fixed cutoff, along unbounded sizes. Take a point $x_0$ in the integration interval with a fixed positive margin on both sides. It may vary with size. For the real base law $\nu_{t,x_0}$ put
$$
 X_j=\frac{\ell'(x_0)/(jN)-a_j}{A},\qquad
 Y_j=\frac{[\ell(y)-\ell(x_0)]/(jN)-b_j}{D},
$$
where the centers may differ, $A,D$ are positive and bounded below, and $|X_j|,|Y_j|\le C$. Suppose each pair can be coupled to a fair sign $S_j$ with
$$
 E(|X_j-S_j|+|Y_j-S_j|)\le\eta.                                 \tag{1}
$$
Require this for all admissible $y$ if the endpoint may be selected. In fact, with a strict margin in (1) at $y=\beta$, $|\ell'|\le C'jN$ suffices to extend it to any $o(1)$ displacement. Assume also $|\ell''|\le C'jN$ as for the Wilson exterior. For $\eta$ sufficiently small depending on $C$, uniformly for all sufficiently large $Q$,
$$
 \int_{|x-x_0|\le 1/(50AN)} [T_Q(x;y)]_+\,dx
       \ \ge\ \frac cV\left(\frac{ND}{0.9}\right)^Q .          \tag{2}
$$
In particular this defeats every diverging choice $Q<B/2$ in that test. This is a sufficient condition. Neither the occurrence nor the exclusion of (1) for Wilson has been shown.

**Proof.** Use $u=AN(x-x_0)$, $z=NDw$. In the $j$th score ratio of [TS204b §1](telescope204b.md), subtract the deterministic $jNa_j$ from the score and divide by $AN$. Call the resulting function $K_j(u,z)$. The ratio uses the weight $\exp(\ell(x)+w[\ell(y)-\ell(x)])$ against the unweighted reference. After factoring out constants and changing to the base law at $x_0$, its denominator and numerator are
$$
 E\exp(j uX_j+j zY_j+O(N^{-1})),\qquad
 E\big[(jX_j+O(N^{-1}))\exp(j uX_j+j zY_j+O(N^{-1}))\big].
$$
On $|u|\le1/50$, $|z|\le1.1$, the errors and their first real $u$ derivatives are uniform, by Taylor's inequality. Thus these functions and their $u$ derivatives differ from $\cosh(j(u+z))$ and $j\sinh(j(u+z))$ and their respective derivatives by $O_C(\eta)+O(N^{-1})$. This uses bounded Lipschitz tests of (1) on the fixed square. The estimates hold also for $z$ derivatives on a smaller disk.

On $|z|\le1$ the first denominator has no zero. The second has exactly two simple zeros $\zeta(u),\overline{\zeta(u)}$, by Rouché on the unit circle and on small circles about $-u\pm i\pi/4$. The upper zero and the residue $R$ of $K_2$ there are arbitrarily close in $C^1$ to $-u+i\pi/4$ and $1$, by implicit differentiation and the simple pole formula. In particular $|\zeta|<0.9$, $|R|>1/2$, $1<\partial_u\arg\zeta<2$ and $|\partial_u\arg R|<1$. Expansion after removing the two poles gives
$$
 [z^Q](2K_1-K_2)=2\Re(R\zeta^{-Q-1})+O(1)
$$
by Cauchy on the unit circle. The sign here uses the minus on the longer period. The phase $(Q+1)\arg\zeta-\arg R$ traverses the interval with speed between $Q$ and $3Q$ for $Q$ large. Its cosine exceeds $1/2$ on a set of $u$ of measure bounded below, by counting whole turns. This avoids choosing the parity of $Q$ or replacing a zero by an approximation raised to high powers. Multiply by $(AN/V)(ND)^Q$ and integrate with $dx=du/(AN)$ to obtain (2).

The argument also works on three periods with fixed nonzero coefficients on the longest. Assume (1) for all three, take radius $0.7$ and zeros near $-u\pm i\pi/6$ for $j=3$, and replace $0.9$ in (2) by $0.6$. The remainder is $O(0.7^{-Q})$, the phase speed remains comparable to $Q$ and a negative coefficient on the pole pair just shifts the cosine by $\pi$.

## 2. A fixed local action with the same one-link integral

Let $\phi(z)=\int_{SU(2)}e^{z\operatorname{Tr} U/2}\,dU$ with probability Haar, $h(x)=\tfrac12\log\phi(x)$, $J(x)=h(2x)$. Take one sign per spacetime site, independent reference probabilities proportional to $e^{-H\sigma_i}$ for a fixed large $H=h(x_0)$. This reference can be read as a threshold of independent Haar variables. Put
$$
 \ell(x)=\sum_i\log\phi(x\mathbf1_{\sigma_i=+1})
  +\sum_{\langle i,k\rangle}\log\phi(2x\mathbf1_{\sigma_i=\sigma_k}).
$$
Each term integrates a separate Haar spin with a linear source. This gives five independent integrations per site before conditioning, with amplitudes $0,1,2$. The exterior is the ordinary isotropic four-dimensional nearest-neighbor Ising model with bond coefficient $J(x)$ and field $h(x)-H$. Its row transfer with both spatial halves is entrywise positive and positive definite for $x>0$, by the two eigenvalues of the single-bond matrix and positive diagonal congruence. All couplings and the reference are independent of the box. This differs from Wilson in the incidence and functions of the exterior variables. In particular its sign field is a physical local variable. Here locality and product reference give the initial cancellation of TS204b through every $Q<B/2$ by the same lifting proof.

**Concentration at $x_0$.** At zero effective field, expand each bond as $e^J[(1-p)+p\mathbf1_{\sigma_i=\sigma_k}]$, $p=1-e^{-2J}$. Each occupied-edge graph has the independent Bernoulli weight times two per connected component. The signs are independent and fair per component. Given all other edges a bond has probability at least $p/(2-p)=\tanh J$ of occupation. Consequently the probability of any given $n$ vacancies is at most $q^n$, $q=1-\tanh J$.

In a two-coordinate torus of sides between $B$ and $s$, two specified sites fail to be connected within that plane with probability at most
$$
 C\sum_{n\ge4} n^2 (3q)^n+C s^2\sum_{n\ge B}(3q)^n.              \tag{3}
$$
Indeed the edge boundary of the first component is a collection of vacant dual edges of even degree. Decompose into edge-disjoint simple cycles. A path to the second site crosses their union oddly. A cycle shorter than $B$ is contractible, and if crossed oddly its lifted disk contains one of the two sites up to translation. It has $O(n^2)$ possible starts near that site. For longer cycles count all starts. After the first step there are at most three choices per step. For two arbitrary spacetime sites connect through one intermediate site using planes $12$ and $34$ and add the two errors. The argument uses even sizes with $B\le s$ as eventually holds here, including periods $2B,3B$ once $3B\le s$.

Take $s=mL$, $B\sim C_*m\log L$, first $L\to\infty$ at each sufficiently large $m$. For $x_0$ large (3) is arbitrarily small uniformly eventually. Hence the mean spin $P$ and the sum $W$ of equal-or-opposite products $\sigma_i\sigma_k$ over bonds divided by site count satisfy
$$
 E|P-\sigma_0|+E|W-4|\ll1
$$
with arbitrarily small right side, by conditioning on connectivity. Take $A=h'(x_0)$, $D=h(y)-H$, and remove all deterministic terms and the contribution of $W=4$ from both centers. Then $X=P+(J'(x_0)/A)(W-4)$ and $Y=P+((J(y)-J(x_0))/D)(W-4)$. Both ratios are uniformly bounded for all $y>x_0$ since $h'$ is increasing to $1/2$ by exponential tilting toward the Haar essential maximum. Thus (1) holds for $y\ge x_0+1$. A pure one-phase selection at the crossing would change these inputs. The periodic identity uses both phases.

**Endpoint.** For large $\beta$ divide the partition function by the all-plus contribution. Connected minus sets $C$ have weights
$$
 z^{|C|} e^{-2(h(\beta)-H)|C|-2J(\beta)|\partial C|},
$$
with disjoint nonadjacent components and $z=1$ at evaluation. For $|z|\le2$ every ratio for deleting a vertex from the allowed sites differs from one by at most
$$
 \sum_{k\ge1} 8^{2(k-1)}(2e^{-2(h(\beta)-H)})^k2^{9k}<1/2.
$$
Indeed condition on its component if present. A tree walk counts connected sets, and removing the remaining closed neighborhood costs at most $2^{9k}$ by induction. Boundary edges always refer to the full torus. Summing analytic logs of the ratios bounds the log by $O(Vt)$. In the multivariate vertex expansion of that log, disconnected supports vanish by factorization. A connected support on fewer than $B$ vertices lifts uniquely after rooting, because the displacement of each simple cycle has magnitude below $B$. The full boundary count depends only on the induced edges and degrees. Thus $2\log F_B-\log F_{2B}$ has no terms below degree $B$, including cancellation of the all-plus constants. Cauchy gives $0\le G_B/V\le C B 2^{-B}$ at the actual endpoint. At each fixed spatial volume the same estimate holds for arbitrarily large $B$ by lifting only in time. Taking $B$th roots there shows that every nonprincipal Perron-normalized eigenvalue is at most $1/2$.

One can keep a finite positive physical edge. Tensor four independent sign species, each interacting along one coordinate alone with coefficient $h(x)$ via the same equal-sign integral. Coordinate permutations exchange species. Choose $\tanh h(\beta_m)=e^{-E/m}$ with fixed $E>0$, hence $\beta_m\sim\log m$. Only the temporal species contributes to the doubled heat, adding
$2\log(1+e^{-EB/m})-\log(1+e^{-2EB/m})$ per spatial site. The other species have rank-one time transfers. The physical edge of the product is exactly $E$ for large $m$. In the cumulant ratio the additional terms are analytic and bounded after the same scaling on $|z|\le1$ near $u=0$. Indeed the temporal ring has partition proportional to $\cosh(v)^t(1+\tanh(v)^t)$, $v=h(x)+z(h(y)-h(x))/(ND)$ near the fixed $H$, with $|\tanh(v)|$ uniformly below one. Its score divided by site count is bounded there. Spatial rings cancel exactly. Thus these terms contribute only to the bounded remainder in §1. The obstruction already holds with the first, positive definite, isotropic transfer on its own. There is no relativistic identification of the auxiliary chains.

**Decision.** A positive endpoint gap, bounded local Haar integrations, finite-volume Perron simplicity, coordinate symmetry and a successful endpoint displacement alone leave (2) possible. The missing Wilson input includes exclusion or signed cancellation of such intermediate fluctuations on the very same periodic laws. Taking the positive part after integration over a neighborhood would retain cancellations that (2) loses. A fixed selected endpoint phase does not select an intermediate law.

**Method and search.** Compare Aydin Deger, Fredrik Brange and Christian Flindt [p. 3, (10)–(14)](https://arxiv.org/pdf/2006.15125#page=3) for the high-cumulant oscillation from a leading zero pair, and Marek Biskup, Christian Borgs, Jennifer T. Chayes, Logan J. Kleinwaks and Roman Kotecký [pp. 11–12, Theorem 2.3 and (2.17)–(2.18)](https://arxiv.org/pdf/math-ph/0304007#page=11) for competing phases under their assumptions. Here the two-period residue estimate uses a mixed score, uniform remainders and a real interval. The thin tori are handled directly. Repo searches on main for exterior cumulant, false negative and vacuum simplicity returned no matching code hits. The mass gap PR search included #10114, #10133, #10134 and #10135. The comparison here is to TS204b §3 and [RJ204b](jets204b.md) on the target branch. No source is used to infer an interacting Wilson transition.

[Exact tests](compete205b.py) compare two phase coefficients, displaced signs and winding cancellation with a deliberately changed sign and an independently sampled score.

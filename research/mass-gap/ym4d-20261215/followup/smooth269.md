# SM269. Smooth erasure and finite prediction tables for the retained Wilson records

29 December 2026 UTC. Working argument with the ordinary isotropic SU(2) law of [DE269](dense269.md), both spatial half actions, integrated temporal links and each transfer's own Perron divisor. [Controls](smooth269.py). Same-family work.

## 1. An exact split on the whole group

Keep the prescribed set $C$ of $N$ spatial links sharing no face. Write $B$ for the other spatial links. For each $i\in C$, $v=v_i(B)$ is its prescribed unit anchor staple and $F=F_i$ is the sum of the four spatial staples and the two transported temporal neighbors. Use probability Haar on the unit quaternions and $J(b)=\int e^{b x_1}\,dx$. Put $A=8$ and $u=|F-Av|\ge2$. In the unnormalized integral split
$$
 h(x)=e^{\beta F\cdot x}=b(x)+(h(x)-b(x)),\qquad
 b(x)=\tfrac12 e^{-\beta u}e^{A\beta v\cdot x}.                     \tag{1}
$$
Thus $0<b\le h/2$ by Cauchy. On the first component erase $x$, integrating it with factor $b_* = e^{-\beta u}J(A\beta)/2$. The conditional probability of this component given the pins is $a=b_*/J(\beta|F|)$. Its fill density $\nu(x)=e^{A\beta v\cdot x}/J(A\beta)$ depends only on $B$. On a survivor keep the factor $h-b$. Given the pins, the splits are independent because the original conditional is a product. Given a sampled link and the pins the posterior hole probability is $b(x)/h(x)$.

The arguments of [DE269 (1)–(3)](dense269.md) for reconstruction, the hole count and the heat comparison apply with possibly different constants. In particular the product reconstruction and both data processings are exact with this $\nu$. To check the density of holes, use the regular fields in DE269 with $\sqrt\beta|F-6v|\le L$ for fixed $L$. Then
$$
 0\le |F|+u-A\le (1/6+1/2)|F-6v|^2.
$$
Indeed $|tv+e|\le t+v\cdot e+|e|^2/(2t)$ for $t>0$ by concavity of the square root. Use $t=6,2$ and opposite errors. Also $J(y)\asymp e^y/(1+y)^{3/2}$ for $y\ge0$ by integrating the first-coordinate density proportional to $\sqrt{1-x_1^2}$ near one and bounding the remaining tail. Thus $a\ge c_L>0$ on regular fields for large $\beta$ since $|F|\ge3$ there. For bounded $\beta$ use compactness. This is the only lower bound on the split probability required in the count argument. In particular the probability of a hole given an arbitrary sampled $x$ need not have a uniform positive lower bound as $\beta\to\infty$.

For background on the split, see Gareth O. Roberts and Jeffrey S. Rosenthal, [General state space Markov chains and MCMC algorithms](https://arxiv.org/pdf/math/0404033#page=24), §4.2, coupling construction step 2 and the marginal check on the next page, crediting Nummelin and Athreya and Ney. Here the shared part is chosen conditionally at each link. The reference can depend on the retained $B$, and no coupling time or joint minorization uniform over all rows is supplied by that construction.

## 2. The squared likelihood is still locally approximable

Use $W,Q,P$ of [KL269 (1)](stationary269.md) for the resulting pair of retained records. Expose the two masks first, charging their exact costs. Then reveal all continuous retained entries one link at a time in any common order. For each fixed mask and each prefix the three conditional densities on the next link have positive piecewise polynomial approximations relative to Haar, with
$$
 \text{relative error }O(s^{-16}),\qquad
 \text{cells }O((1+\beta)^3),\qquad
 \text{degree per cell }O(\log s).                                   \tag{2}
$$
The assertion includes a link of $B$ on which a fill law depends. In particular there are $O((1+\beta)^3(\log s)^3)$ coefficients per density. The claim concerns each given history. It gives no bound on the number of histories or the work of computing their coefficients.

**Proof.** First vary one retained quaternion $z$ in the complete density $W$. Put the Perron endpoints at the two exterior rows, one beyond each tested row, and keep the temporal links inside this integral. Group the six incident factors at each $i\in C$ as in (1). The marked factors are $b_*$ or $h-b$, and ungrouped faces keep their ordinary weights. All are strictly positive. Only an absolute number of factors involve $z$, since each link meets six faces and each chosen anchor belongs to one of those incident groups when it involves $z$. The same reasoning with independent segments applies to $Q$. No derivative of a Perron function is needed.

Use eight charts given by a largest absolute quaternion coordinate and its sign, with fixed tie breaking. This coordinate has magnitude at least $1/2$ and is recovered by a square root in the other three coordinates. About every real chart point the coordinate formulas have uniformly bounded holomorphic extensions and first derivatives on a polydisc of fixed radius. Products and conjugation of quaternions use the complexification of the real polynomial formulas, so dot products here are bilinear. The positive square root in $u$ extends the same way since $u^2\ge4$ on the real set. All fields involve a bounded number of unit inputs.

In a smaller polydisc of radius $r=c/(1+\beta)$, each exponential changes from its value at the real center by a relative $O(c)$ uniformly in all other variables. This also holds for $b_*$ and for $h-b$, using $h-b\ge h/2$ at the center to control subtraction. Multiplying the bounded number of changed factors and integrating the other variables preserves this relative estimate by positivity at the center. The complex extension of each integral is holomorphic by local domination. Choose $c$ small enough that $Q$ stays within half its real value there. Now the **complete** density $P=W^2/(Z_D Q)$ has the same type of estimate. Form this ratio before integrating any unrevealed retained entries. Positive integration again propagates the estimate, and dividing by the density of the fixed prefix changes neither the relative bound nor the analytic radius. A ratio of prefix marginals in place of this order of operations could give a different conditional.

Partition each chart into pieces inside polydiscs of radius $r/4$ about real points of the chart, using a cubic grid and one point of each nonempty piece. Truncate the three-variable Taylor series at total degree $d=\lceil20\log_2 s\rceil$. Cauchy's coefficient estimate bounds the tail relative to the center by $C\sum_{j>d}\binom{j+2}{2}4^{-j}=O(s^{-16})$. Compare to the real density on the piece and normalize the resulting positive table by its own Haar integral. This gives (2) for all sufficiently large $s$.

On real unit tangents the logarithmic derivative of each true density is $O(1+\beta)$ by the same estimates. The sphere has bounded diameter, so each normalized log density has absolute value $O(1+\beta)$. Consequently using all three normalized tables, including the one weighting each conditional entropy, changes either relative entropy by $O((1+\beta)s^{-16})$. At $s=2M$, $M/m\to A_0>0$ and $\beta=O(\log m)$ the complete cost on any exact stationary draw changes by $O(s^{-12})$. For example a limiting lower at least $49/50$ on the stationary probability that the approximate sum is at most $0.049$ suffices for [KL269 (4)](stationary269.md). An indicator at an unchanged threshold need not be uniformly approximated by a small deterministic change of its input.

## 3. A finite test that also discretizes the Perron problem

One can instead use a **single finite alphabet for every link**, including the temporal links. This changes the stationary law. The comparison back to Wilson uses the full normalized heat, with no assertion that the stationary vectors are close.

Choose a positive probability cubature $\rho$ on $S^3$ exact on polynomials through
$$
 l=\lceil16\beta(\exp(1)-1)+20\log s\rceil
$$
and invariant under inversion. It needs only $O((1+\beta+\log s)^3)$ nodes. Indeed the restricted polynomial dimension is $O((1+l)^3)$ by eliminating powers of the fourth coordinate above one. The integral vector of basis values belongs to the convex hull of their compact image by approximation and compactness. Eliminate dependencies among the weights by moving to a zero weight along an affine dependence until at most the dimension many remain, including the constant basis function. Average with the inverse rule. This is the compact case of V. Tchakaloff's construction, compare Christian Bayer and Josef Teichmann, [The proof of Tchakaloff's Theorem](https://arxiv.org/pdf/math/0502473#page=4), Corollary 2 and the monomial map on p. 4, Theorem 2 on p. 5.

For every $|F|\le8$, the positive integrand $e^{\beta F\cdot x}$ is approximated to relative error $s^{-20}$ by the degree-$l$ exponential series at $8\beta+\beta F\cdot x$, times $e^{-8\beta}$. Use the exponential Markov bound on the Poisson upper tail as in [LS268 §2](score268.md). Thus its two integrals differ by a factor $\exp(O(s^{-20}))$ uniformly at every pin. At any even period $t\ge4$ replace all $4ts^3$ Haar weights one at a time in the **raw** Wilson partition. Each link occurs linearly in the exponent through at most six faces, including at intermediate mixtures of integration rules. With $T_\rho$ the same two-half-action transfer using $\rho$ throughout,
$$
 \left|\log\frac{\operatorname{Tr}T_\rho^t}{\operatorname{Tr}T^t}\right|
 \le C t s^{-17}.
$$
The finite kernel is strictly positive and symmetric by inversion of the crossing links. Use the row product weights as the Hilbert measure. No gauge projection or positive semidefiniteness of the finite rule is presumed. Divide by $t$ and send even $t$ to infinity at fixed side and coupling to compare the two log Perron norms to $O(s^{-17})$. Hence at $M\asymp s$,
$$
 \boxed{\qquad |\log Z_\rho(M)-\log Z(M)|\le C s^{-16}.\qquad}         \tag{3}
$$

On the finite stationary path use (1) with $J(A\beta)$ replaced by the actual sum $\int e^{A\beta v\cdot x}\,d\rho(x)$, and similarly for $F$. Do not assume rotational invariance of $\rho$. Product filling given the record uses only these finite sums. The two conditional independence arguments of DE269 apply with the raw neighboring rows and the crossing variables integrated inside the endpoint channels. Thus $Z_\rho(M)\le Z_{D,\rho}\le Z_\rho(M-4)$, since a stationary symmetric transfer gives the squared kernel integral at every even period. Alternatively keep all finite rows without masks. If [KL269 (4)](stationary269.md) holds on **either** finite experiment, it forces the required strict Wilson upper by (3). Apply [OR263 (1)](orbit263.md) to the original Wilson transfer only. No assumption transferring the DE269 weighted exceptional event or the probability of a threshold event between the two stationary laws is used.

The finite row size still grows exponentially with the number of links. The result asks for the bound along the running, not a calculation at one finite size.

**Decision.** The smooth split removes moving cap boundaries even in the denominator of the lifted law. It preserves the positive density of holes, including the weighted exception bound on slow directions. The mask costs and the sum over the remaining histories still require a Wilson upper. Neither nontrivial matching, unselected uniqueness nor the physical edge follows from the approximation.

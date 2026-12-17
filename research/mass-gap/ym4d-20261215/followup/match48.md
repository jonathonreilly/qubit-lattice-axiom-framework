# MP48. Bounded heat at one physical size gives spatial continuity and polynomial approximation ranks

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, matching48, same-family exploratory argument on [1442c56c](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/1442c56c61e969bf48dd42a8d426f6962e0afde6). No independent verification or empirical premise.

Use [PC46 §1](compact46.md), ordinary isotropic Wilson SU(2), half trace, probability Haar, stationary time first at even spatial side $n$, $m=1/a$ dyadic tending to infinity, $n/m\to\infty$. Keep the coupling across all boxes. Assume **only PC46 (2)** for the following two claims. There are even $4\le j\le s_0/2$, $s_0/m\asymp1$, with $\operatorname{Tr}\Pi_0 R_{s_0}^j=O(1)$ including the vacuum and normalized by the ordinary Perron value.

* All the buffered balls PC46 (1) satisfy its spatial modulus (7). In particular its separable total extraction in §3 works without the additional long-time condition (6). This supplies substantially less momentum information than [CC46 (2)](compactcritic46.md).
* At each fixed $A,t>0$ the whole ball admits Hilbert norm error $\varepsilon$ by projection onto a subspace of dimension $O_{A,t}(\varepsilon^{-p_{A,t}})$ for some finite $p_{A,t}$. The weight for the intermediate Hilbert factorization is specified below.

This would include the nonzero Gram reading at the [MC35 §4](matching35.md) crossing if the heat bound holds there. It is unproved at that coupling. No symmetry under exchange of time with space in the stationary limit, Yang–Mills identification, simple vacuum or positive gap is asserted.

## 1. Pack a signed square before changing the box

Use $p_*$ equal to log partition per site on $s_0^4$ and divide every rectangular integral by $\exp(p_*\,\mathrm{volume})$, every transfer by $\exp(p_*\,\mathrm{slice\ size})$. Denote the resulting unnormalized integral by $[\cdot]$. All rectangles of periods at least $s_0$ have $[1]\le1$. The ordinary transfer in each cut has norm at most one. Also
$$
       0\le p_*-n^{-3}\log\lambda_n\le C s_0^{-4}
$$
for the original Perron top. These follow by monotonicity and the pressure secants of [MX46 §1](mixcritic46.md), since $Z_{s_0/2}(s_0)\le8\operatorname{Tr}\Pi_0 R_{s_0}^j$. In particular on bounded multiples of $s_0$ the reference costs only a constant. Brackets below retain this normalization even when changing a period.

Take $s$ a multiple of $2^{16}$ with $s/m$ tending to a sufficiently large **fixed** $S$, $s/2^{14}\ge s_0$, $S>2^{17}(1+A)$. Write $b=s/2$. For a real bounded gauge-invariant $B$ strictly inside the positive time half $[0,b]$ and a spatial $b^3$ cell, write $B_g$ for its eight spatial images about the three coordinate cuts through zero. With $P_n$ stationary and $\theta$ time reflection,
$$
   (P_n[(\theta B)B])^8
       \le C_S\left[\prod_{g}(\theta B_g) B_g\right]_{s^4}.             \tag{1}
$$
Here $P_n[\cdot]$ is probability expectation. To see this let $q$ be the largest power of two at most $n/b$. Starting with $(\theta B)B$, double the marked block by reflection across its end in one spatial direction at a time until there are $q^3$ cells. Each doubling gives $P_n[X\theta_i X]\ge (P_n X)^2$ by site reflection positivity with constant one, valid by finite time circles and passage to stationarity. Before doubling the extent is at most $n/2$. The result is $(\theta C)C$ with $C$ the product of the spatial copies.

Its expectation is bounded by $\exp((p_*-n^{-3}\log\lambda_n)n^3s)[(\theta C)C]_{s,n,n,n}$ by retaining the Perron column in the squared Hilbert–Schmidt norm of the width-$b$ marked kernel as in CC46 §2. Apply spatial trace Hölder along each remaining long axis. For $q$ slabs of width $b$ and remainder $d=n-qb$, use exponents $2n/s$ for the slabs and $n/d$ for a positive remainder. Replace the slab norms by Hilbert–Schmidt norms. The remainder contributes at most one since $\operatorname{Tr}D^s\le1$ for the unmarked normalized transfer $D$. Each squared slab norm has its reflected image and period $s$. Inducting yields the bracket in (1) to power $q^3/8$. All spatial patterns after doubling alternate orientation, so the final brackets coincide by reflections and translations. Take power $8/q^3$ and use $n/q<2b$. No sign has been dropped. The same upper bound holds with $(P_n B)^{16}$ on the left by time reflection positivity.

## 2. Two variable gaps remove a tangential shift

Here is a useful finite-volume limiting argument. Cut a rectangle normal to one spatial axis $y$. Keep its other periods fixed at each cutoff, all between $s_0$ and bounded multiples of $m$. Two insertions $K,L$ have uniformly bounded norms by unmarked domination. Let $U$ be a tangent unitary translation by one time step. Suppose
$$
 [K,L]_{u,v,h}:=\operatorname{Tr}(K D^{u} U^h L U^{-h}D^{v})=o(1)       \tag{2}
$$
for every pair of even gaps $u,v$ tending in physical units to arbitrary fixed values larger than $2\limsup(s_0/m)$ and every integer $h$ with $h/m$ in one fixed closed interval of positive length inside $(0,\infty)$. The period along $y$ varies with the gaps. The operators other than the powers and shifts do **not** change. Then (2) holds also at $h=0$ for the same gap range.

Indeed use a joint basis with $D$ eigenvalues $e^{-E_i/m}>0$ in decreasing order, discarding zero, and $U$ phases. Since $\sum e^{-s_0 E_i/m}\le1$, bounded energies have uniformly finite counts. Pass to a subsequence along which the energies converge in $[0,\infty]$. The trace is a sum of
$$
            c_{ik} z_{ik}^{h} e^{-(u E_i+v E_k)/m},
              \qquad |c_{ik}|\le C,\quad |z_{ik}|=1 .
$$
The tails with either energy above $A'$ cost $O(e^{-c A'})$ by the same trace bound. For **any** sequence of allowed $h$, extract limits of the bounded coefficients including their phases. The double Laplace series vanishes for all the stated limiting gaps. Each coefficient grouped by an ordered pair of finite limiting energies vanishes. Isolate first one energy and then the other by multiplying by the exponential of the smallest remaining energy times the corresponding gap, sending the corresponding gap to infinity and repeating after subtraction. Absolute tail bounds justify each step. Consequently the unweighted sum $\sum c_{ik} z_{ik}^h$ in each such fixed finite group is $o(1)$ uniformly on the allowed interval along the chosen energy subsequence, by contradiction and extraction.

For a group with $d$ terms choose fixed $J$ large and positive integers $l_m$ such that $J l_m,\ldots,(J+d-1)l_m$ lie in the allowed mesh interval. The sums at $h=r l_m$ obey the recurrence with polynomial $\prod(z-z_{ik}^{l_m})$. Its constant coefficient has modulus one, all coefficients are bounded by $2^d$. Propagating backwards the fixed $J$ steps proves the claim at zero, including colliding phases. Restore the tails. This argument requires neither bounded tangential momentum nor absence of degeneracies.

## 3. Spatial continuity without a large-box trace bound

Take the tested axis $x$, the other two $y,z$. For any real unit mark $F$ in PC46 (1) and $0\le k=o(m)$, put
$$
       B=(1-U_{e_0+e_x}^{k})F
$$
and displace it to start at time $s/16$, centered spatially at $(s/8,s/4,s/4)$. In the bracket of (1) group the sixteen copies according to which $y$ and $z$ halves they occupy. Translate the second $y$ half's marks by $h$ in time and the second $z$ half's by $l$ in time, adding the shifts at their intersection. In each transverse axis allow **both** intervening gaps to vary independently as in (2), keeping identical even slab widths $2\lceil (A+1)m\rceil$ about the centers. The original gaps are in range.

First take $h/s\in[1/32,1/28]$ and $l/s\in[1/128,1/112]$ (one can use slightly smaller fixed physical intervals). In the projection $t+x$ modulo $s$ the centers are
$$
          \pm s/16\pm s/8+\{0,h\}+\{0,l\}.
$$
All sixteen are separated by at least $s/128$. The original copy therefore moves by $k$ two-level diagonal steps with all other copies fixed. Its resulting difference gives $O(k/s)$ for the entire bracket.

For clarity, use the positive two-level diagonal transfer of [RR46 §2](rows46.md) with the fixed tangent closure and normalize per two levels by the same volume rule. With $r=s/2^{12}$,
$\operatorname{Tr}D_{+}^r\le1$.
Indeed the untwisted periods in this plane are $r(e_0+e_x),s(e_0-e_x)$. Reading in ordinary time gives length $r$, spatial $x$ period $2s$ since $r$ divides $s$, with a tangential closing shift. Drop that unitary by positivity of the ordinary transfer and use the rectangular pressure bound. The volume is unchanged. In both adjacent gaps there are at least $3r$ free steps after padding insertions to even levels. The tangent closure can be put in another gap. Move the original insertion by $k$ by adding and subtracting $k$ in its adjacent gaps. Telescope the two powers. Preserve $r$ steps for trace norm, and use $\sup_{0\le d\le1} d^r(1-d^k)\le k/r$ on the changed power. All insertions are bounded by the unmarked powers times their supremum bounds. This proves the estimate even with the two varied transverse periods.

Apply §2 first in $z$ to remove $l$, for every allowed sequence of $h$ and of the two $y$ gaps. Next apply it in $y$ to remove $h$, with the original $z$ period and gaps. This ordering preserves the other insertions in each use of (2). Thus the original bracket is $o(1)$. Omitting this step would put four copies at each projected center.

By (1), for $g=V_n(F)$,
$$
     \| R_n^{s/16}(1-R_n^k U_x^k)g\|=o(1).
$$
The term with $1-R_n^k$ alone costs $O(k/s)$ there by the same scalar power bound. At shorter positive delays use spectral Hölder between delay zero and $s/16$ as in PC46 §1, and at longer delays use contraction. Negative $k$ follow by unitarity. This proves PC46 (7) by the sequence criterion. It covers odd displacements and cutoff-dependent marks.

## 4. A product majorant and a Schatten bound

At delay $d=s/8$ take the pair of full local records with time intervals $[d,d+w]$ and its reflection, $w=\lceil Am\rceil$. Take coordinates on each up to gauge on that record and use time reversal to identify the two spaces. Let $\gamma$ be their stationary joint law. Translate the pair by $s/4$ in time and center spatially within the cell. For any bounded nonnegative function $f$ of the pair take $B=f$ in the last version of (1). The right side on the small torus has four time layers, with eight spatial copies in each. Every gap is at least $s_0$.

For the ordinary time transfer $D$ normalized by $p_*$ and $a'=s_0$, write $d_0(x)=\sqrt{D^{a'}(x,x)}$ in the ordinary slice measure. Then $\|d_0\|_2^2\le1$ and $D^v(x,y)\le d_0(x)d_0(y)$ for $v\ge a'$ by splitting off $a'/2$ steps at both ends and using contraction. Each layer with record insertion kernel $K(du)$ therefore contributes a positive measure $\langle d_0,K(du)d_0\rangle$ of mass at most one. The whole four-layer measure is dominated by their product, first on rectangles, then on the product sigma field. This is the two-sided version of the MX46 gap bound. Normalize these measures to probabilities. The sixteen copies of $f$ split into two products of eight on disjoint pairs of layers. Within each pair use Hölder with exponent eight, keeping the **joint** layer until this step. Each resulting eighth moment uses a product of two individual record marginals, pulled back under the required reflections. Taking $\mu$ the uniform mixture of the finitely many individual marginals gives
$$
       \gamma f\le C_S \big((\mu\otimes\mu) f^8\big)^{1/8},
       \qquad k=\frac{d\gamma}{d(\mu\otimes\mu)},\qquad
       \|k\|_{8/7}\le C_S .                                         \tag{3}
$$
This uses the actual Perron expectation on the left. The auxiliary product is a dominating reference and is independent of $f$.

Set $p=8/7$, let $\rho$ be the true single-record law, and take probability $\sigma$ proportional to
$$
    \rho(dx)+\mu(dx)\left(1+\int k(x,y)^p\,d\mu(y)\right).
$$
The normalizer is bounded by (3). On $L^2(\sigma)$ consider the forms integrating the two inputs against $k^{p(1-z/2)}\,d\mu\,d\mu$, zero on $k=0$. At $\Re z=0$ the operator norm is bounded by weighted Cauchy using symmetry and the two marginals of $k^p$. At $\Re z=1$ the Hilbert–Schmidt norm is bounded by (3) and $d\mu/d\sigma=O(1)$. Thus at $z=1/4$ the kernel $k$ in this pairing gives bounded Schatten 8 norm. Explicitly compress to arbitrary finite orthonormal lists on the two sides. Test diagonal matrix entries with weights $a_i^{(8/7)(1-z/2)}$, $a_i\ge0$, $\sum a_i^{8/7}=1$, omitting zeros. Apply three lines using the $\ell^1$ and $\ell^2$ boundary norms of the weights. The forms are analytic in the interior by domination by $1+k^p$ for bounded test vectors, then by density and the uniform form bound. Choose singular bases and use duality on each compression.

By the stationary Markov identity this operator is $T_d^*T_d$, where $T_b=R_n^b V_n$ on record functions. Thus $\sum_i s_i(T_d)^{16}\le C_S$, with $s_i$ singular values. Also $\|V_n\|_{L^2(\sigma)\to L^2(P_n)}\le C_S$ by $\rho\le C_S\sigma$. At $b=\lfloor mt\rfloor$ use spectral Hölder on the orthogonal complement of the first $i-1$ right singular vectors at $d$ to get
$$
    s_i(T_b)\le C_S s_i(T_d)^{\min(1,b/d)} .
$$
This also proves compactness by the same finite-codimension estimates. Since the unit mark ball lies in the unit ball of $L^2(\sigma)$, the leading output singular subspaces yield the claimed approximation with any fixed $p_{A,t}>16\max(1,S/(8t))$ eventually. These weights depend on cutoff, size and support. The argument does not bound the number of eigenstates in the large box, nor give trace-class nuclearity.

## 5. Tests and proof readings

* The bounded fixed-size test does not distinguish the following spectral controls. For example $O(L^3)$ independent signs of energy one have bounded heat on any fixed physical box and vanishing nonvacuum heat on the large box at half its side. A massless free gas with its zero oscillator removed also has bounded fixed-size heat at positive fixed temperature by convergence of $\sum_{k\ne0} -\log(1-e^{-c|k|})$, yet order $(L/\log L)^3$ modes cost order one each in log heat at $C\log L$. Adding a hidden sign with one-step ratio $\exp(-1/(mL^2))$ costs at most $\log 2$ and can supply another invariant if admitted to the local algebra. These are spectral controls. A signed transfer inequality for Wilson cannot be assumed on them.
* Keeping only the sum of the two gaps in (2) would confound pairs with equal differences of energies. At growing rank the recurrence is not uniform. For example the average of the first $N$ characters at angle $h/m$ goes to zero away from $2\pi\mathbb Z$ as $N\to\infty$ but is one at the origin. A bound weaker than fixed-size heat needs a replacement for that step. Shared labels also defeat replacing (3) with a uniform squared density. Assign mass $1/N^8$ to each of $N$ rare diagonal pairs and the remaining mass to a single common pair. Relative to the product of the true marginals the $8/7$ moment is bounded, while the squared density integral is $N+1$.
* I first tried packing separated sites and pricing information per physical volume. Conditioning one site on its lexicographic predecessors leaves prefixes spanning several half-spaces. A single reflection controls one half-space and does not by itself control this union. The proof here retains the fixed-size upper test throughout.

I searched main code and open PRs for “Wilson compact predictions” and “Reeh Schlieder”, finding the existing [#10172](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10172) in the search and no additional matching argument. Reviewed the local references above and [MW47](matching47.md), [MC47](mwcritic47.md). The latter comparisons concern shrinking physical lengths at the positive crossing. In the external search [arXiv:2612.00849](https://arxiv.org/abs/2612.00849) has two fixed compact lattice lengths and magnetic flux in the abstract, so its setup does not supply (2) of PC46.

Two primary proof steps informed the alternative to local perturbation theory.

* Marek Biskup, [Reflection Positivity and Phase Transitions, proof of Theorem 4.8, (4.33)–(4.36)](https://www.math.ucla.edu/~biskup/PDFs/papers/Prague-School.pdf#page=43), reflects half of a normalized multilinear functional and maximizes over disseminated block functions. The equal-period tiling does not change to a different physical volume. Here doubling gives a lower bound on a partial tiling, while the unmatched periods are charged separately in (1).
* Detlev Buchholz, [Phase Space Properties of Local Observables and Structure of Scaling Limits, Lemma 4.2, (4.5) and proof](https://arxiv.org/pdf/hep-th/9505130#page=15), smears a separated family of local bounded operators with a compactly supported test whose Fourier modulus dominates a heat loss on the forward cone. Neither a relativistic net nor that cone is given. The two-gap calculation instead obtains uniform continuity on the buffered lattice image. PC46 §3 then uses box averages, finite nets and diagonal extraction. In the last step each additional bounded prediction can have different cluster points but cannot add an orthogonal direction of positive norm along a joint Gram extension.

The [finite controls](match48.py) with [output](MATCH48.txt) concern the geometry, normalization exponents, grouped phases and adverse examples. They establish no Wilson heat upper. The main unproved input is PC46 (2) at the specified coupling, separately from the growing-box test.

# PP285. Reading a Wilson closure from binary plaquette data

30 December 2026 UTC. Working proof with [checks](patch285.py) and [source transfers](sources285.md). No empirical input or external verification. Use the two exact normalized Wilson laws $P_i$ of [LE285 §1](erasure285.md), with its isotropic SU(2) normalization and either geometry. Thus $s,M$ are even, $V=s^3$, $N=VM$, $\log M=o(s)$ and all sides dominate the small boxes below. Type $i=1$ joins the two sheets at the last time seam. The probability of the type is a separate issue.

## 1. Observation and result

Use coordinates $x,y,z,t$. Retain just one bit per sheet on each $yz$ plaquette,
$$
                        f_p=1_{\{H_p\le1\}}.
$$
Tile the $y,z$ anchor plane by $K=\lfloor s/h\rfloor^2$ disjoint squares of side $h$, dropping the remainder. At every $x,t$ and every square retain the **unordered pair of binary arrays** on the square. The ordering may be changed independently at every such site. It is shared within a square. No color frame, link, temporal plaquette or continuous value is needed.

For all sufficiently large **fixed** integers $h$ there are $\epsilon,c,C>0$ such that for all sufficiently large cutoffs the following hold.

* A single deterministic decoder has error at most $e^{-cV}$ under either law, even allowing up to $\epsilon V$ individual bit flips anywhere after inspection and arbitrary reordering of the pairs.
* For the observation laws $D_i$,
$$
                e^{-CV}\le \int\min(dD_0,dD_1)\le e^{-cV}.                \tag{1}
$$
In any coupling the chance of agreement after at most $\epsilon V$ bit edits, with free pair swaps, is at most $2e^{-cV}$.
* Both statements hold also on the **median** stopped graph, conditional on retention and the given type, with bridges restored.

Indeed, the lower on exact overlap follows from [LE285 (11)](erasure285.md) by projection to gauge-invariant spatial data. The same lower on the graph is from LE285 §6. Its §5 upper domination transfers the error probability including adversarial edits. For the coupling bound a common corrupted display cannot decode both ways. In particular discarding the relative gauge saves the leading raw $\log\beta$ cost but a volume cost remains. No assertion is made for independent erasure at each single plaquette.

## 2. A uniform estimate for prescribed defects

On each square take the strip with $x=0,\ldots,s-1$ open, $t$ periodic. For an $x$ or $t$ edge $e=vv'$ between neighboring arrays, let
$$
 S_e=(-1)^{i\tau_e}\sum_{p\ {\rm in\ square}}
              (f^0_{v,p}-f^1_{v,p})(f^0_{v',p}-f^1_{v',p}) ,
$$
where the superscripts here denote the original sheets and $\tau_e$ indicates the time seam. Thus an individual summand $w$ uses the actual neighboring sheets even at the seam. There are fixed $\kappa,\delta>0$, independent of $h$, such that for **any** prescribed set $E$ of distinct edges, across any strips,
$$
              P_i(S_e\le\delta h^2\ \forall e\in E)
                          \le e^{-\kappa h^2 |E|}.                       \tag{2}
$$

Here are the reflection and normalization details. Retain just one direction of edges with at least half the count. Mark each of its $h^2$ summands by the factor $e^{-\eta w}$ with $\eta>0$ small and fixed. Distinct marked anchors determine distinct unit four-cubes, including the neighboring face along that direction. Use the lower face in the unused $x$ or $t$ direction. Reversing either $y$ or $z$ leaves the real trace unchanged.

First apply trace Hölder successively in the **three spatial axes**, treating all times together. In an axis of even extent $l$, each slab operator $A_j$ integrates the intervening links with the transverse actions split in halves and all its assigned marks. For marks on a shared face assign the whole mark to the designated slab. The product trace is the integral and
$$
             |\operatorname{Tr}\prod_j A_j|
             \le \prod_j\operatorname{Tr}[(A_j^*A_j)^{l/2}]^{1/l}.
$$
These are bounded kernels on compact row spaces, hence Hilbert-Schmidt. The adjoint reverses a slab by Haar inversion of connecting links. The unmarked reflected trace is exactly the original partition function, including the same temporal identification. Thus each step replaces a pattern by the geometric mean bound from alternately reflecting each slab to fill the lattice. This works also for the joined sheet since spatial reversal preserves its seam. After three steps there is one factor of exponent $1/V$ per spatial cube, with its particular subset $J$ of marked times repeated across space. For time edges the lower $x$ face repeats twice on one parity of $x$. For spatial edges all $x$ bonds appear. Each time in $J$ carries $V$ summands counting multiplicities.

An empty factor is exactly one. For a nonempty factor use time Hölder with the terminal sheet permutation $U^i$, a unitary. Now the unmarked operator is $R\otimes R$ with $R$ divided by its actual Wilson Perron root. For a seam mark the swapped terminal argument already gives the sign in $S_e$, so no second sign is inserted. The reflected traces are on **two ordinary circles**. The normalization price for type one is
$$
            (\operatorname{Tr} R^M)^2/\operatorname{Tr}R^{2M}
                   \le e^{o(V)}
$$
by the pressure bound of [PA283](pair283.md) as used in [FW284](winding284.md), and for type zero it is one. On the ordinary circles the fully reflected sum $F$ has $N$ terms. Either all time bonds occur twice on one $x$ parity or all $x$ bonds twice on one time parity. By §§3–4 below,
$$
                        E_0 e^{-\eta F}\le e^{-aN}                       \tag{3}
$$
with fixed $a>0$. Thus the nonempty factor before the spatial exponent costs at most $\exp(o(V)-aV|J|)\le\exp(-aV|J|/2)$. The order of the steps matters for small $E$. Averaging over the $V$ factors gives an exponent at most $-a/2$ per retained summand. Exponential Markov with $\eta\delta<a/4$ proves (2).

## 3. Comparison for a bounded extensive perturbation

Here we prove (3) at volume precision. Partition each direction into intervals of lengths between $B=\lfloor\beta^{1/100}\rfloor$ and $2B$. On both ordinary circles use the same boxes. Omitting crossing plaquette actions increases the numerator. Omitting terms of $F$ touching box cuts changes its logarithm by $O(\eta N/B)$. Gauge fix a coordinate tree in each free box separately, using paths from one corner in fixed coordinate order. Tree gauges leave all other links with product Haar reference measure by successive changes of variables. Use imaginary quaternion coordinates $U_e=\exp A_e$ near the identity and zero tree coordinates. Let $G$ be the free linear integral on the remaining real coordinates with constant Haar density at zero and action $\beta\|dA\|_2^2/2$, $d$ the plaquette curl. Constants below are uniform in box sizes.

For a good box require $\sum H_p\le B^4\log^2\beta$ internally. Each nontree loop from a link and its endpoint paths fills with at most $CB^2$ elementary squares by commuting coordinate steps. The product of conjugated face holonomies and the chord triangle inequality give
$$
             \max|A_e|\le CB^4\log\beta/\sqrt\beta.
$$
The additive version gives the same control on $\beta\|dA\|^2\le B^4\log^2\beta$ and the crude inverse estimate $\|A\|_2\le CB^4\|dA\|_2$. In either region the difference between $\sqrt\beta(U_p-1)$ and $X_p=\sqrt\beta(dA)_p$ is $O(B^8\log^2\beta/\sqrt\beta)$. The action error per face is $O(B^{12}\log^3\beta/\sqrt\beta)=o(1)$ and the log Haar correction per link is $O(|A_e|^2)$. A bad box has total unnormalized weight at most $e^{-B^4\log^2\beta}$, while $G\ge e^{-CB^4\log\beta}$ by a cube of radius $c/\sqrt\beta$ per coordinate.

For the original denominator restrict crossing links in the fixed gauges to chord at most $\beta^{-1/2}$, at price $O(B^3\log\beta)$ in the log per box. Their plaquettes add at most $CB^3+C\beta\sum_{\partial}|A_e|^2$ per box, the sum over internal links within one layer of the boundary. This Gaussian penalty has rank $O(B^3)$ and relative operator norm $O(B^8)$ by the inverse estimate. The log determinant cost is $O(B^3\log B)$. The increased precision gives $E\beta\|dA\|^2=O(B^4)$, so restricting to the good linear region loses at most a factor two per box by Markov. This bounds the full denominator below by the product of the $G$'s times $e^{-o(N)}$. In particular the seam price in this comparison is not multiplied by $\beta$ per cut face.

## 4. The sign of the fully repeated score

For a single color the covariance of $X$ in the normalized Gaussian is the orthogonal projection $Q$ onto the curl space, since tree fixing preserves its range by subtracting a gradient. The three colors and two sheets are independent. Compare $Q$ extended by zeros with the periodic curl projection on the same box. Restricting the periodic range to internal faces gives the free range exactly, by extending arbitrary internal links. The discarded coordinates have dimension $O(B^3)$. The two projections therefore differ by rank $O(B^3)$, since the periodic range intersected with the internal coordinate space lies in both ranges and has that codimension or less in each. Their squared Hilbert-Schmidt difference is $O(B^3)$. Apart from $o(B^4)$ terms per box the variances and the chosen adjacent covariances consequently converge to the periodic limits, for example by using tolerance $B^{-1/4}$.

The periodic $yz,yz$ symbol at nonzero momentum is
$$
       \frac{a_y+a_z}{a_x+a_y+a_z+a_t},\qquad a_j=4\sin^2(k_j/2).
$$
Indeed curl is exterior multiplication by $(e^{ik_j}-1)_j$, so the projection is exterior multiplication times its adjoint divided by the squared length. Take zero at zero. Riemann sums give variance $1/2$. For the neighbor in $u=x$ or $t$ integrate the symbol times $\cos k_u$ against uniform momentum. The result is strictly between zero and $1/2$. Conditional on almost every other momentum the symbol is strictly increasing in that cosine, which has mean zero. Strictness on the upper side follows from $\cos k_u<1$ almost everywhere.

Hence the limiting expectation of the linearized $w$ is positive. It is twice the covariance of the two indicators of radius at most $\sqrt2$ in dimension three. After dividing out the standard deviation, write the two vectors as $\sqrt\rho\,G+\sqrt{1-\rho}\,G_j$ with $0<\rho<1$ the limiting correlation and $G,G_1,G_2$ independent standard normals. Conditional ball probability is a nonconstant function of $G$, positive near zero and tending to zero at infinity. Its variance gives the covariance.

For small fixed $\xi>0$ take a ramp $r$ decreasing linearly from one at $\sqrt2-\xi$ to zero at $\sqrt2+\xi$, constant outside. Take $d_\xi$ equal to one within $2\xi$ of $\sqrt2$, zero beyond $3\xi$, linear between. On good boxes the error in replacing a bit by $r(|X_p|)$ is at most $d_\xi(|X_p|)$ by §3. A lower bound $w_*$ for $w$ is the product of the two ramp differences minus all four error envelopes, by telescoping. The limiting Gaussian mean is strictly positive for small fixed $\xi$ by dominated convergence. The functions are uniformly bounded and Lipschitz for this choice. By the covariance comparison and bounded multiplicities the sum $F_*$ over internal terms has mean at least $a_0N$ for fixed $a_0>0$.

In each pair of good boxes the numerator is bounded by $e^{o(B^4)}$ times the two free Gaussian normalizers times the expectation of the corresponding $e^{-\eta F_*}$ on the whole Gaussian space of that pair. If either box is bad, use the bad mass bound of §3, the trivial bound one on the other unmarked integral and $e^{C\eta B^4}$ for marks. The good-box upper just used is at least $e^{-CB^4\log\beta-C\eta B^4}$, so summing over both possibilities keeps the $e^{o(B^4)}$ relative cost. The pairs factorize after the cuts. Overall
$$
 E_0 e^{-\eta F}\le e^{o(N)} E_{\rm G} e^{-\eta F_*}.
$$
As a function of independent standard normals the latter score has Lipschitz constant at most $C_\xi\sqrt N$, by bounded incidence of each face, Cauchy-Schwarz and the projection norm one. For any such Gaussian function $g$ with Lipschitz constant $D$ the centered log moment at parameter $u$ is at most $\pi^2u^2D^2/8$. To see this subtract an independent copy by Jensen and integrate the derivative along $G\cos v+G'\sin v$ from $0$ to $\pi/2$. Apply Jensen again to the uniform angle. At each angle the velocity is an independent standard normal relative to the position, giving the claimed bound, first for smooth functions and then by smoothing. Thus $-\eta a_0+C_\xi^2\pi^2\eta^2/8<0$ for small fixed positive $\eta$, proving (3).

## 5. Decoding a shared twist

Choose any ordering at each displayed vertex. Set $y_e$ to one for a negative observed score computed without the seam sign, zero otherwise. In each strip find a nearest word in Hamming distance of the form
$$
               c_e=g_v+g_{v'}+b\tau_e\quad\text{over }\mathbb F_2,
$$
with $g$ arbitrary and $b=0,1$. Take the majority of the chosen $b$'s, breaking all ties deterministically. In the true word $b=i$, $g$ accounts for the chosen ordering relative to the original sheets, including any swaps after bit edits. Then $y$ differs from this word only on defects from (2) and at most four further edges per edited bit. This inclusion holds simultaneously over all edits and choices of labels.

On a wrongly decoded strip the difference between a minimizing word and the truth has zero parity on squares and odd time period. Draw it on the dual cylinder with separate degree-one leaves on the two open boundaries. Interior degrees are even and each side has an odd number of selected leaves. Some component must connect the two sides. Choose a simple crossing path within it, of length at least $s$. Its indicator is itself in the allowed word space. It has even square parity and odd period, and after subtracting $\tau$ one obtains a gradient by integrating along paths since squares and one time loop generate the cycles. Toggling the path in the minimizing word cannot improve the fit, so on at least half its edges the observation differs from truth.

For $m_0=\lceil K/2\rceil$ wrongly decoded strips choose one such path in each. Their total length $l$ is at least $m_0s\ge V/(8h^2)$ for $s\ge h$. Taking $\epsilon=1/(128h^2)$, at least $l/4$ of those edges are actual defects, even under adaptive changes. By (2) this costs at most $2^l e^{-\kappa h^2 l/4}$ for fixed paths. Each strip has at most $M3^{j-1}$ such paths of length $j$. Consequently with $r_0=6e^{-\kappa h^2/4}<1$ for fixed sufficiently large $h$, failure has probability at most
$$
               2^K \left(\frac{M r_0^s}{1-r_0}\right)^{m_0}
                        \le e^{-c V}.
$$
Here $\log M=o(s)$ is essential to the displayed estimate. There is no independence premise on the strips.

## 6. A positive tensor contraction with a common index

There is a second decoder which sums rather than optimizes. Use the same observed $y$ on all strips and one **common** $b$. Form
$
        A_b(y)=\sum_g\prod_e
           \exp[-\lambda 1_{\{y_e\ne g_v+g_{v'}+b\tau_e\}}],\qquad
        D(y)=A_1/(A_0+A_1).
$
The $2^K$ constant-shift multiplicity is identical in both sums. For fixed sufficiently large $\lambda,h$, outside a set of probability $e^{-cV}$, **simultaneously after all allowed edits**, $|D-i|\le e^{-cV}$. Thus even the input to a smooth extraction can be a positive finite tensor network with binary indices. These weights define a decoder. They need not be the likelihoods of the Wilson observations.

Indeed take one crossing path per strip, now on **all** $K$ strips, of total length $l\ge sK\ge V/(4h^2)$. The chance any such list contains at least $l/8$ defects is bounded by
$
 \left(\frac{M r_1^s}{1-r_1}\right)^K,\qquad r_1=6e^{-\kappa h^2/8}<1.
$
On the complement, counting the extra $4\epsilon V\le l/8$ affected edges leaves at most $l/4$ errors relative to the true word on every list. For each wrong-class word choose a crossing list in its difference from the true word. Toggling that list maps it into the true class, since each strip changes period. For **fixed** list this is an injection and decreases Hamming distance by at least $l/2$. Summing over lists after this injection bounds $A_{1-i}/A_i$ by the same display with $r_1$ replaced by $3e^{-\lambda/2}<1$. This prices the replica sum without paying once for every possible ordering of the arrays.

## 7. What this leaves open

In a stationary mixture with these conditional laws, any sequence changing at most $\epsilon V$ bits per step up to free reordering has chance at most $2J e^{-cV}$ of a type change over $J$ steps. For each step both clean endpoints would have to allow the same decoded type if neither endpoint is exceptional. This concerns sampling that mixture, not the physical transfer dynamics.

Under **independent** median graph experiments, one can use the binary decoder as a statistic after retention. Its expectation differs from $P/(1+P)$ by $O(e^{-cW})$ by LE285 (1). For $D$ independent retained draws of a bit with mean $q'$ the relative variance of its average is $(1-q')/(Dq')$. Each fresh trial still uses the short rows, common comparison clock, independent graph samples and conditional bridges in LE285. Repeating the code within the same trial only reduces decoding errors. It does not multiply the number of sampled types.

In particular a product with an unseen collapsing mode preserves (2) and every conditional binary law exactly but multiplies purity by a factor tending to $1/2$. The massless shell of LE285 §7 can instead make this factor exponentially small. These are controls on the inference, not additional Wilson fields. Thus accurate decoding after extensive erasure gives neither the required lower frequency nor a bound on the slowest signal. Testing a spectral lower edge still requires [LE285 §7](erasure285.md) or another estimate that discriminates these cases, and the interacting match, totality and vacuum limit. Retire proposals based solely on small local changes preserving almost all these bits. An effective comparison would have to **resample a macroscopic set** while controlling the ratio of the two normalized total weights.

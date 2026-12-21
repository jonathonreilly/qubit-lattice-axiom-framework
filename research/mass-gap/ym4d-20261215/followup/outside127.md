# OP127. Switching the assignment at every bit

21 December 2026 UTC. Same-family working argument, without independent or formal verification. No empirical or framework premise.

Use [WT126 §3](cycle126.md)'s four-dimensional isotropic pure Wilson SU(2) circle. This includes probability Haar, face cost $\beta(1-\operatorname{ReTr}U_p/2)$, spatial half-weights on both sides, all time transports, the actual Perron divisor and an averaged flat-center seam in **each** gap. Write $P$ for its adjoint wall pair law on [ET126 §1](tensor126.md)'s inputs, $s=m^{12}$, $S=s/m$, $p\sim C m\log S$ even at fixed $C>0$. Integrate the hidden links and both seams separately under every proposed assignment. Use identical local channels across replicas.

## 1. A test with a new assignment at every observation

For any fixed $A>0$ one can encode each recorded link in $O_A(\log m)$ bits and flip them independently with probability $1/16$ so the following holds. Write $F$ for the resulting pair law of $(X,Y)$. Draw $X_1,X_2$ independently from its first marginal. Generate $Y_1$ and $Y_2$ in order, using a fresh fair coin at **each bit** to choose which of $X_1,X_2$ to condition on. Always condition on the actual prefix of that $Y$ string too. For the current bit $b$, write $p_i(b)$ and $q_i(b)$ for the direct and crossed predictions at this same history. Thus when generating $Y_2$ the direct source uses $X_2$. With $b_i$ the bit drawn put
$$
 r_i=\frac{p_i(b_i)}{p_i(b_i)+q_i(b_i)},\qquad
 w_i=2\sqrt{r_i(1-r_i)},\qquad
 H=\sum_i (p_i(1)-q_i(1))^2 .
$$
All these predictions are ordinary posterior probabilities with single-link pin weights in $[1/16,15/16]$. In particular $1/16\le r_i\le15/16$. Let $E_R$ denote the switching experiment and $n$ the total number of bits drawn in the two $Y$ strings. For the overlap $M_2$ and affinity $Q_2$ of the **original** exchange,
$$
 \begin{aligned}
 M_2(P)&=e^{-\theta}\, E_R\left[\prod_i w_i
     \exp\left(-\tfrac12\left|\sum_i\log \frac{r_i}{1-r_i}\right|\right)\right],\\
 Q_2(P)&=e^{-\theta'}\, E_R\prod_i w_i,\qquad
                    0\le\theta,\theta'\le m^{-A}.                   \tag{1}
 \end{aligned}
$$
In particular with $N$ the total recorded links in a pair, for absolute $c_1,c_2,c_3>0$,
$$
 \boxed{\quad
   \frac{c_1}{1+\beta N} E_R e^{-c_2 H}
       \le M_2(P)\le E_R e^{-c_3 H}.\quad}                         \tag{2}
$$
Thus $-\log M_2(P)=o(s)$ **if and only if** for some $u=o(s)$ one has $R(H\le u)\ge e^{-u}$. No earlier period, extra wall width, or additive probability floor occurs in this statement.

Indeed the direct and crossed laws relative to the switching law have densities $\prod_i2r_i$ and $\prod_i2(1-r_i)$. Their geometric mean and minimum give the expectations in (1). For $z=2r_i-1$,
$$
 z^2/2\le-\log w_i=-\tfrac12\log(1-z^2)\le (32/15)z^2 .
$$
Since $|z|=|p_i(1)-q_i(1)|/(p_i(b_i)+q_i(b_i))$, the exponent is comparable to the squared prediction difference. To pass from $Q_2$ to $M_2$ fix the two first records $x,x'$ and put $a(y)=\sqrt{P(y\mid x)P(y\mid x')}$, $l(y)=\log(P(y\mid x)/P(y\mid x'))$ using densities. The conditional integrand for $M_2$ is $a(y)a(y') e^{-|l(y)-l(y')|/2}$. The oscillation of $l$ is at most $C_0\beta N$ by counting incident faces and integrating all other links. The same holds on cells by averaging. Retain pairs in the same unit interval of $l$ and apply Cauchy to the bin masses to get $M_2\ge c Q_2/(1+\beta N)$. This also proves (2) given the coding estimate below. If $M_2\ge e^{-v}$ take $u\ge(v+\log2)\max(1,1/c_3)$ and split the last expectation in (2) at $H=u$. The converse follows from its lower bound since $\beta,N$ are polynomial.

In general the switching law differs both from the original two-copy law and from a permanent random assignment. For any changed path law $T\ll R$, Jensen gives
$$
 -\log M_2(P)\le D(T\Vert R)+c_2 E_T H+O(\log m).
$$
The divergence includes both initial draws. The predictions in $H$ stay fixed under this change. In fact $-\log E_R\prod_i w_i$ is the minimum of $D(T\Vert R)+E_T\sum_i(-\log w_i)$ by comparison with the normalized weighted path law. A single rare path without its probability cannot certify the estimate.

### 1a. Only one true pair and an independent decoy

The rare event can instead use **ordinary** sampling. Draw $(X,Y)$ from $F$ and $X'$ independently from the first marginal. Use the true prefix of $Y$ throughout and let $H_1$ be the sum of squared differences of its two predictions using $X$ and $X'$ respectively. Put $L=F(Y\mid X')/F(Y\mid X)$ and $K_0=256/15$. Then
$$
 \boxed{\quad
 (E e^{-K_0 H_1/3})^3\le Q_2(F)\le(E e^{-H_1/2})^{1/3}.\quad}    \tag{2a}
$$
Hence $-\log M_2(P)=o(s)$ is also equivalent to $\Pr(H_1\le u)\ge e^{-u}$ for some $u=o(s)$. Here the probability uses one true pair and a decoy. Posterior predictions are still needed to evaluate the event.

Indeed $a=E\sqrt L$ averages the conditional affinity given $X,X'$ and $Q_2(F)$ averages its square, so $a^2\le Q_2(F)\le a$. For a single bit with true and decoy probabilities $p_b,q_b$ and difference $\delta=p_1-q_1$, the conditional expectation of the inverse likelihood factor is $1+\delta^2/(q_0 q_1)\le e^{K_0\delta^2}$. The conditional expectation of its forward three-quarter power is $\sum_b p_b^{1/4}q_b^{3/4}\le(\sum_b\sqrt{p_b q_b})^{1/2}\le e^{-\delta^2/4}$ by Cauchy and $\delta^2\le1-(\sum_b\sqrt{p_b q_b})^2$. Iteration gives $E L^{-1}e^{-K_0 H_1}\le1$ and $E L^{3/4}e^{H_1/4}\le1$. Hölder with exponents $3/2,3$ gives $E e^{-K_0 H_1/3}\le a^{2/3}$ from the first inequality and $a\le(E e^{-H_1/2})^{1/3}$ from the second. Use (1) and the bin bound as before.

## 2. Why even an extremely small error survives the coding

Use [OP126 §1](outside126.md)'s positive-volume cells of quotient chord diameter $m^{-J}$ and codewords of length $\lceil K\log m\rceil$ per link, pairwise Hamming distance at least a quarter of the length. Such a list exists by a union bound for independent fair words since the number of cells per link is polynomial for fixed $J$. The pair density varies by a factor at most $\exp(C_0\beta N m^{-J})$ within a product cell by telescoping the incident plaquettes and matching signs on lifts. Thus replacing $P$ by its cell table $P_c$ costs $O(\beta N m^{-J})$ in either log integral. Both integrals increase by projection.

For a single link let $C(a,x)$ be the square root of the channel probability of noisy word $a$ from cell $x$. The Gram $C^*C$ has diagonal one and off-diagonals at most $(\sqrt{15}/8)^{\lceil K\log m\rceil/4}$. For each whole record the corresponding Gram is the tensor product and has the form $G=I+E$ with $E$ entrywise nonnegative and $\|E\|_{\rm op}\le m^{-D}$ by the maximum row sum, for any fixed $D$ by increasing $K$. No bound on the prior cell probabilities enters.

Write $a_u,b_u$ for the two assignment masses at a quadruple of cell records and $W(v\mid u)$ for the product channel to the four noisy strings. At each output $v$ subtract the common terms $\min(a_u,b_u)W(v\mid u)$. The remaining direct and swapped sums have disjoint input supports. Their minimum is at most the geometric mean, bounded by the sum of the pairwise square roots. Hence
$$
 0\le M_2(F)-M_2(P_c)
 \le \sum_{u\ne u'}\sqrt{a_u b_{u'}}\,\prod_{j=1}^4 G_j(u_j,u'_j).
$$
The same upper holds for $Q_2(F)-Q_2(P_c)$ by subadditivity of the square root before subtracting diagonal terms. Expand the four Grams as $I+E_j$. Only terms with at least one $E_j$ survive. Each is a four-edge trace with four factors $D_c=\sqrt{P_c}$ or its transpose and the selected $E_j$ inserted at their common vertices. Indeed direct pairs occupy opposite edges of the square, crossed pairs the other two. Schatten Hölder bounds a term by $\|D_c\|_4^4\prod_{j\ {\rm selected}}\|E_j\|_{\rm op}$, with $\|D_c\|_4^4=Q_2(P_c)$. Thus both increases are at most $((1+m^{-D})^4-1)Q_2(P_c)$. Use the bin bound in §1, first choosing $J$, then $D,K$ sufficiently large. This proves (1) multiplicatively. An ordinary decoding error estimate alone would be additive.

## 3. Dense observed cycles on the actual Wilson law

Here is a class of late observations which can be removed together. In either band choose a deterministic family of axis-parallel four-cubes in the thickening, with disjoint closures and embedded in seam-free coordinate charts. Retain an adjoint collar of width $20h$ on both sides of each boundary, with $h$ a sufficiently large fixed integer. Remove any subset of links deeper inside the cubes, possibly just one central link per cube. Keep all other readings. Denote the resulting pair law by $P_-$ and put $B(P)=-\log Q_2(P)$. For each fixed $\epsilon,A>0$,
$$
 B(P_-)\le B(P)\le(1+\epsilon)B(P_-)+m^{-A}.                       \tag{3}
$$
For one omitted link in a large cube both endpoints already lie in the same cyclic observed component, even if every other link is read first. Large cubes allow a fixed fraction of the readings to be omitted. The thickening constant must allow the specified collars. The bounds in §§1–2 apply directly to $P_-$ as well.

**Proof.** Restore one side at a time. Write $Z$ for its retained record and $Y$ for the entire current opposite side. Let $W$ be the raw SU(2) boundary links on all the cubes and $X$ the omitted readings. Each plaquette lies inside or outside each cube, allowing shared boundary links. Thus $X$ and $Y$ are independent given $W,Z$ by the Wilson product, even under a tilt on $(Z,Y)$ alone.

As in [NW124 §3](neutral124.md), draw a second copy conditional on $Z$ alone. On the retained adjoint links form the relative sign cochain $z$. Mark every fully observed face with $dz=1$, adjoining faces in a common three-cube. Let $\Gamma$ be the entire components touching any boundary face with at least $h$ marked faces, of total size $j$. Each smaller touching component lies well inside the observed collar. It extends by zero as a closed two-cochain and has a primitive supported there by the relative cohomology of a four-box. Sum these primitives to $u$. On each boundary the coboundary of $z-u$ is exactly the restriction of $\Gamma$. Choose a deterministic boundary primitive $a$ of that restriction, possible by this identity. The remainder $z-u-a$ on the boundary is a vertex coboundary since $H^1(S^3,\mathbb F_2)=0$. Extend all the boundary vertex functions by zero off the boundaries. Apply their coboundary and $u$ to both copies. These simultaneous sign changes exchange the two face values precisely on the small components. They preserve the product weight and reference measures, keep $z,Z,Y$ fixed and are an involution with deterministic choices. No seam moves occur.

Consequently the original $W$ is determined by $\Gamma$ and the corrected second boundary $W'$, which is independent of $Y$ given $Z$. This independence persists under every tilt $T$ on $(Z,Y)$ alone. Write $I_T(X,Y\mid Z)$ for conditional mutual information with the original conditional extension. Then
$$
 I_T(X,Y\mid Z)\le I_T(W,Y\mid Z)\le H_T(\Gamma)
          \le \tau D(T\Vert P_{Z,Y})+O(m^{-A-2})
$$
for any fixed $\tau>0$ by enlarging $h$. For the last inequality the joint marked-face estimate in NW124 is $8\exp[(D_0/2-\beta/16)j]$ for any specified set of $j$ faces, $D_0=40+6\log(2+\beta)/s$. It uses the two true marginals before tilt. The count of labels of size $j\ge h$ is at most $\exp[C(1+\log m/h)j]$ by rooting at most $j/h$ components among polynomially many faces and counting bounded-degree spanning walks. With $v=\beta/64$ and $w=C(1+\log m/h)+(A+5)\log m/h$, both $\log E_{\rm true}e^{vj}$ and $\log\sum_\Gamma e^{-wj}$ are $O(m^{-A-2})$ for large $h$, since $\beta\ge c'\log m$. Compare the tilted law with both exponential weights as in [ET126 §2](tensor126.md) and use $w/v\le\tau$.

Apply [WT126 (4)–(6)](cycle126.md) at the vertex enlarged from $Z$ to $(Z,X)$. Its current edge tilt satisfies $2D(T\Vert P_{Z,Y})\le B(P_{Z,Y})$, and the increase in $B$ is at most $2 I_T(X,Y\mid Z)$. Recompute the tilt on restoring the other side. Take $(1+\tau)^2\le1+\epsilon$. This gives (3), the first inequality being projection.

For instance take a fixed thickening $k\ge 200h$ with the mesh tending to infinity. In the middle half of the thickening around one family of spatial grid planes place disjoint cubes of side $100h$ at spacing $160h$ in each available direction, away from the temporal ends. When necessary increase $k$ to fit the entire cubes and leave the outer collars inside the band. Their cores of side $50h$ contain a fixed fraction of all recorded links by counting the planes and their three extended directions. This argument controls a subset of dense prefixes. It leaves the information crossing the retained boundaries open.

## 4. Estimation from conditional draws only

Count independent draws of one bit under either indicated Wilson posterior, with the two initial first-record draws additional. For fixed $b_i$ choose a fresh fair source and observe its bit. Repeat until it equals $b_i$. The indicator of the direct source on acceptance is an $r_i$-coin, at expected cost at most 16 queries. No conditional likelihood evaluation is required.

**Affinity.** For $Q_2(F)\ge q>0$, $0<u,\eta<1/2$, a relative $u$ estimate with failure probability at most $\eta$ costs in expectation
$$
 O\left(\frac{n\log^2(2n)}{q u^2}\log(1/\eta)\right)               \tag{4}
$$
queries. This estimate uses signed samples. An exact coin of mean $w_i$ from the $r_i$-coin alone would be impossible across the full interval. At $r_i=1/2$ it would have to succeed surely, but any finite-time failure event of positive probability elsewhere has positive probability there too.

Here are the details. From a coin of mean $a$ generate a $\sqrt a$-coin. On trial $j=1,2,\ldots$ return one on a head and otherwise return zero with probability $1/(2j)$ before continuing. The coefficient of $(1-a)^j$ in the probability of zero is $(2j)^{-1}\prod_{l<j}(1-1/(2l))$, exactly the binomial series of $1-\sqrt a$. The expected trial count is at most $1/a$. Subtract independent outputs at $r_i,1-r_i$ to obtain $V\in[-1,1]$ of mean $\delta$ with $d=\delta^2=1-w_i$.

Set $L=\log(2n)$, $b_0=\lceil4096L\rceil$, $b_j=b_0 2^j$, $t_j=4\sqrt{L/b_j}$, $J=\lceil\log_2 n\rceil$. In a conceptual full sequence let $T$ be the first $j\in[0,J]$ with $|\bar V_j|>2t_j$ in a fresh pilot mean of $b_j$ samples, defaulting to $J$. In execution toss a fair continuation coin before entering each next level. If it fails set $D=0$. On reaching $T$ use two fresh independent means of size $b_T$ and set $D=2^T\bar V'\bar V''$. Conditional on the pilots,
$$
 ED=d,\qquad ED^2\le 2^T(d+1/b_T)^2 .
$$
With exception probability at most $2(J+1)(2n)^{-8}$ all pilots are within $t_j$ by Hoeffding. Then $T>0$ implies $2^T d\le288L/b_0$, and $T<J$ implies $d\ge16L/b_T$. Thus the first term in the expanded second moment is at most $d^2+288Ld/b_0$, the second $2d/b_0$, and the last at most $d/(16Lb_0)+1/(nb_0^2)$. On the exceptional event use $8n$ as the conditional bound. This gives $ED^2\le d^2+d/4+2/n$ and
$$
 E(1-D)^2\le w_i^2+(1-w_i)/4+2/n\le w_i e^{8/n}
$$
since $w_i\ge\sqrt{15}/8$. The expected number of samples of $V$ is at most $3\sum_{j=0}^J 2^{-j}b_j=O(L^2)$.

Conditional on the whole switched trajectory make independent estimates at every position. The product $\prod_i(1-D_i)$ has mean $Q_2(F)$ and second moment at most $e^8 Q_2(F)$. Average $\lceil4 e^8/(qu^2)\rceil$ replicates and take the median of an odd number at least $8\log(1/\eta)$ of independent such averages. Chebyshev and the binomial tail give (4).

**Minimum.** For $M_2(F)\ge q$ the expected query cost for the same relative guarantee is
$$
 O\left(\frac{n^2\log^2(2/u)}{q u^2}\log(1/\eta)\right).           \tag{5}
$$
Conditional on one trajectory, let $a\le1$ be the true smaller density. At level $j$ replace each $r_i$ by an independent average of $4096 n\,2^j$ coins and let $Y_j$ be the minimum of the two resulting products $\prod_i2\hat r_i$ and $\prod_i2(1-\hat r_i)$. Each product is unbiased for its own density, with relative variance at most $\exp(15/(4096\,2^j))-1\le 2^{-j}/64$. The relative error of their minimum is bounded by the larger relative absolute error. Thus $E[(Y_j-a)^2\mid{\rm path}]\le a^2 2^{-j}/32$.

Take $J_*=\lceil2\log_2(1/u)\rceil$, set $Y_{-1}=0$ and select just one level with probabilities $\pi_j\propto2^{-j}$ on $0\le j\le J_*$. Return $(Y_j-Y_{j-1})/\pi_j$ using the **same** trajectory at both levels. Its expectation is $E Y_{J_*}$ by telescoping, within $u M_2(F)/4$ of $M_2(F)$. Each conditional squared increment has expectation at most $3a^2 2^{-j}$ by the preceding bound, including $j=0$. The second moment of the returned variable is therefore at most $6(J_*+1) M_2(F)$ using $E_R a^2\le M_2(F)$. Its expected query count is $O(n^2(J_*+1))$. Use the same median procedure with groups of $\lceil96(J_*+1)/(q u^2)\rceil$. In both estimates (1) gives a separate multiplicative coding error at most $e^{m^{-A}}$.

These are conditional oracle costs. Rejection on a prefix of $l$ noisy pins from ordinary comparison-circle draws has acceptance in $[16^{-l},(15/16)^l]$ if one requires the specified coin outcomes. Exact posterior sampling may be extremely expensive. No polynomial algorithm in the Wilson size or free supply of rare trajectories follows.

## 5. Controls and reading

For a uniform perfect copy of $2^k$ letters both $M_2,Q_2$ are $2^{-k}$. Once the two first records coincide all assignment predictions agree. Testing only such a path misses its probability. For [OP126 §3](outside126.md)'s binary linear code with dual checks of weight $>N/4$, both source predictions agree until the second prefix including its target touches more than $N/4$ distinct positions. Yet the full antipodal-row law of its lifted chain has
$$
 Q_2=\prod_i\frac{1+e^{-2p E_i/m}}{(1+e^{-p E_i/m})^2}.
$$
With $\lfloor(S/\log S)^3\rfloor$ modes of $0<E_i\le1/\log S$ this is exponentially small in that mode count. The Gram proof for affinity alone still applies to these finite letters. One hidden neutral level at $S^{-2}$ changes $-\log Q_2$ by at most $\log 2$. A product of $S^3$ binary modes at fixed $E>3/C$ has $-\log Q_2=o(1)$. For the separate zero-deleted massless Bose gas the modes $0<\|j\|_\infty\le S/(12C\log S)$ already contribute order $(S/\log S)^3$ or more in log heat. No Wilson wall law is assigned to these controls.

Konrad Anand, Alistair Benford and Heng Guo, [Linear time approximation of the TV distance between product distributions](https://arxiv.org/pdf/2607.27088#page=4), proofs of Lemmas 2 and 3, use a posterior update and the predictable increments of its absolute bias. Their second-moment argument at (5) uses independent tails of product laws. Here the strings are dependent, the target is the common mass or affinity and the fresh fair assignments yield the product in (1). Luis Mendo, [An asymptotically optimal Bernoulli factory](https://arxiv.org/pdf/1612.08923#page=4), Algorithm 1 and (5)–(7), supplies the root-coin construction. The dyadic pilot, independent product and inverse continuation weights in (4) address the variance of the deficit at equality. For (5) compare Matti Vihola's [Theorem 3](https://arxiv.org/pdf/1512.01022#page=4) on the single-term estimator of Rhee and Glynn. The finite level cutoff here leaves an explicit relative bias.

[Finite checks](outside127.py) enumerate the switched experiment and the noisy channels, test the second moment and exhibit a late parity signal. These are algebra checks only. On [MP112](match112.md)'s volume-first calibration and the remaining inputs of [TL125](lifts125.md), proving the rare event in (2) at sufficiently large fixed $C$ would give the conditional edge $21/(11C)$ on the bounded buffered completion by [WT126](cycle126.md), with arbitrary waits only after joint fixed-window refinement. The event on the retained cyclic prefixes, interacting identification and whole raw edge remain open.

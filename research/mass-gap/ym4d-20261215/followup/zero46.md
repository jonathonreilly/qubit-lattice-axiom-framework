# ZR46. Long returns from three projected matchings of spatial cubes

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, zero46, same-family working argument from [ad926229](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/ad926229e4293bb7aefe485c945b394c352513da). Uses the positive diagonal transfer with its actual closing shift in [CE43 §§1–2,4](cone43.md), [GA30.3–4](activation30.md) and the half-time square in [TR42 (1)](tensor42.md). The matching argument below replaces the threshold rows of [SX45](six45.md). The Wilson heat upper bounds and exclusion of a second invariant at the positive calibration remain open.

## 1. A delay almost quadratic in the side divided by the long log heat

Ordinary isotropic four-dimensional pure Wilson SU(2), probability Haar, half trace, action $\beta\sum_p(1-\operatorname{Re}U_p)$, $\beta>0$. At each even spatial period $n$ take infinite time first. Use the Perron-normalized physical transfer $R$, $H=-a^{-1}\log R$ on its positive spectrum, $Z_j=\operatorname{Tr} R^j$, $a\downarrow0$, $L=an\to\infty$. Suppose only
$$
 D=1+\log Z_{n/2}=o(L),\qquad S=L/D.
$$
One may use $1+\log Z^0_{n/2}+\log8$ as an upper bound by [J9](joint9.md), keeping the ordinary torus below. For a real gauge-invariant $|F|\le1$ on $[0,d]\times[-d,d]^3$ with $d$ even and $ad$ bounded above and away from zero, let $g=V(F)$ be its initial prediction and $\nu_g$ its physical spectral measure. For all small $0<E<c$ and physical waits $w,B\ge0$,
$$
 \boxed{\displaystyle
 \int_{[0,E]} e^{-wx}(1-e^{-Bx})\,d\nu_g(x)
 \ \lesssim\ E\log^3(2/E)+ B\,\frac{\log^3(2S)}{S^2}.}                  \tag{1}
$$
Constants can depend on the fixed support bounds. With positive-time Gram matching, at **every** $B\to\infty$, $B=o(S^2/\log^3(2S))$, the return $\int e^{-Bx}d\nu_g$ converges to the limiting atom at zero. Indeed use $w=0$, bound the high remainder by $e^{-BE}$, and take $E\downarrow0$ through continuity points after the cutoff limit. Continuous compact tests including zero pass by uniform approximation in $e^{-x}$ with no constant term and bounded norms. In particular $n/2$ steps are allowed for $D=o(\sqrt L/\log^{3/2}L)$. No early heat hypothesis enters (1).

## 2. Fixed subsets first

Take $k=8$, $h$ an even large fixed multiple of $d$, $p$ a sufficiently large fixed integer multiple of $h$. For dyadic $1\le r\le S$ write
$$
 F_r=r^{-3}\!\sum_{j\in\{0,\ldots,r-1\}^3} U^{pj}F,
 \quad Y_r=2^{-k}(1-U_0^h)^k F_r,\quad |Y_r|\le1 ,
$$
where $U$ denotes the three spatial translations and $U_0$ the time translation. Use only $r\le c_0 S$ for a sufficiently small constant $c_0$. Cube origins are $2rp\,i$ with $i\in\{0,\dots,M-1\}^3$, $M=\lfloor n/(8rp)\rfloor\asymp L/r$. Denote translates by $Y_r(i)$. Write $P$ for the stationary law and $Q$ for ordinary $n^4$ torus probability.

For a fixed list of $v$ origins whose indices are all distinct in each of **two specified axes**, and integer $1\le q\le r$,
$$
 Q\prod_{i\text{ listed}} |Y_r(i)|^{2q}
    \le (Z_{n/2}^2/Z_n)\,(Cq/r)^{2qv}.                               \tag{2}
$$
To prove this expand the $2q$ spatial labels per cube, averaging independently over positions only. Fix all labels. In one specified axis $j$ let $d_b$ be the nearest distance of label $b$ to another in its own cube in that coordinate, on the cyclic grid of length $r$, counting ties. Actual projected distances along $e_0\pm e_j$ at the initial time are at least $p d_b$ from every other anchor. Different cubes have gaps at least $rp$ in that axis.

Set $A_\pm=U_{e_0\pm e_j}^{h/2}$ and expand each $(1-U_0^h)^k$ as $((1-A_+)+A_+(1-A_-))^k$. In a fixed term let $l_b$ be the number of plus differences at $b$. For the plus transfer, keep these differences at singleton projected anchors and expand the minus differences into translations. Repeated anchors are combined into one bounded slab after expanding their differences. The price for these expansions and coefficients is at most a fixed constant per label. The diagonal displacements at singletons leave a polydisc of radii $c p d_b$ with real gaps at least half the original gaps between distinct levels in transfer units, up to the fixed slab widths $O(kh+d)$. This uses the large pitch, even anchors and the two-level step. Use a common slab width $w_0=O(kh+d)$ and reserve $n/(2t)-w_0<w_0$ per following gap for the largest dyadic $t\le n/(2w_0)$. The padded Schatten bound GA30.3 and Hölder on the remaining gaps cost the plain diagonal trace divided by the ordinary partition, at most $Z_{n/2}^2/Z_n$ by CE43 (3). The closing unitary is retained, and shifts telescope. Cauchy on half radii and integration of the differences cost $C(1+d_b)^{-l_b}$ per label, also valid trivially at ties. If no singleton occurs use boundedness. The minus direction gives exponent $k-l_b$ on the same term. Geometric mean and summation give exponent $k/2$ per label in this axis. Apply the other axis to the **original** product, then geometric mean again. This leaves exponent $k/4=2$ per label per specified axis and just one trace price.

For $2q$ uniform labels on one cyclic grid, the mean of $\prod_b(1+d_b)^{-2}$ is at most $(Cq/r)^q$ by GA30.4's count. In brief, order cyclically from the first label, replace each nearest factor by the sum of the two neighboring gap factors, and in each term keep $q$ distinct gaps, which exist since each serves at most two labels. Their free sums cost $C^q$, the other gaps at most $\binom{r+q-1}{q-1}$ choices. Include $r(2q-1)!$ orders and starts, $2^{2q}$ terms and divide by $r^{2q}$. The two coordinates within every cube are sampled independently. This proves (2).

## 3. Paying for the choice of bad cubes

The proof works with **any** $s\le S$ large, setting $b=L/s\ge D$. Take $r\le c_0s$, $m=s/r$, $q=\lceil K\log(2m)\rceil$, $t_r=C_1\log(2m)/r$, with constants chosen large so $t_r<1$ implies $q\le r$ and $t_r\ge e^2 Cq/r$ in (2). We claim
$$
                    P(|Y_r|>t_r)\lesssim m^{-2}.                       \tag{3}
$$
Fix a public list of $N=\lceil 5 M m^4\rceil$ triples of indices, repetitions allowed, such that in any two coordinates and on any rectangle of subsets the list frequency is at most the product of the uniform fractions plus $m^{-2}$. Independent triples suffice for existence by union bound $3\cdot 4^M\exp(-2N/m^4)<1$ as in SX45 (2). Thus $N\lesssim b m^5$ even if $b$ exceeds every power of $m$.

Mark a slot bad if $|Y_r(i)|>t_r$. For each coordinate pair make a bipartite graph of the corresponding projected bad slots. For its maximum matching size $V$, (2), Markov and $P(C)^2\le Z_n Q(C)$ on the common time half give
$$
 P(V\ge v)\le \binom Nv Z_{n/2} e^{-2qv},\qquad 1\le v\le N .
$$
Indeed each prescribed set of $v$ slots forming a projected matching has the required distinctness. The probability comparison is applied **before** choosing a matching. For $v\ge b$, $\log(eN/v)\le C_2\log(2m)$, and $K$ sufficiently large gives $P(V\ge v)\le e^{-qv}$. Hence $\mathbb E_P V^2\lesssim b^2$.

In each graph take the endpoints of a maximal matching, a cover of all its edges. Let $J_i$ be the union on axis $i$ of its two endpoint sets. Every bad slot belongs to at least two of the $J_i$, as otherwise the pair of uncovered coordinates gives an uncovered edge. The simultaneous rectangle bound controls its bad frequency by $3m^{-2}+\sum_{i<j}|J_i||J_j|/M^2$. Take expectations, use Cauchy and $M\asymp bm$. All slots have the same marginal, proving (3). Using just one pair gives only a one-coordinate cover. Repeating diagonal triples allows two half-subsets to have joint frequency $1/2$ instead of $1/4$.

## 4. Accumulating the tails and extracting one power of energy

Let $R_0\le c_0s$ be dyadic and $r$ run down its dyadic divisors. Put $f_r(t)=\mathbb E_P(|Y_r|-t)_+$. Averaging the eight subcubes and Jensen give $f_r(t)\le f_{r/2}(t)$ for $r\ge2$. The thresholds satisfy $2t_r\le t_{r/2}\le4t_r$. Thus (3) gives
$$
 f_r(t_r)\le 3t_r P(|Y_r|>t_r)+f_{r/2}(t_{r/2})
          \lesssim r\log(2s/r)/s^2
$$
by iteration until the threshold reaches one, summing the geometric series with its linear logarithmic factor. For $0\le t<t_{R_0}$ use $f_{R_0}(t)\le t_{R_0}+ f_{R_0}(t_{R_0})$. On each $[t_r,t_{r/2}]$ use $f_{R_0}(t)\le f_r(t_r)$. Integrating $2 f_{R_0}$ gives
$$
 \mathbb E_P Y_{R_0}^2\lesssim \frac{\log^2(2s/R_0)}{R_0^2}
                               +\frac{\log^3(2s)}{s^2}.                \tag{4}
$$

In **stationary time**, split $F$ into even and odd parts about $d/2$, including link reversal. Apply (4) separately. Write $G$ for the spatial average of either part and $g_G=V(G)$. For $j\ge1$, $P[G U_0^{jh}G]=\pm\int z^{j-\eta}d\nu_{g_G}$, $z=e^{-ahx}$, $\eta=d/h$, by the adjoint insertion. Also $PG^2\ge\|g_G\|^2$. The unnormalized squared difference uses coefficients $c_0'=\binom{2k}k$ at lag zero, $2(-1)^j c_j'$ with $c_j'=\binom{2k}{k+j}$ at positive lag $j\le k$. For the odd part the off-diagonal sum is nonnegative by alternation. For the even part at $\eta=0$ the polynomial equals the Poisson average of $|1-e^{i\theta}|^{2k}$ at radius $z$, at least $c_0'(1-z)/(1+z)$ by the minimum of the kernel. Changing $z^j$ to $z^{j-\eta}$ costs at most $\eta(1-z)$ per power for $\eta\le1/2$, by $\sqrt z|\log z|\le1-z$. Choose $h/d$ large enough to absorb the sum. The squared triangle inequality for the two predictions now gives
$$
 \int \min(1,x) d\nu_{V(F_{R_0})}\lesssim
             \log^2(2s/R_0)/R_0^2+\log^3(2s)/s^2.                      \tag{5}
$$
A high difference of the *prediction* would lose the first power. Here the high difference is taken on the raw spacetime record.

## 5. Returning to the unsmoothed word

Use [CE43 §4 (8)–(9)](cone43.md) at pitch $p$ and radius $R_0$. For clarity, it gives exceptional mass at most $3 Z_{n/2}^2 e^{-c_2 L/R_0}$ on $x\le c_3/R_0$ where the spatial averaging multiplier has modulus below $1/2$. Indeed for each $1\le j\le R_0$ the time-half square and the two diagonals with each spatial axis $i$ bound
$$
 \|R^{\lfloor n/10\rfloor}(1-U_i^{jp})^l g\|^2
         \le Z_{n/2}^2(C l R_0/L)^{l/2}.
$$
Use $l=\lfloor\epsilon L/R_0\rfloor$ with $\epsilon$ small, absorb $12^{2l}$ and the inverse heat $e^{2c_3 L/R_0}$ by choosing $c_3$ smaller still. If the multiplier is small, on some axis the mean over $j=0,\ldots,R_0-1$ of $|1-\omega_i^{jp}|$ exceeds $1/6$ for the joint translation eigenvalue $\omega_i$. Jensen in $j$ gives the exception bound without a factor $R_0$.

Let $R_*$ be the largest dyadic at most $c_4 S/\log(2S)$, $c_4$ sufficiently small. Since $L=DS$, the exceptional mass for any $R_0\le R_*$ is $O(S^{-4})$. On the rest of the band invert the multiplier in (5). At $R_0=R_*$ take $s=S$ to obtain
$$
 \int_{[0,c_3/R_*]} x\,d\nu_g(x)\lesssim \log^3(2S)/S^2.
$$
Here $\log^2(2S/R_*)/R_*^2\lesssim\log^2(2S)\log^2\log(4S)/S^2$. At smaller dyadic $r=R_0$ choose $s=r/c_0\le S$ in (5). Then $\nu_g((c_3/(2r),c_3/r])\lesssim \log^3(2r)/r$. Sum over the bands above $c_3/R_*$ meeting $[0,E]$, costing $O(E\log^3(2/E))$. On the bottom interval use $1-e^{-Bx}\le Bx$. This proves (1).

If also $2au\sim C_*\log L$, $A=1+\log Z_{2u}=o(L)$, $T=L/A$, take $E=T^{-1/2}$. [SC43 (6)](tscheck43.md) at stride $\lceil1/(aE)\rceil$ costs $O(T^{-1/2}\log^3(2T))$ in squared norm on $[0,e]$, fixed $0<e<1/C_*$. The multiplier $1-R^{\lceil1/(aE)\rceil}U_i^{\lceil1/(aE)\rceil}$ has modulus at least $1-e^{-1}$ on $[E,e]$. Thus (1) on $[0,e]$ has right side
$$
 C\left(T^{-1/2}\log^3(2T)+B\log^3(2S)/S^2\right).                    \tag{6}
$$
With $B=T$ this improves the power in SX45 (1), since $S\ge T$. The return criterion only applies to the tested family. On a nontrivial total matched family, vanishing centered returns at an allowed diverging delay would exclude additional invariants, and [TR42 §4](tensor42.md) gives the conditional positive edge under its short bound. A nonzero limiting vector on that complement would lose a fixed fraction over any fixed increment, after every limiting wait.

## 6. A scalar test on two undifferenced Wilson readings

For centered $F$, take any integer $j\ge1$, put $G=F_{R_*}$, $G'=U_0^{jh}G$, $\epsilon_S=\log^3(2S)/S^2$. The proof of (5) actually gives
$$
  P|G-G'|^2\lesssim j\epsilon_S .
$$
Here $G_+$ denotes the even part of $G$. Its contact excess $PG_+^2-\|V(G_+)\|^2$ enters the squared difference with coefficient $c_0'$, and $1-z^{j-\eta}\le j(1-z)$. For the odd part the entire contact is controlled. Use the squared triangle inequality. Let $J$ be the two-reading law and $U$ the product of its true marginals. For $0<\lambda<1$ let $\alpha_\lambda=\sup_C (U(C)-J(C)/\lambda)$ over Borel sets of the two real numbers. Then
$$
 \langle g,e^{-BH}g\rangle
 \le 4\operatorname{Var}G+e^{-Bc_3/R_*}+O(S^{-4})
 \lesssim j\epsilon_S/\lambda+\alpha_\lambda+e^{-Bc_3/R_*}+S^{-4}.         \tag{7}
$$
Indeed use the exceptional set of §5 on the bottom band, $\|V(G)\|^2\le PG^2$, and $2\operatorname{Var}G=U|x-y|^2\le J|x-y|^2/\lambda+4\alpha_\lambda$. In particular $\alpha_\lambda=o(1)$ with $j\epsilon_S/\lambda\to0$ would kill the atom, using for instance $B=ahR_*\log(2S)$ in (7) and §1. This allows either a fixed physical stride or a diverging lag on local empirical means. It is different from testing all spatial links, or the thermal law of opposite slices, in [LP25](lift25-phase.md). Compare [VM36 §4](matching36.md) for time averages under the short hypothesis.

An exact attempt at that lower comparison uses two independent stationary Wilson fields. Swap their links internal to the $R_*^3$ translated support boxes of the second reading, leaving the first reading untouched. Use closed link boxes enlarged by one layer within the pitch and time margins. With $W=\exp(-\Delta\text{action})$ for the sum of both actions after minus before the swap, the Haar-preserving involution gives
$$
 U(C)=\mathbb E[W\,1_{(G,G')\in C}],\qquad
 \alpha_\lambda=\mathbb E_J[(\mathbb E[W\mid G,G']-1/\lambda)_+] .
$$
This is a local change of variables on finite periodic time first, then its Perron limit at each fixed cutoff, equivalently the finite-set Gibbs specification. Only straddling plaquettes change in the sum, at most $C d^3 R_*^3$ since each box has four-dimensional side $O(d)$. Thus $W\le\exp(C\beta d^3 R_*^3)$. This proves actual domination but gives a useless price at the [MC35 §4](matching35.md) crossing. The open estimate is the displayed **conditional** excess, for example at $j=\lceil\log S\rceil$, $\lambda=S^{-2+\eta'}$, $0<\eta'<2$ fixed, or any admissible margin. A raw bound on $W$ can be far too large. All expectations in (7) keep the original Perron weights. Independent draws of the pair cost whole fields and are not supplied by spatial translations.

## 7. Attacks, comparisons and search

* In SX45 (3)–(5) the one-witness code must retain the list slot and the entire sign choice. The binomial price works since the token reconstructs its label, and any further criterion for keeping that token shrinks the event. Reversing the order can make a single fair signed test $1+\sigma X$ identically two by selecting $\sigma=X$. In (2) above one equally cannot freeze a data-dependent matching and then apply the estimate without the set count. The same-field maximal matchings may differ in all three projections. Only the deterministic cover and simultaneous discrepancy reunite them. The [diagnostic](zero46.py) exhausts small covers, checks a false one-pair shortcut, the parity and averaging bounds, and the normalization of an exact replica swap on a finite control.
* **A stronger test of synchronized jumps.** Fix $0<\tau<1$, choose $q=1$ and a fixed large dyadic $r$ with $C/r\le\tau e^{-2}$ in (2). At the prescribed $M$ origins $(i,i,i)$, two-axis distinctness holds without disclosure. The square comparison gives
  $$
     P(\text{all }|Y_r(i,i,i)|>\tau)\le Z_{n/2}e^{-2M}\le e^{-c_\tau L}
  $$
  eventually by $D=o(L)$. A fair Markov bit of energy $L^{-2}$ read identically at every sampled site fails this Wilson bound. At stride $h$ the flip probability is $p_f=(1-e^{-ah/L^2})/2$. Exactly one flip in the $k$ increments has probability $kp_f(1-p_f)^{k-1}\asymp L^{-2}$. A flip after sample $j$ gives $|Y_r|=2^{1-k}\binom{k-1}{j}$ simultaneously at all origins by the partial alternating binomial sum, so take $\tau=2^{-k}$. This excludes that spatially synchronized record model. It leaves rare enough jumps, spatially varying paths and an invisible independent factor open.
* A hidden independent neutral level at $L^{-2}$ has bounded long log heat and returns almost fully at $L/2$. A separate exact conserved bit gives zero loss and violates finite Perron simplicity if added at cutoff. Both defeat a vacuum inference from (1) alone. For the fair bit itself the mismatch set has $U$-mass $1/2$ and $J$-mass at most $jah/(2L^2)$, so $\alpha_\lambda\ge1/2-o(1)$ under the margin of §6. For energies $1,L^{-2}$ and squared weights $1,L^{-8}$, the change estimates are absolute at **all** waits but the slower term dominates by wait $16\log L$ and thereafter. More generally take any positive squared overlap $b$ against unit weight, then the crossover is at $\log(1/b)/(1-L^{-2})$ for $0<b<1$. No positive relative loss follows for such waited cutoff vectors. A massless free Bose gas without its zero oscillator has bounded long log heat by summing the exponential in the momentum shell index. Its short log heat fails by order at least $(L/\log L)^3$ as in GA30. A fixed mass $\mu>0$ passes the short test for $C_*\mu>6$ by bounding energy below by half the sum of mass and absolute momentum. Pure exponential returns then lose $1-e^{-\mu s}$ over increment $s$ at every wait. These controls are not claimed to be Wilson fields.
* Read [the prior search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round46.md), [sources45](sources45.md), SX45, SC43, CE43, GA30, TR42, MC35 and VM36. Main and open PR searches on hidden invariant, ergodic decomposition and conditional variance with Wilson found no matching projected-tail argument. The conditional crossover PR was a broader hit. Literature searches on large-coupling Wilson uniqueness, common information, bipartite discrepancy and cut tests yielded no upper bound at the required crossing. A related recent method is Igor Balla, Lianna Hambardzumyan and István Tomon, [Factorization norms and an inverse theorem for MaxCut](https://doi.org/10.1007/s00208-026-03355-2), §4, Lemmas 4.3–4.4 and their proofs. Given the factorization-norm hypothesis, successive half-size restrictions decrease density multiplicatively and final deletion controls each remaining row and column. We lack that norm bound, and dropping exceptional coordinates would bias the tested mean. Section 3 charges their full frequency instead. No external theorem is imported.

[Finite output](ZERO46.txt) is a regression test only. Earlier Wilson inputs and this proof await independent review. No empirical premise, phase selection or claim of a matched mass gap.

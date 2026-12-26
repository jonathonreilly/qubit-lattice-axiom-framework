# PH213x. Zeros of a shared phase and the relative cost of intervening redraws

26 December 2026 UTC. Working argument. Consider the true stationary cylinder in [LP211b §1](localize211b.md) for the isotropic four-dimensional SU(2) action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$, $\beta>0$, probability Haar and finite spatial side $s\ge4$. Let $P$ be the row transfer on invariant functions with both spatial half factors, time-link integration, ground state conjugation and division by the actual Perron value. The cylinder retains the time links. Write $J_i f=f(X_i)$, so $J_j^*J_i=P^{|j-i|}$. For integer $b>0$ put
$$
 X=P^b,\qquad d_f=\langle f,(I-X)f\rangle .
$$
We price the change of a **two-row** measurement under an arbitrary ordered list of local redraws, relative to the losses of the two tests themselves. Both losses may tend to zero at arbitrary rates. The calculation also sharpens the finite-interval error in LP211b for independent-link layers.

## 1. Quantitative estimate

A layer is conditional averaging over any fixed set of spacetime links with no two in a common plaquette, keeping all other links. The layer projects orthogonally, even when the set is infinite, by the product conditional law (check first on cylinders). Use $K$ such layers in an arbitrary fixed order. Between them, before and after, one may insert any finite number of averages over arbitrary subsets of **temporal links alone** at no cost. Those prescriptions factor by time step conditional on all the spatial links. Denote the full product by $Q$ in function order, with the first application on the right. Randomizing the entire prescription independently of the field is allowed by averaging its estimates, including the costs if they vary. Put
$$
 H(K,d)=\begin{cases}
  K!/\sqrt{(K-d)!(K+d)!},&0\le d\le K,\\
 0,&d>K,
 \end{cases}
 \qquad
 \eta=4\sum_{n\ge1}n H(K,nb+1).
$$
Then $Y=J_b^*QJ_0$ satisfies
$$
 \boxed{\quad|\langle g,(Y-X) f\rangle|\le\eta\sqrt{d_g d_f}.\quad}       \tag{1}
$$
For $Q_{\le b}$ made by also fixing every spatial row from $b$ onwards and the time links starting there, one has
$$
 \|(Q-Q_{\le b})J_0 f\|\le
             2\sqrt{2d_f}\sum_{n\ge1} H(K,nb+1).                     \tag{2}
$$
By reversing the time direction one can impose both outer cuts, at twice the right hand side. No factor counts the number of spatial links. For $1\le d\le K$,
$$
 H(K,d)^2=\prod_{j=0}^{d-1}\frac{K-j}{K+d-j}
      \le \exp[-d^2/(K+d)] .
$$
In particular $\eta\le4x/(1-x)^2$ for $x=\exp[-b^2/(4K)]$, $K>0$. At $K\le b^2/20$ it is less than $0.028$. A sharper estimate for fixed positive $K/b^2$ follows directly from the factorials. If $K\le b$ both errors are zero. There is no small-error claim for $K\gg b^2$.

## 2. An exact coefficient estimate

Give all $K$ layers a **single** complex parameter $z$, replacing each projection $D$ by $D+z(I-D)$. Keep the extra temporal projections unchanged. The product has norm at most one throughout the unit disk, without commutation. If a Hilbert-valued polynomial $F$ of degree at most $K$ is divisible by $(1-z)^d$, then
$$
 \|F(0)\|\le H(K,d)
         \left(\int_{|z|=1}\|F(z)\|^2\,\frac{|dz|}{2\pi}\right)^{1/2}.  \tag{3}
$$
The constant for this coefficient norm is optimal. Scalarize by a unit vector. In the coefficient norm of Parseval the basis $z^j(1-z)^d$, $0\le j<N=K-d+1$, has Gram entries $(-1)^{i-j}\binom{2d}{d+i-j}$. The squared evaluation norm is entry $(0,0)$ of the inverse Gram. For $a,c\ge0$ the determinant of $\binom{a+c}{a+i-j}$, $0\le i,j<N$, with out-of-range entries zero, is
$$
             D_N(a,c)=\prod_{j=0}^{N-1}\frac{j!(a+c+j)!}{(a+j)!(c+j)!}.
$$
Indeed it is triangular at $a c=0$, and the formula is immediate for sizes zero and one. For positive $a,c$ expand by the two opposite corners (or take the two-by-two Schur complement of the middle). The recursion is
$D_N D_{N-2}=D_{N-1}^2-D_{N-1}(a+1,c-1)D_{N-1}(a-1,c+1)$.
The shifted product divided by $D_{N-1}^2$ is $ac/[(a+N-1)(c+N-1)]$, giving the formula by induction. The signs conjugate by a diagonal unitary. Thus the evaluation norm squared is $D_{N-1}(d,d)/D_N(d,d)=H(K,d)^2$, proving (3). For $d>K$ the polynomial vanishes.

## 3. How the zeros arise

A reading of rows at or before $i$, including only time links ending by $i$, spreads at most to $i+1$ in one layer. More precisely a layer shares its action on that reading with the layer updating just the arguments in the indicated half. The conditional factors on all unused links integrate to one. Any new dependencies are plaquette neighbors. A temporal-only projection preserves the half since the law decouples over time steps. These statements use actual conditional averaging, not independent draws of the two row arguments.

Compare a subword with $k$ counted layers to its restricted version when the right cut fixes rows starting at $j>i$. If $k\le j-i$, the outputs on the initial reading agree exactly. Before the last counted layer all used arguments are strictly earlier than $j$, and afterwards no time link starting at $j$ is needed. Also the pairing of the unrestricted subword against **any** reading of the opposite half starting at $j$ equals the original pairing. Indeed replace each step by its version fixing that opposite half and use that the adjoint of the restricted product fixes the opposite test.

Expand the deformed products at $z=1$. Each term of degree $k$ in $z-1$ is a linear combination of subwords with at most $k$ counted layers. Hence for an initial reading $u$ at or before $i$, the polynomial difference between full and restricted outputs has a zero of order at least $j-i+1$. For the pairing with an opposite reading $v$, so does $\langle v,(Q(z)-I)u\rangle$. Their circle norms are at most $2\|u\|$ and $2\|v\|\|u\|$, respectively. Evaluate at zero by (3).

For (2) telescope $J_0 f$ into $J_{-pb}f-J_{-(p+1)b}f$, $p\ge0$, stopping with a final translate too far to be affected. Every difference has norm $\sqrt{2d_f}$. For (1) telescope also $J_b g$ into $J_{(q+1)b}g-J_{(q+2)b}g$. The two supports have distance $(p+q+1)b$, and $n=p+q+1$ has $n$ realizations. The leftover terms are exactly zero for sufficiently far final translates. This proves both claims. In the two-cut comparison, the intermediate product with one side already held is still an allowed prescription. All operations can be checked on the infinite stationary path, or with enough untouched padding to cover every indicated support and update neighborhood. A short periodic closing cannot be silently substituted.

**Simultaneous version.** Partition the integers $0,\ldots,b$ into consecutive nonempty bands of sizes $h_a$. Split each counted layer into its commuting single-link averages grouped by the band of their spatial row. Leave temporal links and links outside those rows at their actual updates. Give each band its own parameter, one per band, shared through all layers touching it. Write $K_a$ for the corresponding number of layers. Then
$$
                      \|Y-X\|\le2\prod_a H(K_a,h_a).                 \tag{4}
$$
For any fixed choices of subwords on the other bands, passage through this band requires updating a spatial link in each of its rows. A retained entire spatial row separates the past and future, so the pairing stays unchanged by conditional independence given that row and preservation of each conditional half-law. Equivalently only past updates need be applied to the initial test, and their adjoints fix the final test. Furthermore one counted layer cannot advance the rightmost row by more than one. In particular a term choosing fewer than $h_a$ layers in the band cannot transmit the change, even if each chosen layer visits many of its rows. To see this without assuming a separate whole row was missed, apply the chosen layer only to the already reached arguments. While the rightmost row lies in the band, its spatial links must be updated to cross to the next row, and for the last row $b$ the final pairing can change only if its spatial links are updated. Time links starting at the rightmost row have not been exposed yet. Thus the same zero condition holds in this variable with the other variables arbitrary by expansion. Apply (3) successively, or take the tensor product of the evaluation functionals. One band recovers the absolute cost $2H(K,b+1)$. A band visited too rarely can suppress the comparison error even when the total schedule is long.

## 4. Slow levels, including arbitrarily small losses

When $\eta<1$ let $x_j=r_j^b$ be the eigenvalues of $X$, starting with one. The singular values $y_j$ of $Y$ obey
$$
                   |y_j-x_j|\le \eta(1-x_j).                        \tag{5}
$$
Indeed put $B=I-X$. The bound (1) factors $Y-X=\eta B^{1/2} C B^{1/2}$ for a contraction $C$ by the bounded pairing on the closure of the range. Then $Y=(1-\eta)X+\eta W$, with $W$ the compression of $\operatorname{diag}(I,C)$ by the isometry $(\sqrt X,\sqrt B)^{\mathsf T}$. Dropping the first $j$ modes of $X$ gives the upper by approximation numbers. For the lower use the first $j+1$ modes in $\operatorname{Re}Y\succeq X-\eta B$. Constants are fixed on both sides. The argument includes every centered unit normalized after any wait. It also works with approximation numbers if compactness is omitted.

For $t_j=[(y_j-\eta)/(1-\eta)]_+$ one has
$$
        x_j-\frac{2\eta}{1-\eta}(1-x_j)\le t_j\le x_j.
$$
If $\eta\le1/20$, then $t_j\ge x_j^2$ at $x_j\ge1/2$. In particular $b\sim h m$ with $m$ inverse spacing and $h>0$ fixed needs no threshold time for stationary boundary mixing. For $L=s/m$, $p\sim C\log L$, the absolute centered upper $\sum_{j\ge1} t_j^p\le e^{-\gamma p+o(p)}$ at every sufficiently large fixed cutoff in the spatial limit gives
$$
 \limsup_{L\to\infty}\|P^b|_{\mathbf1^\perp}\|
      \le 1-\frac{1-\eta_*}{1+\eta_*}(1-e^{-\gamma}),\qquad
                   \eta\le\eta_*\le1/20 .
$$
This test does not require an upper on the trace of the whole classical apparatus. It is stronger than a logarithmic bound used with differenced probes. Taking the physical refinement on a common logarithmic calibration still needs such an upper and a total strongly continuous match with constants identified.

## 5. A single phase for a whole replicated heat

A fixed clip cannot bound the full heat. The following comparison keeps **all** energies. On the centered row space put $Y(z)=J_b^* Q(z) J_0$. Let $p\ge1$ be an integer and $D=pK$, $d=b+1$. Average over the $D+1$ roots $\zeta$ of $\zeta^{D+1}=-1$. None equals one. Then
$$
 \boxed{
 \operatorname{Tr}_{c}P^{2bp}
 \ \le\ \frac{\mathbb E_\zeta\|Y(\zeta)^p\|_{\rm HS,c}^2}
                    {1-H(D,d)^2}
 \ \le\ \left(1+\frac{2D+1}{2d^2}\right)
                  \mathbb E_\zeta\operatorname{Tr}_{c}|Y(\zeta)|^{2p}.
 }                                                                  \tag{6}
$$
Here $\operatorname{Tr}_c$ removes the constant exactly. In particular for $K\le A b^2$ the cost in heat is at most $1+A p+1/(2d^2)$, **not exponential in $p$**, even for schedules of unbounded spatial extent. The first average pays only for the Hilbert–Schmidt norm of the $p$th power, which can be smaller than the singular value sum.

Indeed for any scalar entry $F(z)$ of $Y(z)^p$, $F-F(1)$ is divisible by $(1-z)^d$ by §3, without commuting the $p$ factors. The squared norm of the projection of the constant polynomial one onto this divisible subspace in degrees through $D$ is exactly $H(D,d)^2$, by (3). Thus
$$
 \mathbb E_\zeta |F(\zeta)|^2\ \ge\ (1-H(D,d)^2)|F(1)|^2.
$$
The rotated finite grid gives the exact circle norm by orthogonality. Sum over a row basis, then apply Schatten Hölder. For $d\le D$, write the factors of $H^2$ as $(D+1/2-j+1/2)/(D+1/2+j-1/2)$ for $1\le j\le d$. Using $\operatorname{atanh}u\ge u$ gives $H^2\le e^{-2d^2/(2D+1)}$. This proves the price, also when $d>D$. If there are several bands as in (4), use independent grids with $D_a=pK_a$ and sizes $D_a+1$, shared across powers separately in each band. The denominator becomes $1-\prod_a H(D_a,h_a)^2$ by tensor projection, since $Y(z)^p-X^p$ has every indicated factor. In particular the relative price in the denominator may use the most favorable grouping. The measured numerator must use **that same grouping**.

The circle norm step uses one phase across all $p$ occurrences and the conjugate phase on the adjoint side. Giving each factor its own independent phase would in general cost $(1-H(K,d)^2)^{-p}$ by successive projection, and need not measure the same heat. Already for $F=1-c(1-z)$, $0<c<1$, the mean of $|F|^4$ is strictly larger than the square of its mean square. For $F=1-z^2$ the two-point grid $\{i,-i\}$ overestimates the circle norm while for $1+z^2$ it gives a false zero. One needs enough grid points for the actual degree. The scalar projection price in (6) is sharp under just the degree and zero conditions, by subtracting the projection of the constant. This does not give optimality for Wilson.

At $2bp\sim C_*m\log L$ on the sizes of [GA30.5](activation30.md), $b\asymp m$, $K=O(b^2)$, a bound $\log(1+\mathbb E_\zeta\|Y(\zeta)^p\|_{\rm HS,c}^2)\le L^{\delta+o(1)}$, $0\le\delta<1$, implies that same bound on $\log\operatorname{Tr}P^{2bp}$ without the omitted tail of [HC211b (6)](clock211b.md). All GA30 probe, limit and vacuum qualifications still apply. The stronger upper on the expectation by $L^{-\alpha+o(1)}$ with $\alpha>0$ would instead give a full centered loss at each fixed physical increment, with limiting norm at most $e^{-\alpha T/C_*}$ at time $T$ by taking the largest ratio. Take the spatial limit first at each sufficiently large $m$ in the latter statement. No sign restriction on the phase-rotated tests is used.

### Excluding a neighborhood of the identity phase

To avoid relying on phases at angular distance $O(1/D)$, use $K\ge d$ and set $\delta_0=d/(4eK)$, $a=1-2\cdot4^{-d}$. Then
$$
 \operatorname{Tr}_c X^{2p}\ \le\
       8pK\,a^{-2p-1}
      \int_{\delta_0\le|\theta|\le\pi}
                     \operatorname{Tr}_c |Y(e^{i\theta})|^{2p}\,d\theta .       \tag{7}
$$
For $M=\sup_\theta\|Y(e^{i\theta})\|_{2p,c}$, the norm of the $d$th angular derivative is at most $K^dM$ by the polynomial Bernstein inequality, scalarized by duality and iterated. For a direct proof take a trigonometric polynomial of degree $K$. At zero its derivative is the sum of the $2K$ values at $u_j=(2j-1)\pi/(2K)$ times $(-1)^{j+1}/(4K\sin^2(u_j/2))$. Indeed the cardinal polynomials $\sin(Kv)\cot(v/2)/(2K)$ at $v=\theta-u_j$ interpolate up to a multiple of $\cos(K\theta)$, whose derivative vanishes at zero. The absolute weights sum to $K$ by testing $\sin(K\theta)$. See [Queffélec and Zarouf, Theorem 1.2, (1.5)–(1.9)](https://arxiv.org/pdf/1903.10801). Use the same argument with finite row compressions if necessary. Derivatives of orders $1,\ldots,d-1$ vanish at zero. Taylor and $d!\ge(d/e)^d$ make the variation from the identity-phase value at most $4^{-d}M$ on the omitted arc. Thus the maximum on the retained arc is at least $a M$, even when the global maximum is omitted. On an adjacent retained interval of length $a/(4pK)$ the norm is at least $a(1-1/(4p))M$ by the first derivative estimate. Integrating proves (7). Here $K$ is fixed in the spatial limit at each cutoff and the extra exponential rate from $a$ tends to zero in refinement. For simultaneous limits the additional $\log K$ must be paid. The relative estimate (1) is at $z=0$ and has **not** been applied to the unitary phases.

### Statistical price

Every ordinary subword between the two rows has a bounded kernel at fixed parameters. To see this, sample the transposed real subword, conditioning at row zero and observing the final value of row $b$. Initially the other row has density between $e^{-12\beta N}$ and $e^{12\beta N}$ against row Haar, $N=3s^3$, by conditioning on all its exterior and comparing the incident plaquette costs. Keep the initial entries of the final row never redrawn. Their marginal obeys the same upper with their own number of links, since the initial row at zero is distinct. Group all the other final entries by last redraw. Their conditional upper densities multiply by the same comparison in chronological order, integrating out unrecorded variables. The stationary row density has the same lower. Thus the kernel against the stationary marginal is bounded by $e^{24\beta N}$. Temporal-only layers do not alter this argument. This justifies finite Schatten norms and exhibits one severe cost of working with the full spatial row.

For a bounded centered pairing with both tests bounded by one, a term $D+z(I-D)=zI+(1-z)D$ costs at most $3$ in total absolute weight. In $p$ passages use the **same** $z$, starting each new history conditionally at the joined row. Sampling choices proportionally to absolute coefficients and using the corresponding phases gives an estimator of modulus at most $3^{pK}$. Independent complete trials numbering $\lceil 9^{pK}/(\epsilon^2\xi)\rceil$ suffice for additive pairing error $\epsilon$ with failure probability at most $\xi$. The grid average and the two copies in the square need their common phase and independent conditional randomness. With a known finite $n$-dimensional row compression and tests bounded by $M_0\ge1$, estimating its $n^2$ squared entries by independent pairs of such trajectories, at a common phase per pair, costs at most $\lceil n^4 M_0^8 81^{pK}/(\epsilon^2\xi)\rceil$ independent batches for the sum, by bounding the squared modulus of a batch. This is the compression **of the power**. There is no free estimate of the infinite trace, no control here of the omitted row basis and no claim of access to independent Wilson histories.

## 6. Controls and choice

In a stationary symmetric sign chain with correlation $r^{|i-j|}$, $0<r<1$, refresh consecutive sites $0,1,\ldots,b$ in that function order. Conditional means are $a_0(X_{i-1}+X_{i+1})$, $a_0=r/(1+r^2)$. In the centered row space
$$
           Y(z)=r^b-(1-z)^{b+1} a_0^b(1-2r a_0).
$$
Indeed all proper subwords leave the pairing unchanged. Immediately before the final step the coefficient reaching $X_b$ is $a_0^b$, all other terms fixed at that step. For $b=m$, $r=e^{-\mu/m}$ with fixed $\mu>0$, every circle value has modulus at most $e^{-\mu}+2\tanh(\mu/m)$, strictly below one for large $m$. This passes (6)'s absolute test for suitable exponents. For a hidden additional sign of physical energy $L^{-2}$, (6) already fails the absolute test on its own centered direction. In the free massless Bose control the $c(L/\log L)^3$ soft oscillators of GA30 force failure of the logarithmic test in (6) itself, even though a single slow sign only defeats the absolute test. These are comparisons, not Wilson estimates.

**Adverse replication.** A gapped product also warns against deriving (6)'s input by an independent-column count. Take $n$ independent copies of the sign chain at fixed $b,r$ with $K=b+1$ and update the entire row at each step. On a product of $j$ distinct signs the same expansion gives $Y_j(z)=x^j+(1-z)^{b+1}(y^j-x^j)$, $x=r^b$ and $y=x-a_0^b(1-2r a_0)$. The full subword at zero tensorizes. The deformed one does not. Independent phases applied separately to the coordinates would also compute a different heat. Compare the two squares already on degree two. Nevertheless $0\le y\le x$ gives
$|Y_j(z)|\le x^j+2^{b+1}j x^{j-1}(x-y)\le(x+2^{b+1}(x-y))^j$
on the unit circle. Thus a polynomial number of independent massive copies passes the full heat test for sufficiently large logarithmic coefficient.

The same calculation works for a whole Hermite tower. Take $n$ independent Gaussian AR(1) chains with $r_i=e^{-E_i}$, $E_i\ge\mu/m$, and the same consecutive **whole-row** conditional projections. For each ordinary subword the input and output coordinates are jointly Gaussian, since every update uses a conditional linear mean and fresh normal. Hence on the normalized Hermite monomial of multi-degree $k$ the coefficient is $\prod_i x_i^{k_i}$ except for the full subword, with $\prod_i y_i^{k_i}$. This follows immediately by expanding the two exponential generating functions. Telescope the product difference or take the linear terms in the product of the enlarged bases. The deformed modulus is bounded by
$$
 \prod_i(x_i+2^{b+1}(x_i-y_i))^{k_i}
 \le q^{\sum_i k_i},\qquad
 q=e^{-\mu}+2/\sqrt{m+1},\quad b=m.
$$
Indeed $2^{b+1}(x_i-y_i)=2\tanh(E_i)\operatorname{sech}(E_i)^b$, bounded using the maximum of $u(1-u^2)^{b/2}$. At $q<1$ the centered phase heat is at most $(1-q^{2p})^{-n}-1$. This covers all frequencies of a massive Gaussian cutoff with polynomially many oscillators in $L$ for each sufficiently large fixed $m$, with uniform exponents if the polynomial degree is uniform. A single missed massless oscillator still defeats the absolute criterion.

The short subword mechanism is related to [Gosset and Huang, pp. 2–3, (8)–(12)](https://arxiv.org/pdf/1509.06360), where a low degree polynomial preserves a distant pairing for frustration-free projectors. Here no Hamiltonian gap is assumed. The common label, high order vanishing and orthogonal minor are described with the arithmetic source readings in the handoff. [Finite control](phase213x.py) tests the coefficient constants, the ordered redraws, the pressure price and perturbed claims. No independent or formal verification. Retain the ordinary two-row loss and try to bound the signed return in (6) where it improves on the bare heat. Neither the absolute interacting upper nor its matched construction is proved.

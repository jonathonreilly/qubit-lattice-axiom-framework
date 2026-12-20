# AP106. Changing partners in the signed Wilson pressure

20 December 2026 UTC. OpenAI GPT-6.3 Astra/max alternative106. Same-family working derivation on 595b260be, pending independent verification. No empirical or framework premise.

## 1. Result

Take the ordinary isotropic four-dimensional pure SU(2) Wilson torus, probability Haar, cost $\beta(1-\operatorname{Re}U_p)$ with quaternion real part, $V=s^3$, $s$ even and $s\ge4\lceil(\beta\log(2\beta))^{1/5}\rceil$. Take $\beta$ sufficiently large and even $B\ge4$. Use the exact temporal support and unrestricted spatial sum $D_{\bf L}$ of [PS103i (3)](parallel103i.md). For each translate $p$ of the positive 12 square use partners $q_i$ of orientation 23 translated by $i$ in direction one from its base. At each step choose **any** list of at most $D\le c\beta^{1/3}$ distinct indices in $[4,s/4]$, with $c>0$ small absolute. The lists may vary with $p$ and time. Then
$$
 \boxed{\quad V^{-1}\sum_{p,\,(i_t)} |D_{(\{p,q_{i_t}\})_t}|
             \le 2(1.02)^{-2B}.\quad}                              \tag{1}
$$
This includes the exhibited fixed-$D$ adverse family of [DP103i §2](partners103i.md) at $R\ge1$ and sufficiently large $\beta$, even allowing every starting partner. Its separate unrestricted count of all distant stationary pairs exceeds our list budget. Every subfamily satisfies (1). In that adverse family the sum over words of absolute deletion charges can grow exponentially. Here the base deletions and partner deletions are both taken inside the logarithmic calculation before that summation.

There is also a direct strengthening of [SQ103i (1)](squares103i.md). Its bound holds for up to $c\beta^{2/3}$ distinct next labels per single square in arbitrary directions on the same sides. The proof below uses a local estimate for the **isolated three-dimensional row**. No conditional mixing assumption for the full four-dimensional law is made.

## 2. A conditional radial estimate in three dimensions

Use the normalized feature $f_p=\phi(r_p)/\|E\phi(r_p)\|$ from SQ103i (2), $r_p=\lambda\theta(U_p)$, $\lambda=\sqrt\beta$, with expectation in the periodic three-dimensional Wilson row. The denominator squared tends to $a=(3/4)^{3/2}$ by [RC103i (1)](row103i.md) and SQ103i (3),(6). Put $F_p=f_p-E f_p$. Use Hilbert tensor norms throughout. For $H_p=F_p$ or $F_p^{\otimes2}-E F_p^{\otimes2}$ and the sigma field $\mathcal O_d$ of all links outside the cube of sup radius $d$ about the base of the face, we claim
$$
       \|E[H_p\mid\mathcal O_d]\|_{L^2}
             \le C\eta(d),\qquad \eta(d)=(1+d)^{-2}+\beta^{-1/3}.   \tag{2}
$$
It is enough to take $d\le s/4$. Boundary conventions are immaterial by shrinking the working patch. This bounds the norm averaged over the true exterior, with no estimate at worst pins.

### Local differential identities

Take integer $1\ll r\le\lambda^{1/3}$ with a patch of side $16r$ inside the cube, centered near $p$. Constants below are uniform, at every indicated fixed moment order. Tree paths $G_x$ from its lower corner set coordinates in order. For a positive edge $e=(x,y)$ put $V_e=G_x U_e G_y^{-1}$. By [OA64 (2)](outside64.md) every plaquette chord has all fixed moment norms $O(1/\lambda)$. Each $V_e$ has chord norms $O(r/\lambda)$ by moving the unit step past at most two straight runs, exchanging one unit square at a time. Any two monotone paths of length $O(r)$ to a site differ by $O(r^2)$ such exchanges.

Let $d_0$ denote lattice exterior difference, $\Delta=d_0d_0^*+d_0^*d_0$ and $G=\Delta^{-1}$ on the infinite cubic lattice. For the unit 2-form $u$ at $p$ set $h=\chi d_0^*G u$, $l=\chi d_0G u$ with cutoff equal to one within $r$, zero beyond $2r$ and first differences $O(1/r)$. Then
$$
 u=d_0h+d_0^*l+q,\quad
 |h(x)|+|l(x)|\le C(1+|x-p|)^{-2},\quad
 |q|\le Cr^{-3}\text{ on the enlarged annulus, zero elsewhere}.
$$
Also $(d_0 h)_p=2/3=:v$ and $\sum|d_0 h|^2=v+O(r^{-3})$. Indeed the uncut derivative is the orthogonal curl projection of $u$ with diagonal $2/3$ by symmetry and rank two at nonzero frequency. Its kernel decays as $(1+|x|)^{-3}$, and the cutoff derivative obeys that bound on the annulus too. For the kernel estimates, decompose the Fourier multiplier of $\nabla^jG$ ($j=1,2$) into smooth dyadic shells $|k|\asymp b\le1$ and a smooth remainder. The denominator is $4\sum\sin^2(k_i/2)$. Rescaling and integrating by parts four times bounds each shell by $C b^{1+j}(1+b|x|)^{-4}$. Sum over shells.

For Cartesian color $a$ let $\mathcal D_a$ vary each positive link by left generator $h_e\operatorname{Ad}_{G_x^{-1}}e_a$. It has zero Haar divergence since the path to $x$ omits that link. Put
$$
 D_a=\mathcal D_a/\lambda,\quad
 X=\lambda\operatorname{Ad}_{G_p}\operatorname{Im}U_p,\quad
 Y_a=\lambda\mathcal D_a H,\quad A_a=X_a-Y_a,
$$
where $H$ is the row action without $\beta$. Thus $E[Y_a g\mid\mathcal O_d]=E[D_a g\mid\mathcal O_d]$ by integration in the interior. We need
$$
 \|A_a\|_4\le C(r^{-1}+r^2/\lambda),\qquad
 \|D_b X_a-v\delta_{ab}\|_2+\|D_b A_a\|_2
                    \le C(r^{-3}+r/\lambda).                      \tag{3}
$$

Write $Q_z$ for each plaquette in its tree frame and $X_z=\lambda\operatorname{Im}Q_z$. Differentiating its product gives
$\mathcal D_a Q_z=[B_{z,a},Q_z]+T_{z,a} Q_z$,
where $B_{z,a}$ sums $h_e e_a$ on the path to the base, bounded by $C$ by monotonicity and the decay above. $T_{z,a}$ sums the signed generators $h_e e_a$ transported by the short prefixes of $V$ around the face (include the inverse step for a negative edge). With $w_z=\sum_{e\in z}|h_e|$,
$$
 |T_{z,a}|+|\mathcal D_b T_{z,a}|\le C w_z,\qquad
 \|T_{z,a}-(d_0 h)_z e_a\|_k\le C_k w_z r/\lambda .
$$
Indeed $\mathcal D_b V_e=(B_{x,b}+h_e e_b)V_e-V_e B_{y,b}$ by the prefix property. This gives the bound on $D_b X_a$. Also $Y_a=\sum_z T_{z,a}\cdot X_z$. In $D_b Y_a$ the leading sum is $\sum_z T_{z,a}\cdot T_{z,b}\operatorname{Re}Q_z$, the rest bounded by $C\sum w_z|X_z|/\lambda$. Use $\sum w_z^2\le C$, $\sum w_z\le Cr$ to get the derivative estimates of (3), including mixed colors.

For the first estimate of (3), replacing $T$ by $d_0 h$ costs $O(r^2/\lambda)$ in fourth norm. The cube relation gives $\|(d_0 X)_z\|_4\le Cr/\lambda$ on each cube. To see it, transport the six faces to the common base along cube edges. The two products of three faces agreeing by cancellation give equality of the signed imaginary sums up to pairwise chord products times $C\lambda$. Undoing each short transport costs $O(r/\lambda)$ against the scaled face by Hölder. Thus the $l$ term costs $O(r^2/\lambda)$ too.

For the remaining annular sum $\sum q_z X_z$, use each face orientation's first axis as time. Replace paths by a time trunk then ordered spatial prefixes at cost $O(r^2/\lambda)$ by the monotone comparison. If the oriented crossing is reversed use its negative. At each step remove the common trunk rotation when taking norms. Gauge the crossing links to identity. For adjacent slice fields $L,M$ the face vector is then $Z_e=\lambda\operatorname{Im}(L_e M_e^{-1})$ up to a common sign, transported by the lower spatial prefix. In one color we have $S=b(L)\cdot Z$, $T=b(M)\cdot Z$ where $b$ uses the coefficients $q$ and the prefixes. Hence $\|b\|_{\ell^2}\le Cr^{-2}$ from $O(r^2)$ entries, and $\|S-T\|_6\le C/\lambda$ by telescoping $O(r)$ crossing chords per prefix and $\sum_{\rm step}|q|\le C/r$.

For clarity the [AN34 (5)](scalar34.md) argument here needs no four-dimensional period hypothesis. The marginal is proportional to $K(L,M)=\exp[\beta\sum_e(\operatorname{Re}(L_e M_e^{-1})-1)]$ times a positive semidefinite return kernel. This is the projected ordinary transfer to power $s-1$ with identical half spatial weights on the two ends. The gauge projection commutes with the unprojected convolution by simultaneous gauge invariance, which permits this one crossing gauge. Both kernels are positive semidefinite by the exponential Gram expansion and the commuting projection. Integrate the mixed third derivatives in each variable of $K$ along the left exponentials with frozen coefficients $b/\lambda$ against the return. The result is nonnegative by the Gram identity (use identical finite differences on both ends). Dividing by $K$, the singleton term is $-S^3 T^3$, and all others cost $C m^2(m+|S|+|T|)^4$ with $m=\sup\|b\|_2$, since each higher log derivative of order $j\ge2$ costs $\lambda^{2-j}m^j$. Symmetry gives equal sixth norms. Comparing $S^3 T^3$ to $S^6$ by Hölder yields $\|S\|_6\le C(m+\|S-T\|_6)$. Sum the $O(r)$ step norms. This finishes (3).

### Use evenness before bounding the error

The centered tests in (2) equal $f(X)$ up to $O(\lambda^{-2})$ in second norm, replacing $r_p$ by $|X|=\lambda\sin\theta$. This follows by OA64 (2), $|\theta-\sin\theta|\le C\theta^3$ and SQ103i's Lipschitz bound. Each such $f$ is even, bounded, with uniformly bounded derivatives through third order. Indeed write $\phi(|x|)$ as the conjugacy average of translates by $\exp(\operatorname{Ad}_h x/\lambda)$ of the normalized convolution from SQ103i. Each group derivative of order $j\le3$ of the convolution divided by its norm has $L^2$ norm $O(\lambda^j)$, by differentiating one factor, using the radial Gaussian chord bound for the exponential density and SQ103i's denominator bound. Explicitly a first exponent derivative costs $C\lambda^2\sin\theta$, higher ones $C_j\lambda^2$, and the density is at most $C\lambda^3 e^{-c\lambda^2\theta^2}$. The scaled exponential map has derivative costs $C_j\lambda^{-j}$ by differentiating the matrix exponential at skew matrices.

For $L=v\Delta_{\mathbb R^3}-x\cdot\nabla$ solve $Lu=f-E f(N)$, $N\sim N(0,vI)$, by
$$
 u(x)=-\int_0^\infty [E f(e^{-t} x+\sqrt{1-e^{-2t}}N)-E f(N)]\,dt.
$$
Convergence follows by Lipschitz continuity, the equation by Gaussian integration by parts, and each derivative of positive order $j\le3$ costs at most $\|\nabla^j f\|_\infty/j$. Since $u$ is even, solve $Lw_a=\partial_a u$ by the same formula with derivatives through second order. With $E_d=E[\cdot\mid\mathcal O_d]$, the first identity above gives for any scalar multiplier $M$ used below
$$
 E_d[M Lg(X)]
 =E_d\sum_{a,b} M(v\delta_{ab}-D_a X_b)\partial_{ab}g(X)
  -E_d\sum_a(D_a M+M A_a)\partial_a g(X).
$$
Apply first with $(M,g)=(1,u)$ and then $(A_a,w_a)$ to the leftover term. In the derivative estimate of (3) for $D_b X_a-v\delta_{ab}$ one can use fourth norm by the same calculation. Conditional contraction and Hölder now cost $C(r^{-2}+r^4/\lambda^2+r/\lambda)$ in second norm. Subtract the true mean at most doubling the error. Taking $r$ comparable to $\min(d/32,\lambda^{1/3})$, or the trivial bound at bounded $d$, proves (2).

## 3. The row sums

For positions a distance $d$ apart, the cross tensor of two centered tests in (2) has norm at most $C\eta(d)^2$. Indeed take disjoint cubes of radii $\lfloor d/5\rfloor$ and condition on their common exterior. The interiors are independent given that exterior by the plaquette action. Each conditional mean agrees with that given the entire complement of its own interior. Use Cauchy on their second norms, with the trivial bound for small distances. On a line with $4\le i<j\le s/4$ this gives also
$$
 \|E[H_p\otimes F_{q_i}\otimes F_{q_j}]\|
                \le C\eta(i)\eta(j-i).                             \tag{4}
$$
Use cubes at the two extremes at the respective gap scales and the bounded middle test. For small gaps retain just the other conditioning, if any. For $i=j$ the two-test estimate applies directly to $H_p$ and the centered tensor square.

For single squares sum the two-test bound over distances $d>M$ on a list of size $D$. The far cost is $C/M+CD\beta^{-2/3}$ since shells have $O(d^2)$ sites. For $d\le M$ fixed use RC103i and SQ103i (6) to get the Gaussian sum for the **unnormalized** covariance up to $o(1)$ by bounded Lipschitz coupling. The sum is below $1/16+o(1)$ as there, by projection idempotence. Take $M$ large then $c$ small to get SQ103i (5) through $D\le c\beta^{2/3}$. Its remaining proof is unchanged.

For (1) consider the four possible slots at a row, base and companion at each of the two incident crossings. Index a slot by the crossing and the kind, even if the two incoming and outgoing readings agree. For any subset $J$ of two through four slots use the joint cumulant tensor $C_J$ of the centered $F$'s. These are the raw moments except at size four, where the three pair products are subtracted, with slots restored to order. At each row and each given slot in $J$, fixing its label, the following bounds hold for the sum of $\|C_J\|$ over the choices on the other slots:
$$
 \begin{array}{c|cccc}
 J&\text{pure pair}&\text{mixed pair}&\text{mixed triple}&\text{four}\\\hline
 \text{bound}&.064&.0002&.0015&.0024
 \end{array}                                                      \tag{5}
$$
For mixed sets we can even sum over every companion without fixing one. The two slots of a pure pair are of the same kind.

Here are quantitative details. For mixed sets with only one companion use the two-test estimate, centering the base tensor square when needed. With two companions write $A=F_p$ or $A=F_p^{\otimes2}-E F_p^{\otimes2}$ for one or two base slots. The mixed tensor is
$$
 E[A\otimes F_{q_i}\otimes F_{q_j}]
$$
minus, for two base slots only, the two other pair products. Thus (4) and the diagonal estimate apply. The pair products cost $C\eta(i)^2\eta(j)^2$. Uniformly on the chosen lists the part outside $i,j\le 2M$ costs at most $C(M^{-1}+D\beta^{-1/3})(1+D\beta^{-1/3})$ for $D\beta^{-1/3}\le1$. Indeed for $i<j$ with $j>2M$ either $i>M$ or $j-i>M$, and each one-dimensional tail on at most $D$ distinct positive indices costs $C/M+D\beta^{-1/3}$. Reverse the order for $j<i$. For pure companion pairs use just the distance tail with one partner fixed. It therefore suffices to prove strict margins in (5) for the infinite Gaussian row, taking $M$ large, $c$ small and then $\beta$ large. On bounded sets RC103i and SQ103i give convergence of the tensor norms. For detail, the squared norm expands into finitely many expectations of products of kernel inner products on independent row copies. Use boundedness, compact convergence, coupling and convergence of the Fourier projection entries by Riemann sums. For pure pairs the absolute location drops out by translation.

In the Gaussian comparison write the three-component curls standardized to marginal variance one. In the following the original scale $\sqrt{2/3}$ is restored before applying each feature. The limiting kernel SQ103i (3) is a Gram kernel by Gaussian convolution and averaging directions. For its normalized centered $F$,
$$
 E\|F\|^2=3(1-\sqrt{3/5})/a-1<.042,\quad
 \|F\|_\infty\le 1+a^{-1/2}<2.25,\quad
 \|A\|_2<.465,\quad\|A\|_\infty<5.11.                            \tag{6}
$$
Write $c_d$ for the standardized covariance of parallel 23 labels distance $d$ along direction one, $b_i$ for the absolute standardized covariance between $p$ and $q_i$. With $u=4\sum_{k=2,3}\sin^2(\xi_k/2)$, $z+z^{-1}=2+u$, $0<z\le1$ and normalized integral over the last two frequencies,
$$
 c_d=\tfrac32\int z^d(1-z)/(1+z),\qquad
 b_i=(c_{i-1}-c_i)/4,\qquad
 \sum_{d\ge1}c_d=1/4,\quad \sum_{i\ge4} b_i<.04.                 \tag{7}
$$
Indeed the diagonal projection multiplier is $u/(u+|d_1|^2)$ and the 12,23 entry is $-d_1\bar d_3/(u+|d_1|^2)$, $d_k=e^{\mathrm i\xi_k}-1$. By symmetry the averaged $-\bar d_3$ can be replaced by $u/4$. Take the first-coordinate Fourier coefficient by the geometric series for the denominator inverse $z^{|d|}/(z^{-1}-z)$. Now $c_0=1$, summing over both signs gives $3/2$, and $c_3/4\le(3/8)\max_{[0,1]} z^3(1-z)<.04$. Both sequences are decreasing.

Use [PS103i (9)](parallel103i.md) on arbitrary centered even functions of the two lists. Their cross norm is at most the product of second norms times squared largest canonical correlation, since the degree-zero and degree-one Hermite coefficients vanish. The pure pair bound follows from $.042(1+2\sum_{d\ge1}c_d^2)\le .063$. A mixed pair sums to at most $.042\sum b_i^2<.000068$. A triple with repeated base sums to at most $.465\cdot.205\sum b_i^2<.000153$.

For two companions the diagonal $i=j$ contributes at most $\|A\|_2\cdot.465\sum b_i^2$. For $i<j$, $d=j-i$, apply the even estimate twice, once isolating $p$, once isolating $q_j$. The squared canonical correlations are bounded respectively by
$$
 \frac{2 b_i^2}{1-c_d},\qquad
 \frac{b_j^2+c_d^2}{1-b_i}.
$$
These follow by inverting the two-label correlation matrix. Also
$$
 \|F_{q_i}\otimes F_{q_j}\|_2<.124,\quad
 \|A\otimes F_{q_i}\|_2<.105
       \quad (\text{or }<.046\text{ for }A=F_p).
$$
For the first square use $.042^2+c_d^2\,2.25^2\cdot.042$. For the second use $\|A\|_2^2\cdot.042+b_i^2\|A\|_\infty\|A\|_2\cdot 2.25\cdot.205$, by the even estimate on squared norms. Centering the isolated complementary tensor can only lower its second norm. The geometric mean coefficient is bounded by $\sqrt{(2\|A\|_2\cdot.124/.75)(.205\cdot.105/.96)}$, replacing $.105$ by $.046$ when $A=F_p$. This bounds the off-diagonal expectation by $.060 b_i(b_j+c_d)$ or $.027 b_i(b_j+c_d)$ for $A=F_p$. Thus both orders contribute at most twice the stated coefficient times $.04(.04+.25)$. The two extra pair products together sum to at most $2(.042\cdot.04^2)^2$. These give strict margins for (5).

## 4. Sum the logarithm with the base retained

Consider either period $N=B,2B$, using separate labels at all crossings for now. There are $2N$ sites, one for each crossing and kind. A site means the whole temporal circuit, to be present or absent. For any available subset $S$ write $\Xi(S)$ for the integral on independent spatial rows with crossing factors $\langle f_{t},f_{t+1}\rangle$ at all available sites, using the same site label at both ends. Formula PS103i (3) gives exactly the mixed difference over all $2B$ sites of
$$
               2\log\Xi_B(S)-\log\Xi_{2B}(S\text{ lifted twice}).  \tag{8}
$$
Indeed constants per site or row cancel, a proper part of either disjoint circuit is a forest, and a crossing missing both circuits has zero defect. This keeps the actual base tilt in every integral.

Expand each moment at a row by its partition into cumulants. A singleton contributes the unit vector $E f$. Any nonsingleton block uses $C_J$ of (5). Join blocks if they share a site at opposite ends. A connected nonempty family of nonsingleton blocks is a polymer with support $P$ equal to the union of its sites. At a given end of a site at most one such block is possible. Its activity is the tensor contraction with singleton vectors on the remaining ends and is bounded absolutely by the product of block norms. Indeed merge two adjacent tensors by contracting all common indices, which costs at most the product of Hilbert norms by Cauchy. No index occurs more than twice, and all within-vertex self-pairings are absent. This also proves the assertion by finite-dimensional approximation. Thus $\Xi(S)$ is the disjoint-support gas of polymers in $S$, with empty term one. Sites unused at both ends contribute one.

Set $z_*=1.02$, $a_*=1/2$, $b=z_*e^{a_*}$, $X_*=1.17$. For any given site $e$ and label there,
$$
 \sum_{P\ni e}\ \sum_{\text{other labels on }P}
       b^{|P|}|w_P|\le b(X_*^2-1).                                \tag{9}
$$
Here sum over polymers, including different families of blocks with the same support. Explore from $e$ with a queue of its two free ends. At a free end take no block or a block containing that end. Each new site costs $b$ and contributes at most one more free end. An already seen site costs nothing and can only remove a free end. Reject occupied ends. This exploration with deterministic queue order counts every polymer, including cycles. Induction on the number of unresolved incidences bounds completions of a queue of $k$ ends by $X_*^k$, since a single end costs at most
$$
  1+(.064+2\cdot.0002)bX_*+3\cdot.0015(bX_*)^2+.0024(bX_*)^3
    < X_* .
$$
There is one pure and two mixed pairs, three triples and one four-slot block. Fixing additional labels does not increase sums of nonnegative weights. Subtract the empty exploration of weight one to prove (9).

For precision, for functions $g(S)$ write $g(S)=\sum_{A\subset S}g_A$ with inclusion allowing equality, by Boolean inversion. Coefficients depend only on labels on $A$. A product combines coefficients by union. For $\Delta_e(S)=\log\Xi(S)-\log\Xi(S\setminus\{e\})$ we claim, uniformly in the available universe $U$ and fixed label at $e$,
$$
  \sum_{e\in A\subset U} z_*^{|A|}\!
       \sum_{\text{other labels on }A}|(\Delta_e)_A|\le a_* .     \tag{10}
$$
Coefficients off $e$ vanish. Prove this by induction on $|U|$. Partition polymer families by the polymer at $e$, obtaining
$$
 \Delta_e(S)=\log\left(1+
       \sum_{P\ni e}{\bf1}_{P\subset S}\, w_P
       \frac{\Xi(S\setminus P)}{\Xi(S\setminus\{e\})}\right).
$$
On $P\subset S$ the ratio is the exponential of minus successive site differences on smaller universes, deleting the other sites of $P$ one by one. Use that exponential for every $S$ under the indicator. Its coefficient cost **after** attaching the indicator and its labels is at most $\exp(a_*(|P|-1))$ times the indicator's own cost. Indeed in each monomial all difference factors are rooted on sites of $P$, whose labels are already fixed. Dropping coincidences of newly summed labels can only increase the nonnegative majorant. The support size of a union is at most the sum of sizes. This proves the claimed cost termwise by (10) on the smaller universes, including repeated roots in powers. The sum inside the log after the initial one thus costs at most
$$
            e^{-a_*}b(X_*^2-1)=z_*(X_*^2-1)<1-e^{-a_*}.
$$
All its factors in the log series have the common root $e$, so the same product rule applies. The absolute log series costs at most $a_*$ and converges also on evaluating any mask. This proves (10), starting with no available polymer.

For $N=B$ the full difference selects only the full support, containing the base site at zero. For $N=2B$ it selects precisely those supports projecting onto all $2B$ sites modulo $B$. Every such support has size at least $2B$ and contains the base site at zero or at $B$. On each support, summing over the desired words with the two lifts identified costs at most the unrestricted sum in (10). Every chosen partner label occurs at least once, so no invisible free choice remains. Apply (10) with the two possible base roots and the factor two on the single period. This proves (1) with $4a_*=2$. In independent families the mixed tensors vanish, the gas factors by kind and the exact mixed difference is zero.

## 5. Splitting, limits and the next test

At each step now allow any of $\{p\}$, $\{q_i\}$, $\{p,q_i\}$ with the same lists. Require $p$ somewhere. Then
$$
 V^{-1}\sum_{p,\mathbf L}
      (1.02)^{\sum_t |L_t|}|D_{\mathbf L}|\le 2B .                  \tag{11}
$$
Indeed the single-period mixed difference selects the support of exactly those sites and the doubled difference selects supports projecting onto **exactly** those sites. Each labeled support in either sum specifies just one word. Its weight is bounded by the weight of the support in (10). Take any appearance of $p$ as root, summing over at most $B$ or $2B$ possible roots. There is no partner choice to pay when a step is a base singleton. If a designated step always contains $p$ replace $2B$ by two. In particular the full unweighted sum in (11) costs at most $2B(1.02)^{-B}$ per volume. Contributions with no base at all can instead be treated as single-square words, taking care to avoid counting the same words for different reference points.

**A separate sparse-list corollary.** Keep the preceding base $p$. Fix $\Lambda\ge1$ and $0\le\alpha<2$. In place of the line in (1) and (11), allow a list of distinct partner squares of arbitrary orientations and positions at each crossing. Require at most $\Lambda(1+r)^\alpha$ labels in every ball of radius $r\ge0$ in each list, measured by cyclic sup distance of bases, and distance at least $R_0$ from $p$. For some $R_0(\Lambda,\alpha)\ge4$ and sufficiently small $c(\Lambda,\alpha)>0$, the bounds (1) and (11) still hold through $D\le c\beta^{1/3}$. The original line calculation allows distance four without this additional threshold.

Indeed the pure pair sum in (5) still has limiting upper bound $.063$ up to an arbitrarily small error, by the single-square argument in §3 with the normalized feature and $D\le c\beta^{1/3}$. For the mixed tensors order the two companion bases by $d_i=d(p,q_i)\le d_j=d(p,q_j)$ and put $d_{ij}=d(q_i,q_j)$. Use cubes about $p$ and $q_j$ with radii $\lfloor d_i/5\rfloor$ and $\lfloor\min(d_{ij},d_j)/5\rfloor$. They are separated and miss the middle reading, discarding the second conditioning when $d_{ij}$ is bounded. Since $d_{ij}\le2d_j$, (4) is replaced by $C\eta(d_i)\eta(d_{ij})$. This bound includes coincident companion bases, using boundedness for both companion readings in that case. The additional pair products cost $C\eta(d_i)^2\eta(d_j)^2$, also absorbed. On each list the sum of $\eta(d(x,q))$ at distances at least $R\ge1$ is bounded by $C_\alpha\Lambda R^{\alpha-2}+D\beta^{-1/3}$ by dyadic shells, with at most $\Lambda$ further labels at zero distance. Sum first about $q_i$ with no lower cutoff and then about $p$ with cutoff $R_0$, reversing the two lists for the other order. Thus the mixed bounds become arbitrarily small by taking $R_0$ large then $c$ small. This proves (5) and the rest of the proof is unchanged.

Here are two limits on inference. A decoupled hidden bit of energy $L^{-2}$ on a spatial side $L$ contributes $\log(1+e^{-\tau/L^2})\le\log 2$ to log heat at time $\tau$. Multiplying every maximum mask integral by the corresponding independent trace adds a constant annihilated by the mixed differences. An entire independent massless Bose factor with momenta $2\pi j/L$ and zero oscillator omitted is equally invisible to those differences. For $\tau=C\log L$ the cube $1\le j_i\le L/(12\tau)$ already adds at least $-\log(1-e^{-1})$ per mode, violating [GA30 (5)](activation30.md). These extensions change the theory. Within the actual Wilson law, (11) also costs $o(B^{-3})$ per volume as $B$ grows in the leading window of [IP103i](interface103i.md). Removing these words leaves the leading $\pi^2/8$ for $B^3 h_\beta(B)$ there, under that input. No late-period bound on the remaining pressure, physical rate, matching or vacuum conclusion follows.

**Decision.** Keep a rooted support sum for changing companions. The next test is the three-label term (4) with partners distributed through a full spatial ball. In three dimensions summing $\eta$ itself over displacements diverges already at its inverse-square term. A useful input would control a centered *pair* in a common exterior with decay in its internal separation as well as the exterior radius. The single-feature estimate only sums the squares without this extra information. Absolute deletion before the logarithmic subtraction remains excluded by DP103i.

## 6. Sources and reproducibility

Read [the signed-pressure selection](sources103i.md), [slow-sector selection](sources105-slow.md), [GA30](activation30.md), DP103i, PS103i, SQ103i, RC103i, OA64, [W11](signed11.md), [AN34 §2](scalar34.md) and the current parts on 595b260be. Searches of default-branch code and open PRs for mixed Wilson pressure, remote partners and the Dobrushin radial method gave no matching proof in the returned material. No priority claim. The derivative arguments adapt the elementary angular and tree algebra to three dimensions. They do not assume a four-dimensional rectangle or stationary-limit estimate on an isolated row.

* Robert Gaunt's [§3, equation (3.4) before Lemma 3.3](https://arxiv.org/pdf/1507.08688#page=16) uses symmetry and a second Stein equation. Robert Gaunt and Heather Sutcliffe's [§2.2](https://arxiv.org/pdf/2305.06234#page=11) treats independent zero-mean vectors, with an even-function rate also in Theorem 2.14(i). Conditional plaquette variables are outside their sum hypotheses. Here the second equation controls the odd first derivative times the actual score error, requiring the **mixed** score derivative in (3).
* Rodrigo Bissacot, Roberto Fernández and Aldo Procacci's [Proposition 3.1 and (3.3)](https://arxiv.org/pdf/1002.3261#page=11) telescope a ratio for a finite subset gas with negative activities. Here the induction instead takes absolute Boolean coefficients rooted at a fixed **label**, because ratios at a single prescribed mask cannot pay for the number of partners. Roberto Fernández and Aldo Procacci's [Theorem 4 and §4.2](https://arxiv.org/pdf/math-ph/0605041) motivated counting by iterative generation. Paula Fialho and Aldo Procacci's [Corollary 2.1, (2.1)–(2.2)](https://arxiv.org/pdf/2505.22766#page=3) retains actual admissible neighbors. Their claw-free specialization requires the absence of induced three-leaf stars. A long polymer can meet three mutually disjoint short polymers here, so that specialization does not apply. Our exploration uses the two free ends of a root and at most one remaining end for a newly reached site.
* [Finite self-tests](alternative106.py) and [output](ALTERNATIVE106.txt) check rational margins, finite curl geometry, two-period folding, exact trace ratios on a synthetic three-sign row, and two adverse scales. In the independent case the base term is strictly positive while the exact pair term vanishes on every tested word. Coupling the signs makes all sixteen tested full differences nonzero. There is no stochastic or continuum measurement.

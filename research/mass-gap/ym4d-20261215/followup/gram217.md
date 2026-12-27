# PG217. A positive polynomial transfer for every waiting time

27 December 2026 UTC. Working mathematics on the ordinary isotropic four-dimensional SU(2) Wilson theory. No framework axiom or empirical input enters. The goal here is to replace every interior integration in [CT216](cubature216.md) at its order of row-label cost, preserve positivity and compare even the smallest centered losses **relatively**. This also controls the full [PM216](pair216.md) heat, including multiplicities, simultaneously at every period. It gives no uniform physical decay.

## 1. A link with the same random degree on both sides

Take $x,y,z$ on the unit quaternion sphere, probability Haar $dz$, $\alpha=3/2$, $u=(1+x\cdot y)/2$, $f_{k,z}(x)=((1+x\cdot z)/2)^k$. Use rising factorials $(a)_n$. The nonnegative Gram profiles are
$$
 J_k(u)=\int f_{k,z}(x)f_{k,z}(y)\,dz
 =\frac{(\alpha)_k^2(k!)^2}{(2\alpha)_{2k}}
   \sum_{j=0}^k\frac{u^j}{(\alpha)_j j! (k-j)!^2}.                    \tag{1}
$$
Indeed for $c>|v|$ the integral of $(c-v\cdot z)^{-2\alpha}$ equals $(c^2-|v|^2)^{-\alpha}$. Use the coordinate $(1+\hat v\cdot z)/2$ with beta density proportional to $r^{\alpha-1}(1-r)^{\alpha-1}$ by spherical slicing. Its moments are $(\alpha)_j/(2\alpha)_j$, so expansion around $c+|v|$ proves the identity, also immediate for $v=0$. Put $c=1-(t+s)/2$, $v=(tx+sy)/2$ near zero. Compare the $t^ks^k$ coefficients with those in $[(1-t)(1-s)-uts]^{-\alpha}$, expanding first in $uts$.

For $\beta>0$ take $R$ gamma with shape $\alpha$ and scale $2\beta$ and $b(r)=\sum_{l\ge0}r^l/(l!)^2$. Then
$$
 w_k=\frac{(2\alpha)_{2k}}{(\alpha)_k^2(k!)^2}E\frac{R^k}{b(R)},
 \qquad
 e^{2\beta u}=\sum_{k\ge0}w_k J_k(u),
 \qquad 0<w_k\le (k+1)\frac{(8\beta)^k}{k!}.                       \tag{2}
$$
In the coefficient at $u^j$ the sum over $k-j$ cancels $b(R)$, leaving $E R^j/((\alpha)_j j!)=(2\beta)^j/j!$. All sums are nonnegative. For the bound drop the denominator and use $(2\alpha)_{2k}=4^k(\alpha)_k(k+1)!$. In particular $\sum e^kw_k\le e^{16e\beta}$.

There is **no gamma integral in the finite prescription**. For a cap $N$ choose $v_k$ for $0\le k\le N$ by maximizing $\sum v_kJ_k(1)$ subject to
$$
 0\le v_k\le(k+1)(8\beta)^k/k!,
 \qquad [u^j]\sum v_k J_k(u)\le(2\beta)^j/j!\quad(0\le j\le N).
$$
The finite linear program has an optimum by compactness, and the first $N+1$ true weights are feasible. The deficit at $u=1$ is at most $e^{-N+16e\beta}$ by (2) and $0\le J_k\le1$. Every coefficient of the deficit is nonnegative, so the same bound holds on $[0,1]$. The optimizer also has $\sum e^k v_k\le e^{16e\beta}$.

For comparison, Ludwig Baringhaus and Rudolf Grübel, [Theorem 2(a), (13) and §5.1, (54)](https://arxiv.org/pdf/2301.03870#page=7), expand the normalized von Mises–Fisher density in single spherical beta powers at every concentration. Their proof at [pp. 24–25](https://arxiv.org/pdf/2301.03870#page=24) uses the shifted exponential series. Equation (2) needs a mixture of **integrated products** with equal degree and common $z$. Equations (1)–(2) supply that step directly. Searches on main de138ed5 and open PRs for “total degree cubature”, “Wilson” with “Gram mixture”, and “spherical beta” with “Wilson” returned no hits. No priority is claimed.

## 2. The finite matrix and its price

Use spatial side $s\ge4$, $V=s^3$, $d=3V$ positive spatial links and $d$ spatial plaquettes. Write $F_p$ for the plaquette half trace and $g x$ for the vertex gauge action on the row. With row and vertex probability Haar, put
$$
 h^2(x)=e^{-2\beta d}\exp\Big(\sum_p\beta(1+F_p(x))\Big),\qquad
 T(x,y)=h(x)h(y)\int\prod_{\ell=1}^d
                 e^{\beta(x_\ell\cdot(gy)_\ell-1)}\,dg .
$$
This includes both spatial half weights and temporal links. Fix $a\ge1$ and
$N=\lceil(200\beta+a+10)V\rceil$. In $h^2$ truncate the **single** exponential of the sum through order $N$, giving $\widehat h^2$. Keep its positive square root at each end. In the temporal product use the finite profiles of §1 multiplied by $e^{-2\beta}$ per link. Expand their product and keep only tuples with $\sum_\ell k_\ell\le N$. Do this before gauge integration. Call the resulting continuous transfer $\widehat T$.

For each $k$ use the same positive sphere rule $Q_k$ of degree $2k$ on every occurrence of the $z$ variable in (1). At general degree $D$ one may use $O((1+D)^3)$ nodes. In the parametrization $(\sqrt r e^{i\theta},\sqrt{1-r}e^{i\psi})$ Haar is independent uniform in $r\in[0,1]$ and the two angles, by the surface element. Use $D+1$ equally spaced points per angle. The surviving monomials are polynomials of degree at most $D$ in $r$. Use the positive Gauss rule with $D+1$ points there. Indeed the monic polynomial orthogonal to degrees at most $D$ has $D+1$ distinct interior roots, since otherwise multiplying by the factors at its interior sign changes contradicts orthogonality. Division by it proves exactness through $2D+1$ for the interpolating rule on its roots, and integrating squares of cardinal polynomials proves positive weights.

Index a finite row by $i=(k_\ell,z_\ell)_\ell$ under the total cap, dropping zero weights. Define
$$
 q_i=e^{-2\beta d}\prod_\ell v_{k_\ell}Q_{k_\ell}(z_\ell),\quad
 U_i(x)=\int\prod_\ell f_{k_\ell,z_\ell}((gx)_\ell)\,dg,\quad
 M_{ij}=\sqrt{q_i q_j}\int \widehat h^2(x) U_i(x) U_j(x)\,dx .          \tag{3}
$$
The columns $\sqrt{q_i}\widehat h U_i$ define a map $D$ with $M=D^*D$ and $\widehat T=DD^*$. Indeed integrating each $z$ exactly in the latter product first gives (1). The two gauge averages become a single relative gauge by invariance under simultaneous rotation and Haar invariance. No gauge invariance of the individual cubature nodes is required. Entries of $M$ are strictly positive since each integrand before gauge averaging is positive almost everywhere. Translation permutes the index tuples, $D$ intertwines translations and the two operators have identical nonzero spectra with multiplicities on every character. The matrix is symmetric and positive semidefinite.

All integrations in (3) reduce to **product** rules. Expand $\widehat h^2$ by plaquette degrees $j_p$ with $\sum j_p\le N$, using coefficients $\prod_p\beta^{j_p}/j_p!$ and factors $(1+F_p)^{j_p}$ inside the common exponential prefactor. At fixed pair of label tuples and spatial degrees, use degree $k_\ell+k'_\ell+\sum_{p\ni\ell}j_p$ at link $x_\ell$. At each vertex in the two gauge averages use separately the sums of the incident $k$ or $k'$ degrees. Quaternion multiplication and inversion on the sphere are linear in each participating variable separately. The bounds therefore integrate exactly. Terms and weights are nonnegative. The total degrees for these three arrays are at most $6N,2N,2N$ respectively.

The number of row labels is bounded by
$$
 \binom{N+d}{d} C^d(1+N/d)^{3d},
$$
by counting tuples and using arithmetic versus geometric means on the node counts. The same order $\exp[O(V\log(2+\beta+a))]$ covers the number of internal configurations in a single transition, using the three degree sums and the spatial tuples. Thus the cost is $O(\log(2+\beta+a))$ **amortized** bits per link or space-time site in these label arrays. Individual links can take large degrees. The cap couples the links. These are finite real-arithmetic specifications and label counts, with no claim of economical matrix storage, coefficient precision or efficient contraction.

## 3. No missed levels, even in an arbitrarily long power

Set $A=e^{-12\beta V}$, $\eta=(3V+2)e^{-N+48e\beta V}$. Then
$$
 A\le T(x,y)\le1,\quad (1-\eta)T(x,y)\le\widehat T(x,y)\le T(x,y),
 \qquad \eta\le e^{-(a+60\beta+7)V}.                                \tag{4}
$$
Indeed the per-link temporal deficit in §1 is also a relative bound before the constant factor since $e^{2\beta u}\ge1$. For the extra total cap the deleted unscaled terms cost at most $e^{-N}(\sum e^k v_k)^d$, again a relative bound. For the spatial exponential use the analogous bound $e^{-N+6e\beta V}$. The product of the two square roots retains at least the same fraction. Integration preserves these bounds.

In fact the **ungauged temporal** deficit is positive semidefinite. It is a series in products of the $u_\ell$ with nonnegative coefficients by the linear program and (1), including the deletion of tuples. Each $u_\ell$ is an inner product of $(1,x_\ell)/\sqrt2$ with its counterpart, and products use tensor features. The original and truncated kernels before averaging are invariant under simultaneous gauge action. Averaging either is equivalent to compressing on both sides by the gauge projection, hence preserves the order. With $h$ on both ends min–max orders each eigenvalue, also on each character. Replacing $h$ by $\widehat h$ only decreases the ordered values further. Indeed for the intermediate positive operator $B$ use $c=\widehat h/h\le1$. The nonzero spectrum of $cBc$ is that of $B^{1/2}c^2B^{1/2}\preceq B$, with the same statement on each character by equivariance.

Write $\tau_i,\widehat\tau_i$ for the ordered unnormalized eigenvalues paired within characters and padded by zeros. Both traces equal the integral of the diagonal. This follows also by summing squared feature norms using (2) with both gauge averages for $T$ and (3) for $\widehat T$. Consequently
$$
 0\le\widehat\tau_i\le\tau_i,\qquad
 \sum_i(\tau_i-\widehat\tau_i)\le\eta\operatorname{Tr} T\le\eta .
$$
The global Perron roots satisfy $(1-\eta)\Lambda\le\widehat\Lambda\le\Lambda$ by (4) and positivity. Dividing by these roots gives $\lambda_i,\widehat\lambda_i$ with
$\sum_i|\lambda_i-\widehat\lambda_i|\le 2\eta/A$. The same comparisons work in global decreasing order.

For either continuous kernel its normalized centered spectrum is at most $1-\delta$, $\delta=A^2/4$. In fact for its positive unit Perron function $\phi$ and root $r$ we have $r\ge A/2$, $\phi\le1/r$. The Markov kernel against $\phi^2 dx$ has density at least $(A/2)/(r\phi(x)\phi(y))\ge\delta$. Subtract $\delta$ times stationary averaging and divide by $1-\delta$ to obtain another stationary Markov contraction. This proves the bound and simplicity. The root lies in the trivial character. The cost of this crude estimate is explicitly absorbed in $N$.

With the two Perron entries paired, for **every** integer $b\ge1$,
$$
 \sup_{i\ne\mathrm{vac}}
 \frac{|\widehat\lambda_i-\lambda_i|}{1-\lambda_i}
 \le 8\eta A^{-3},\qquad
 \sum_i|\widehat\lambda_i^b-\lambda_i^b|
 \le 8\eta A^{-3}.                                                   \tag{5}
$$
Use $b(1-\delta)^{b-1}\le1/\delta$ by summing a geometric progression. The relative estimate also holds for losses at every power, since $x\mapsto1-(1-x)^b$ is increasing concave and vanishes at zero. This compares optimal contraction after any wait as in [SP192 (3)](spectrum192.md), without aligning individual vectors after the wait.

For $H_b=\sum_i\lambda_i^b$, $h_{p,b}=\sum_{i\in p}\lambda_i^b$ and $S_b=\sum_p h_{p,b}^2$, use hats for $M/\|M\|$. Then
$$
 |H_b-\widehat H_b|\le8\eta A^{-3},\quad
 |S_b-\widehat S_b|\le24\eta A^{-4}\le e^{-aV} .                     \tag{6}
$$
Indeed $H_b+\widehat H_b\le3/A$. This is an absolute heat error. It need not be small relative to the centered heat at extremely late times.

## 4. Replicas and controls

At $B=2t$ form $Y=M^t/\|M^t\|_{\rm HS}$ and use [PM216 (2)](pair216.md) with $Y$. Put $C=V^{-1}\sum_g(U_gY)\otimes(U_gY)$ for the common row translation, $W=\|C\|_{\rm HS}^2$, and use the entrywise square $J=C^{\circ2}/W$. Then $W/\|Y\|^4=\widehat S_B$ with operator norm in the denominator. The global Perron factor cancels in the test.

An exact sampling description uses $a_{gh}=\langle U_gY,U_hY\rangle_{\rm HS}>0$. Choose $(g,h)$ with probability $a_{gh}^2/(V^2W)$. Given these shifts take two independent endpoint pairs with law $(U_gY)_{ij}(U_hY)_{ij}/a_{gh}$. Expanding the square gives exactly $J$. Thus each of $n$ independent repetitions costs a fresh shift pair and two fresh conditional pairs. The endpoint arrays use $O(nV\log(2+\beta+a))$ bits plus $O(n\log V)$ for shifts. This assumes access to the exact weights, without a claim of efficient sampling. Conditional sharing within the pair and independent repetitions are distinct.

For $\beta\asymp\log m$, $L=s/m\to\infty$ first at each sufficiently large $m$, then $m\to\infty$, take $B\sim C_*m\log L$ and $n=\lceil L^\gamma\rceil$, $\gamma>0$. For an ordinary rank-$r$ signed approximation to $J^{\otimes n}$ with total entrywise error $\epsilon<1$, [PM216 (3)](pair216.md) and (6) give
$$
 H_{2B}-1\le S_B-1
 \le \left(\frac{r(1+\epsilon)}{(1-\epsilon)^2}\right)^{1/n}
                  -1+e^{-aV}.                                      \tag{7}
$$
Polynomial $r$ in $L$ and $\epsilon$ bounded away from one would give a full physical edge at least $\gamma/(2C_*)$ by testing the second eigenvalue. Conversely $S_B-1\le L^{-\gamma+o(1)}$ gives a rank-one probability fit of vanishing error at every strictly smaller positive repetition exponent, by the product affinity bound of PM216 and (6).

For a two-state stationary bit of either positive mass with energy $E$ and trivial translation action, $S_B=(1+e^{-BE/m})^2$. At fixed $E>0$ the rank-one test succeeds for $\gamma<C_*E$. At $E=L^{-2}$ or smaller it forces exponential signed rank for every fixed error below one, however small the stationary mass. A fair exchanged bit with a nontrivial order-two character gives $S_B=1+e^{-2BE/m}$ and also defeats the test. Independent translation projections would miss that character. These controls use exact finite bits, without applying sphere cubature to their laws. The elementary lower $\delta$ above goes to zero extremely fast and cannot itself imply a physical edge.

**Decision.** Attack (7) on the fresh paired powers of (3), especially whether spatial separation controls the signed rank after the common translation. [SP192](spectrum192.md) used a product rule with volume-dependent accuracy. [LT215](letters215.md) retained a fixed per-link maximum alphabet with marks and longer histories. [PT215](positive215.md) reduced the bit density on physical boxes with a finite range register. Here the price is a global cap and variable local degree, with a single positive semidefinite transfer and product rules conditional on degrees. Nontrivial matching, vacuum identification and the interacting upper remain open. [Exact finite diagnostics](gram217.py) compare sphere moments and the formal coefficients of (2), gauge multiplicity, the common translation and the sampling normalization. Run `python3 -I gram217.py`. No independent verification or formal replay is claimed.

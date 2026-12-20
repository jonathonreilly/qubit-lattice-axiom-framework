# MP112. A first moving Gibbs phase and two Wilson calibration bounds

20 December 2026 UTC. Ordinary isotropic pure four-dimensional Wilson SU(2), probability Haar and plaquette exponent $\beta$ times half trace. Same-family working derivation at 416677b8f. The phase selection below is distinct from [CQ111 (5)](calibrate111.md). The two endpoint bounds apply to **both** tests. No empirical premise, independent verification or identification of the interacting fields.

## 1. Two calibrations and what is selected

Use the same dyadic $m$, spacing $1/m$, gated unit-box reading $F=F(f)$ with $|f|\le1$, smoothing, two delays, $D(F)$ and fixed sufficiently small $\xi,\delta,\epsilon$ as in CQ111 and [RL111](refine111.md). The gate multiplies the reading only. At each $\beta$ take the set $K_\beta$ of stationary jointly translation-ergodic Wilson Gibbs laws with the axial, bond and all six swap positivity and symmetry tests used by [MA63 §§1–4](match63.md). Use existence from [MA54 §§1–4](match54.md) including ergodic selection, [OB52 §4](oblique52.md) and [CU52](continuum52.md). Alternatively assume [PH70 §1](phase70.md) on every stationary DLR law and its component decomposition. The first option needs no assertion on all stationary laws.

Set
$$
 q_m(\mu)=\sup_f \mu D(F(f)),\qquad
 \beta_m^{\rm ph}=\min\{\beta\ge0:\exists\mu\in K_\beta,\ q_m(\mu)\ge\delta\}.       \tag{1}
$$
At $\beta=0$ use product Haar. This calibration always takes infinite volume first. On the stated inputs, for both (1) and the original finite crossing $\beta_m^{\rm per}$ at $s=m^{12}$,
$$
 \frac4{c_0}\log m+\frac1{2c_0}\log\log m-O(1)
 \le \beta_m \le C m^6\log^2 m,\qquad c_0=1+20(1-\cos(\pi/8)).          \tag{2}
$$
The upper constant depends on the fixed test. No monotonicity or equality of the two couplings is asserted.

**Closure at fixed resolution.** The graph of $K_\beta$ on every compact coupling interval is closed. The DLR kernels on each finite set are jointly continuous in boundary links and coupling against continuous local tests. Stationarity, symmetries and reflection tests pass on continuous cylinders, then by second-norm approximation on the corresponding halves. For ergodicity, take a continuous local gauge-invariant $g$ with even enclosing stride $w$. By MA63 (1), in every approximating component
$$
 \operatorname{Var}\left(J^{-4}\sum_{z\in[0,J)^4\cap\mathbb Z^4}\tau_{wz}g\right)
 \le C\|g\|_\infty^2/J^2.
$$
Indeed at coarse radius $r\le1/J$ integrate $C/r^2$ in dimension four. Outside, use $CJ^2$ times the squared averaging multiplier of integral $J^{-4}$. Pass at fixed $J$, then let $J$ diverge. Projection on invariants kills every centered such $g$. Every translation-invariant vector is invariant under finite vertex gauges, since one can translate cylinder approximants away from any fixed finite gauge support and the DLR law is gauge invariant. Averaging continuous approximants over the incident vertices now gives the required density among these vectors. This proves ergodicity of the limit. No ergodic closure for arbitrary Gibbs models is used.

For fixed $m$ every $D(F)$ lives on one fixed finite set. The marginal densities there against product Haar converge uniformly along the graph. Indeed they are mixtures of the finite DLR densities, jointly continuous in interior links, exterior neighbors and coupling, with strictly positive continuous normalizers. Use compactness and a finite net of interior arguments before weak convergence. Thus $q_m$ is continuous even for the supremum over bounded Borel readings. The superlevel in (1) projects from a compact set on the interval in (2), giving the first point. It can be a jump. No maximizer in $f$ is required. Select a phase with $q_m\ge\delta$ and a reading giving $\mu D(F)\ge\delta/2$.

## 2. All four links at the lower endpoint

Choose $\ge c m^4$ unit plaquettes inside the gate box so far apart that no face touches two of their edge sets. Conditional on every other link the chosen four-link sets are independent. Orient one along its loop. Every incident external plaquette contains exactly one of the four links, five per link. Write
$$
 U_j=Q_{j-1}^{-1}\exp(\theta n/4) Q_j,\qquad
 Q_0=Q_4=1,\quad 0\le\theta\le\pi,\quad n\in S^2
$$
with $n$ an imaginary unit quaternion. The product is $\exp(\theta n)$. Product Haar gives the weight $\sin^2\theta\,d\theta$ times uniform direction and three independent Haar $Q_j$, up to normalization. This follows from the three partial products and the full product, followed by left multiplication of partial product $j$ by $\exp(-j\theta n/4)$.

At fixed frames and direction the exponent depending on these links is
$$
 \beta[\cos\theta+A\cos(\theta/4)+B(n)\sin(\theta/4)],\quad A\le20,\quad B(-n)=-B(n).
$$
Each exterior half trace is a unit real linear functional on the oriented unit link, also for inverse occurrences. Pair directions $n,-n$. Relative to
$$
 w_*(\theta)=\sin^2\theta\exp\{\beta(\cos\theta+20\cos(\theta/4))\},
$$
the residual weight $e^{\beta(A-20)\cos(\theta/4)}\cosh(\beta B(n)\sin(\theta/4))$ is increasing. Hence the conditional probability of negative trace is at least the normalized upper half of $w_*$ by nonnegative covariance of increasing functions. The denominator is at most $C e^{21\beta}(1+\beta)^{-3/2}$ by $1-\cos\theta\ge2\theta^2/\pi^2$. For the numerator integrate from $\pi/2$ to $\pi/2+(1+\beta)^{-1}$ and use the bounded derivative of the exponent divided by $\beta$. Thus the probability is at least $c\sqrt{1+\beta}e^{-c_0\beta}$. Identity exteriors attain this exponential cost, by maximizing the conditional exponent at $Q_j=1$ and $\theta=0$ or $\theta\downarrow\pi/2$ on the two domains. These frames maximize the exterior sum at fixed $\theta$ because the four link angles from identity sum to at least $\theta$ and equal angles maximize their cosine sum. For the last fact first reduce angles to sum $\theta\le\pi$, then average pairs using $2\cos((u+v)/2)\cos((u-v)/2)\le2\cos((u+v)/2)$.

The gate probability is at most $\exp[-c m^4\sqrt{1+\beta}e^{-c_0\beta}]$. At either crossing it is bounded below by a positive constant from $|\mu D|\le2\mu G$ or $E_P|Y|\le2P(G)$ and the definition of $\Phi$. Taking logarithms twice gives (2)'s lower bound.

## 3. An upper endpoint keeping the packet paths local

Use the packet of RL111 §2 with $k=32$, choosing its local dyadic tree inside a subbox of side strictly less than $1/4$ in physical units around its support, $\lambda=\sqrt\beta$, and now $R=m^2$. Invoke [W10.2–8](ward10.md) on large tori. For stationary components use the one-face and rectangle estimates on DLR laws from [MA53 §3](match53.md), including its open-path argument. Every differentiation has finite support and uses the Wilson kernel inside a still larger box given its exterior. The following changes matter for the reflected, independently translated packets and the finite crossing.

For a pair at either delay and any two smoothing shifts take the $16R$ dyadic grid with independent single-site offsets of [SI111 §3](shared111.md) around the pair. Restrict **only the random grid**, independently of the field, to placements where the sites and root of each local packet tree lie inside a single dyadic cell of side $4m$ per tree. This event has probability bounded away from zero, by summing the seam probabilities of at most eight intervals each of length $<m/4$ against period $4m$. The grid path to a packet site has a common prefix to that cell's corner. Prepend to its local path a coordinate connector to its local root from the same corner. Removing common prefixes or adjoining a common connector preserves sinc of the vector norm. Sorting the tails, connector and reversed local paths by rectangles costs $Cm/\lambda$ in second norm per site. The sum of square roots of all run lengths is $O(\sqrt m)$, including reflected paths. By the scaled face second norm and $\|b\|_1\le C m^2$, replacing the two sinc readings by their common-grid versions costs $Cm^3/\lambda$ in mean. The two gates cost $O(m^4/\beta)$.

For completeness, on this grid take the scalar characteristic test of the two colored packets with 2-form $f_*$ as in RL111. Use **both** compact potentials
$$
 h=\chi_R d^*\mathcal L^{-1} f_*,\qquad \ell=\chi_R d\mathcal L^{-1} f_* .
$$
By W10's Green estimates their first norms sum to $O(m^3)$, their suprema are $O(1/m)$, and the first norm of $f_*-dh-d^*\ell$ is $O(m^2(m/R)^k)$. The averaged neighboring-edge second norm is $O(\log(2R)/\lambda)$ by SI111 (6), unchanged up to a constant by restricting the grid event. Thus W10.3's cube identity paired with $\ell$, and W10.4's action derivative with $h$, cost $Cm^3\log(2R)/\lambda$ after averaging. Each local transport discrepancy is multiplied by a scaled face of bounded second norm. The divergence costs $C\|h\|_1/\lambda$. The differentiated packet costs $C R\|h\|_\infty\|f_*\|_1/\lambda=O(m^3/\lambda)$. These bounds are uniform over bounded exterior multipliers $|H|\le1$ outside radius $32R$, which are never differentiated. The projected variance $\langle f_*,dh\rangle$ is independent of the grid. Integrating the characteristic equation and averaging the two colors therefore gives the RL111 Gaussian pair moment multiplied by $EH$ to absolute error
$$
 C(m^3\log m/\sqrt\beta + m^{2-k} + m^4/\beta)+o(1).               \tag{3}
$$
The last error is the common scaled Fourier limit of RL111 and is uniform in the shifts. In detail, at either delay the two packet transforms divided by $m^2$ are bounded by $C_N(1+|p|)^{-N}$ at scaled momentum $p$, for every fixed $N$, by finite differences on the bump. The shift factors have modulus one, and rounding or changing shifts on compact momentum sets incurs only the corresponding uniform phase error. The multiplier of the projection has norm at most one, so truncating the integrable tails first gives uniform convergence of the colored Gaussian moments. The finite grid is embedded as soon as $s>64R$, and $s=m^{12}$ also exceeds $\log\beta$ at the proposed endpoint for large $m$. The DLR moment constants in MA53 §3 and every deterministic grid and kernel cost here are independent of the particular stationary law. Use the finite separation of the supports and the same strictly positive smoothed difference there.

At $\beta=C_1m^6\log^2m$, (3) can be made smaller than any **fixed** tolerance by choosing $C_1$ first. In the phase test use $H=1$. On $s=m^{12}$ the fraction of nearby pairs of placements in a given image of $Y$ is $O(((R+m)/s)^3)$. For the rest use (3) with the other product divided by two as $H$, then with $H=1$. By convexity over images the variance is $O(C_1^{-1/2})+o(1)$, and the mean exceeds $3\delta$ for large $C_1,m$. Choose the variance smaller than $\epsilon\delta^2/2$. Chebyshev gives $E_P\Phi(Y)>1-\epsilon$ at this endpoint. This proves the upper bound in (2) for the original first crossing and the phase choice without taking any limit at a fixed nonzero error as an exact Gaussian identity.

### Stronger bounds with earlier finite-list inputs

There is also a way to use *only fixed lists* at the high endpoint. With the additional inputs of [D15.1–5](frames15.md), and [MA53 §3](match53.md) for (1), both crossings satisfy $\beta_m\le m^4\log^6(2m)$ eventually. With the larger set of named hypotheses of [MW47 (1), §§2–7](matching47.md) and, for (1), its DLR extension in [MA56 §5](match56.md), both satisfy
$$
                \beta_m=o(m^{3/2+\eta})\qquad(\eta>0).                  \tag{3a}
$$
These uses of earlier conditional packet comparisons are separate from (3). In particular no joint Gaussian comparison at the moving crossing is asserted.

To fit D15 exactly use one spatial $12$ component in a fixed color and replace the lattice weight by $m\nabla_3^3[(\partial_3^{29}\varphi)(x/m)]$. Its continuum weight is still $\partial_3^{32}\varphi$. The independent rotations of the fixed colors give exactly the sinc marks. With $\beta=m^4\log^6(2m)$, D15.1 holds. For (3a) instead set $\beta=m^{3/2+\eta'}$ for any sufficiently small fixed $0<\eta'<\eta$. Then $r=m$, $n=m^{12}$, $\lambda=\sqrt\beta$ satisfy $n/r^2\to\infty$, $\lambda^{31/25}\le r\le\lambda^{4/3-d}$ for sufficiently small fixed $0<d<1/100$. The deterministic arrays have size $O(m^{-2})$. For each fixed list attach boundedly many coordinate runs to each local tree from one common root, without changing any norm. The characteristic comparison in MW47 suffices, even for repeated placements or singular covariance. No total variation estimate for a degenerate stack is used. The exponential one-face moment of [S11.2](stokes11.md) and its DLR version in MA53 make the gate loss $O(m^4 e^{-\beta/2})$ at either endpoint. All scaled packet integrals have the same Gaussian limit as in RL111 by the fixed smooth transforms. For fixed array size, convergence for every convergent sequence of displacement parameters gives uniform convergence over the compact smoothing range by subsequence extraction. Equivalently realize each smoothing average by an independent uniform point of a fixed box rounded to the mesh, then use bounded convergence.

It remains to justify the high **probability** in CQ111 (5) without a growing-list comparison. For any fixed integer $k$ let $U_k$ be the mean of the $k^3$ neighboring placements at stride $32m$ in one image of $Y$. Its first two moments involve at most four packets per term. In the Gaussian limit the single-product mean is greater than $4\delta$ by the choices in RL111. The covariance of two products tends to zero when their spatial separation in these units grows. Indeed each cross entry is the Fourier transform of an integrable product of two smooth transforms times the bounded projection multiplier, so it vanishes at infinity. Gaussian characteristic functions give factorization, followed by bounded integration of shifts and colors. Counting pairs in the $k$-cube gives
$$
     \lim_{k\to\infty}\lim_{m\to\infty}\operatorname{Var}(U_k)=0 .
$$
Tile a $J^3$ image by such $k^3$ subblocks, leaving a fraction $O(k/J)$ of sites. Every complete subblock has the same law. The triangle inequality in second norm for the centered average gives $\sqrt{\operatorname{Var}Y}\le\sqrt{\operatorname{Var}U_k}+O(k/J)$, also after averaging the sixteen images by reflection symmetry. First let $m$ diverge at fixed $k$, then let $k$ diverge. Thus $E_P\Phi(Y)\to1$ at these endpoints. For (1) just the two-packet expectation is needed.

In particular with the **finite torus** inputs of (3a), $\beta_m^{\rm per}m^3=o(m^{33/5}/\log m)$, so the elementary crossing-face comparison in RL111 §4 suffices on $s=m^{12}$ at its original $p=2/5$ without SW58. The physical purity premise remains open. This alternative replaces the annulus inputs with earlier packet inputs.

### Two shells suffice with D15 alone at the original period

At $s=m^{12}$ and $p=2/5$ one can instead use the D15 upper $\beta\le m^4\log^6(2m)$ and the elementary gauge argument of [CM57 §§1,3](critma57.md). Here are details for the **uniform** pin comparison. They use neither MW47 nor SW58. Use fixed physical collars in a positive buffer, and write $h_p=1-\operatorname{Re}U_p$. For $\beta\le m^3$ simply pay $O(\beta m^3)$. For $\beta>m^3$ the following estimates have constants depending only on collar geometry.

For a rectangular box $B$ of side lengths comparable to $m$, integrate links with at least one endpoint inside. Write $H_B$ for its internal sum of $h_p$, $J_B$ for the mixed sum, and $Y_B$ for the internal face sum on the eight one-step exterior facets as in CM57. In patches of side $L$ on each facet gauge the exterior links using coordinate paths from one root per patch. The sum of squared chords of all exterior links in mixed faces is at most $C(L^2Y_B+m^3/L)$. Indeed swapping the appended edge into coordinate order costs $O(L)$ plaquettes per path and Cauchy costs $O(L)$ on squaring. Averaging the root leaves $O(L)$ uses per plaquette, since the free coordinates beyond the swapped run require matching root coordinates. Patch seams cost $O(m^3/L)$ and facet intersections $O(m^2)$. This is CM57 (2)–(3). The gauge fixes vertices inside $B$ and changes crossing variables by Haar-preserving translations.

At arbitrary surrounding pins $y$ the partition on these links is at least
$$
 \exp[-C\{m^4\log(2\beta)+\beta(L^2Y_B(y)+m^3/L)\}]
$$
by placing all integrated links inside chord $\beta^{-1/2}$ of identity in the chosen gauge and telescoping products. Taking the expectation of $\exp(\beta(H_B+J_B)/2)$ costs at most the reciprocal, by dropping the remaining nonnegative action. Thus the conditional mean of $H_B+J_B$ is at most $C(m^4\log(2\beta)/\beta+L^2Y_B+m^3/L)$. At $L=1$ this is $O(m^3)$. Inside a slightly larger freely integrated box first use this crude estimate, then average over $\asymp m$ nested intermediate boundaries. Each facet plaquette occurs boundedly often. The averaged mean of $Y_B$ is $O(m^2)$. Use $L=\lfloor m^{1/3}\rfloor$ in the conditional estimate and the tower property to obtain mean internal action $O(m^{8/3})$ on the original inner box. This is uniform whenever the enclosing free margin has width a fixed positive multiple of $m$.

Let $\nu$ be the law with any outer pins and $\mu$ an unpinned reference on the same region. Take any nonnegative reading $h$ in a smaller inner box. Initially use bounded $h$ with $\nu h>0$. In the collar between these boxes, cover a strictly intermediate annulus by a fixed number of boxes with free margins as above, all disjoint from the support of $h$. The estimates hold under $\mu$ and under $h\nu/(\nu h)$ by the local Gibbs rule there. Averaging over $\asymp m$ radii again gives mean $Y_B+J_B=O(m^{5/3})$ on average in each law. Choose a **common** radius for which $A=\{Y_B+J_B\le C_0m^{5/3}\}$ has probability at least $3/4$ under both laws, by Markov with sufficiently large $C_0$.

For each pin $y$ admitting $A$ and each $y'$ with conditional probability $P_{y'}(A)\ge1/2$ use $L=\lfloor m^{4/9}\rfloor$ in the exterior gauge on both. The summed squared chords are $O(m^{23/9})$. For the same interior variables in these gauges one has $J_B(x,y')\le2J_B(x,y)+C m^{23/9}$ and conversely. The internal action and $h$ agree. Thus at $W=C\beta m^{23/9}$ the interior normalizers satisfy $Z_y\ge e^{-W}Z_{y'}/2$ by integrating on $A(y')$, and the numerators restricted to $A(y)$ satisfy the reverse upper comparison with factor $e^W$ against the unrestricted numerator for $y'$. Hence $E_y(h1_A)\le2e^{2W}E_{y'}h$. The typical $y'$ have $\mu$-probability at least $1/2$. Integrating both comparisons gives
$$
 \nu h\le(4/3)\nu(h1_A)\le(16/3)e^{2W}\mu h .
$$
Truncation handles general $h$. The radius can depend on $h$ and the outer pins, while the constant does not. Thus the log cost is $O(m^{59/9}\log^6(2m))=o(m^{33/5}/\log m)$, since $33/5-59/9=2/45$. This suffices for RL111 §4 on the original side and period under D15. It gives no purity estimate.

## 4. The matched space and the remaining physical heat question

At (1), take the selected laws, their constants, and **all** strictly future buffered gauge-invariant words with fixed bounded physical supports and bounded raw second norms, allowing different bounds for different words. Include whole products when they meet these conditions. Use one common free ultralimit of their translated reflected Grams, or an ordinary joint subsequence for any prescribed countable system. Under MA63 §4, spending part of each time buffer controls high energies uniformly. MA53's cone on the remainder controls rounding of the spatial translations. The resulting Hilbert completion has strongly continuous time evolution $e^{-TH}$. The raw law of bounded smoothed words can be extracted as in CQ111 §4 from the same phases. The all-family completion may be nonseparable.

For a centered family of fixed width $W$ and raw norm bounded by $b$, MA63 (2) gives
$$
 \langle v,e^{-TH} v\rangle\le C b^2(1+T/(W+2))^{-2}.
$$
Taking large $T$ after refinement and using density proves **simplicity** in this selected space, including rare readings. The calibrated vector satisfies
$$
 \langle v,(e^{-4H}-e^{-8H})v\rangle\ge\delta/2 .
$$
In particular the complement is nonempty, with no heat premise. There is no conclusion on mixtures of the selected laws, or on the finite crossing's diagonal limit from this argument.

For the positive edge use a separate even spatial cube at the **same coupling**. Let $S=s/m\to\infty$, $2u/m\sim C_*\log S$, and $G=\log\operatorname{Tr}(T_s/\|T_s\|)^{2u}$ for the full Wilson transfer. Assume the phase extension of [PE55](period55.md) and
$$
 G\le S^{\gamma+o(1)},\quad 0\le\gamma<1,\qquad \beta_m m^3=o(\log S).        \tag{4}
$$
For example the size condition is automatic for $\log S\asymp m^{10}$ by (2). The heat condition there is **open**. For any centered raw unit reading replace it by its conditional expectation given the exterior of a fixed larger buffered box. By DLR it is a local boundary reading, with the same reflected vector since every past test is exterior. Changing pins costs $O(\beta m^3)$ in the log weight and log normalization by counting the crossing faces. Comparing with the mixture of pins and applying Cauchy gives a supremum bound $B=\exp(O(\beta m^3))=S^{o(1)}$. Use [AR60 (1)](array60.md) on this representative with $M=\lfloor s/(64u)\rfloor$. Its spatial reflected quantity is $A=O((1+u/m)^{-2})$ by MA63 in that direction, without MA57's last crossing. Thus for $E<(3-\gamma)/C_*$
$$
 \|1_{[0,E]}(-m\log R_\mu)[F]\|
 \le \sqrt{A+116 B^2G/M}+
       (58B^2 e^{2uE/m}G/M^3)^{1/4}=o(1).
$$
Use real and imaginary parts separately. Positive compact filters below the threshold pass by fixed-time polynomial approximation, then density gives the edge $(3-\gamma)/C_*$ on the whole completion. For uniformly bounded readings and uniformly integrable squares by clipping, the size condition is unnecessary. With [SW58](swap58.md) including its premises it can instead be weakened to $\beta_m+m^3\beta_m^{1/4}=o(\log S)$ for the full completion. These are applications of the prior line bound, with phase and scale fixed by (1).

The log heat is over the full physical cutoff spectrum, including hidden slow levels. In particular one independent two-state cutoff factor at physical energy $S^{-2}$ adds at most $\log2$ to $G$ and violates uniform contraction after an arbitrarily long normalized wait if that factor is retained. The argument excludes a second vacuum on the specified completion using MA63, without deleting that factor from the heat or asserting a lower bound on every disappearing eigenvalue. A free massless Bose gas with the zero oscillator removed costs $\gtrsim(S/\log S)^3$ in log heat by [GA30](activation30.md) and fails (4). Neither (4), full Euclidean symmetry, identification with the interacting Yang–Mills continuum nor the unconditioned mixture vacuum is established.

[Finite checks](match112.py) and [output](MATCH112.txt) use the Python standard library. They check exact quaternion partial products and the signed exterior expansion, incidence counts, grid seam counts, a phase-mixture variance obstruction, a hidden two-state control and strict exponent arithmetic. They use no field samples and certify no asymptotics.

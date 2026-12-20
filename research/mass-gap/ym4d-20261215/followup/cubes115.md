# DC115. Two remote Wilson cubes. A rate with independent roots and a signed quadrature

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same-family working argument. No independent check. Use [CT111i §§1,4,5](crossing111i.md), [ST111i §1](strings111i.md), [VS111i §3](speed111i.md), [IN111i (1),(2),(5),(10)](interior111i.md), [PW111i (1)](power111i.md), the plaquette bound [OA64 (2)](outside64.md) and the folding argument of [PC114i §3](patch114i.md) in three dimensions. All spatial Wilson faces remain present. This changes the temporal action and does not establish an edge for the unrestricted transfer. No framework input.

Let $P,Q$ be two solid cubes with $L$ vertices per axis, or fixed connected cycle-containing graphs within them. Prescribe their temporal faces at every step and no other temporal faces. Use the pressure difference $D$ of ST111i. Translate the second cube by $r$ measured between lower corners, $d=\|r\|_{\infty,\mathrm{torus}}$. Take the even periodic isotropic pure Wilson SU(2) torus of spatial side $s$ and period $B$, probability Haar, action $\beta(1-\operatorname{Re}U_p)$ on retained faces in unit quaternion notation. Assume [PW111i (1)](power111i.md), namely large $\beta$, $2\le L\le\beta^{1/1000}$ and $s\ge1000\lceil\beta^{1/32}\rceil$. Write $D=2\log Z_B-\log Z_{2B}$ with the same stationary restrictions repeated on both lifts. Define
$$
 D_0=\lceil C_0 L\rceil,\qquad
 f(r)=\mathbf1_{d\ge D_0}\{D(P\cup Q_r)-D(P)-D(Q_r)\}.
$$
Set $f=0$ on the excluded set without computing the three terms there. For sufficiently large absolute $C_0$ and $\beta$ the first two eigenvalues of the pair crossing satisfy
$$
 -\log(\Lambda_1/\Lambda_0)
 =\min(\rho_P,\rho_Q)+O((L/d)^6+\beta^{-1/45})\quad(d\ge D_0). \tag{1}
$$
Here $\rho$ uses the individual periodic inverse curls of CT111i. The stronger lower bound on the pair rate valid also at fixed sufficiently large $d/L$ is
$$
 -\log(\Lambda_1/\Lambda_0)\ge(1-C(L/d)^3)\min(\rho_P,\rho_Q)-C\beta^{-1/45}\ge c/L.\tag{1a}
$$
For every even $B\ge CL^4$,
$$
 \|f\|_\infty+\|\Delta_1^4\Delta_2^4\Delta_3^4 f\|_{\ell^1}
 \le e^{-cB/L},                                                 \tag{2}
$$
with forward unit differences on the spatial torus. Consequently its **unnormalized** Fourier transform at a torus frequency $k$ satisfies
$$
 \left|\sum_r f(r)e^{ik\cdot r}\right|
 \prod_{j=1}^3|2\sin(k_j/2)|^4\le e^{-cB/L}.
$$
This includes, for example, the signed even-versus-odd displacement contrast in all three directions. It gives no bound when a frequency component vanishes.

For the **unweighted** sum there are deterministic displacements $r_i$ and positive weights $a_i$, independent of the Wilson integrals and $B$, with
$$
 \#\{i\}\le C L^6(1+\log s)^6,\qquad \sum_i a_i=\#\{r:d\ge D_0\},\qquad
 \left|\sum_r f(r)-\sum_i a_i f(r_i)\right|\le e^{-cB/L}.         \tag{3}
$$
The sum is already per one spatial volume after translating the initial cube. The weights in (3) still have volume size. The estimate controls the quadrature error. Section 5, (16) proves the actual Wilson bound $|f(r)|\le e^{-cB/L}[d^{-4}\log^6(2d)+\beta^{-1/4}\log^6(2\beta)]$ on the retained set. Section 6, (18) reduces the unweighted sum to a signed difference of one-row susceptibilities with a remainder controlled by a two-row overlap. Uniform control of these quantities as $s\to\infty$ at fixed $\beta$ remains open.

## 1. Two distinct projections

The row probability $\mu$ is the full three-dimensional periodic Wilson law with no temporal plaquettes. For each connected temporal crossing graph $G$, multiply its integrated kernel by the [CT111i (1)](crossing111i.md) scalar $\tau_G^{3/2} b^{1-|V(G)|}$, where $\tau_G$ is its tree count and $b=\int\exp[-\beta(1-\operatorname{Re}q)]dq$. For the pair use the product of the two scalars. They cancel exactly from $D$ at doubled period. The normalization of the row itself cancels in the same way.

In the Gaussian comparison let $Y_P,Y_Q$ consist of all periodic additive curls restricted to the respective cubes. Work on their open curl images. Their individual covariances $\Sigma_i$ satisfy $cI\le\Sigma_i\le I$. Indeed an open least-norm potential of a unit curl has norm $\le CL$ by VS111i (4). Fold it through the adjacent copies by coordinate reflections, reversing edges when needed. Multiply by a cutoff equal to one on the cube, changing by $O(1/L)$ along neighbors and supported within those copies. The reflected curl is copied with signs and bounded repetition. The cutoff error is bounded by $C/L$ times the extended potential norm. This gives a bounded right inverse to curl restriction, as in PC114i, including bounded $L$ by zero extension. Duality gives the lower covariance bound.

With $z_i=\Sigma_i^{-1/2}Y_i$, write the joint covariance as $I+H$, $H$ off diagonal in the two cubes. Then
$$
                      h=\|H\|_1\le C(L/d)^3                     \tag{4}
$$
in trace norm. Indeed use disjoint patches of radius $\lfloor d/5\rfloor$ around the two corners, with tangential boundary links zero in their additive projections. The periodic projection minus the sum of the two zero-boundary projections is positive by zero extension. At a central unit face its diagonal is at most $Cd^{-3}$ by the cutoff proof of IN111i (5) with scale $d/5$ (only the additive argument, valid on every lifted patch). The off-diagonal block of the restriction is the original cross covariance. Its trace norm is bounded by half the trace of that positive restriction by factoring through its square root and Hilbert–Schmidt Cauchy. Whiten using the preceding lower bound. Include the three colours throughout.

Each graph's projected potential is a linear function of its own $Y_i$, since two potentials with that curl differ by a gradient on the cube. Against **independent** standard $z_P,z_Q$, take the product $T=T_P\otimes T_Q$ of CT111i (2), with independent rotation projections. Its ground eigenvalue $\Lambda$ is the product, and its second ratio is $e^{-\min\rho_i}$. The actual joint Gaussian has density $w$ relative to this product. Its positive crossing spectrum is that of $T^{1/2}wT^{1/2}$, interpreted as a positive form since $w$ need not be bounded. Indeed factor the density-conjugated kernel $\sqrt w\,T\sqrt w$ into the two products of $\sqrt w\,T^{1/2}$ and its adjoint. The latter map is Hilbert–Schmidt by the bounded diagonal and $\int w=1$, or by the feature expansion of the continuous Gaussian kernel.

Here is a dimension-independent estimate for $S=T/\Lambda$. For a real unit vector $v$ and any real $a$,
$$
                 \|e^{a v\cdot z}S^{1/2}\|_{\rm op}\le e^{a^2}.  \tag{5}
$$
Before the invariant projection, diagonalize in each cube. CT111i §5 gives ground-transformed Mehler correlations $t_j$ and stationary variances $s_j=(1-t_j)/(1+t_j)$, including $t_j=0$. The square root has correlations $u_j=\sqrt{t_j}$. After scaling to unit variance and conjugating to Lebesgue measure the kernel on one line is a constant times
$$
  \exp\{-[(1+u^2)(x^2+y^2)-4uxy]/[4(1-u^2)]\}.
$$
Adding $b x$ to the exponent translates $x,y$ separately and multiplies by $\exp(b^2(1+u^2)/(1-u^2))$, by completing squares. Both translations are unitary. Take $b=a v_j\sqrt{s_j}$ and multiply. The commuting projection on the right has norm one, proving (5).

In the eigenbasis of $H$ put $q=\sum_j |H_j| z_j^2/h$ for $h>0$. For small absolute $h$, Taylor expansion of $\log w=-\tfrac12\log\det(I+H)+\tfrac12 z^t[I-(I+H)^{-1}]z$, using $\operatorname{tr}H=0$, gives
$$
        |w-1-\tfrac12 z^tHz|\le C h^2(1+q)^2 e^{C h(1+q)} .
$$
The compression of the linear term by $S^{1/2}$ vanishes, since it pairs different cubes and averaging either colour separately gives zero. By (5),
$\|S^{1/2} e^{b(v\cdot z)^2} S^{1/2}\|\le C$ for an absolute small $b>0$, by integrating $e^{\sqrt{2b}Gv\cdot z}$ against a standard normal $G$ and using the squared bound with half the exponent. Jensen on the weights in $q$ and a smaller $h$ give
$$
            \|S^{1/2}(w-1)S^{1/2}\|\le C h^2 .                  \tag{6}
$$
For $h=0$ equality with the independent law is exact.

For the Wilson pair apply IN111i with the two prescribed cubes on each row. The two root integrations factor at fixed rows. On good pairs multiply the two relative comparisons (2) there, using the common row weight only once at either endpoint. The bounded kernel factors cost at most $e^{CL^3}$ on discarded terms, absorbed by the freely large tail constant. Thus the pair also satisfies IN111i (10), with Gaussian kernel the product evaluated on the **joint** Gaussian row. Relative pointwise domination costs $C\beta^{-1/45}$ times its operator norm as in PW111i §1. The additive error can be made smaller than this relative to $\Lambda\ge e^{-CL^3}$. Apply min-max, (4),(6) and the lower bound on the individual second ratios to get (1). This alone pays for the error in the gap lower bound at $d\ge C L^{7/6}$. Section 4 proves (1a) down to $d\ge D_0$. Also the top is between constant multiples of $\Lambda$, and the Hilbert–Schmidt norm is at most $e^{CL^3}$. Using (1a), CT111i (9) gives the asserted period estimate for all three terms.

## 2. Spatial analytic continuation without a second volume

Use a real Gram feature $\phi_P$ for the actual CT111i (1) kernel before inserting any row measure. Such a feature is the tensor exponential feature projected by the compact vertex group, with the prescribed scalar. Its square norm is bounded by $e^{CL^3}$. Put $F_P=\phi_P\phi_P^t$ and likewise for $Q$. The pair's nonzero spectrum equals that of
$$
                    M(r)=E_\mu F_P\otimes F_{Q_r}               \tag{7}
$$
by the two products of the feature map. The expectation uses precisely the isolated three-dimensional row. No conditioning on an exterior is used in this section.

Fix one direction, write $l=L-1$, $a=r_j\bmod s$ in $[0,s)$, $h_j=\min(a,s-a)$. Keep the other two coordinates fixed. For $h_j\ge 4D_0$ use the positive spatial transfer $W$ of this row in direction $j$ with equal endpoint half actions and integrated normal links. Positivity follows from the quaternion exponential Gram expansion and commuting gauge projection as in IN111i §1. On slabs $[0,l]$ and $[a,a+l]$ insert the respective matrix features, obtaining matrix-valued kernels $A,B$ on endpoint rows. Include the transverse shift in $B$. Pointwise their Hilbert–Schmidt norms are bounded by $e^{CL^3}W^l(x,y)$ since the slab integrands without insertions are positive. In a real eigenbasis of $W$, with eigenvalues $\lambda_n$, extend (7) by
$$
 M(z)=\frac{\sum_{n,m}\lambda_m^{z-l}\lambda_n^{s-z-l}
                      A_{nm}\otimes B_{mn}}{\operatorname{Tr} W^s}.   \tag{8}
$$
Only positive eigenvalues occur inside the strip $l<\operatorname{Re}z<s-l$.

On $|z-a|\le h_j/4$ we have
$$
           \|M(z)\|_{\rm HS}\le e^{CL^3},\qquad
           \|M(z)\|_{\rm op}\le C\Lambda .                      \tag{9}
$$
For the first bound use Cauchy over $n,m$ with weights the moduli in (8). For integer real part the resulting $A$ square sum is the trace with $A$ and its slab adjoint inserted, contracting feature indices, divided by the partition function. It is bounded by $e^{CL^3}$ by the pointwise bound and composition of $W$. Similarly for $B$. Interpolate the nonnegative sums between neighboring integers by Hölder. The series converges normally on compact substrips by using endpoint real powers for domination.

For the second bound use Haagerup's tensor Cauchy inequality [G. Pisier, Introduction to Operator Space Theory, (7.2), pp. 123–124](https://bpb-us-e1.wpmucdn.com/sites.northeastern.edu/dist/4/7815/files/2024/07/Pisier.pdf#page=132). Here is the needed proof. Test (8) between unit vectors with Schmidt expansions $\sum_i b_i u_i\otimes v_i$ and $\sum_k c_k x_k\otimes y_k$, nonnegative coefficients. Cauchy over $n,m,i,k$ uses the same absolute weights times $b_i c_k$. The $A$ squared sum contains $|\langle u_i,A_{nm}x_k\rangle|^2$. At integer real part it is a matrix element of the reflected self-pair, tested by unit vectors $\sum_i b_i u_i\otimes\bar u_i$ and $\sum_k c_k x_k\otimes\bar x_k$. Indeed the second slab has its endpoints interchanged, giving the reflected feature. Spatial reflection reverses normal links and preserves the action and Haar. The temporal crossing kernel after this reflection is the reflected graph's kernel by inversion of the reversed edges. Explicitly $A^{\rm ref}_{mn}=\overline{A_{nm}}$ in the real spatial eigenbasis, using the conjugate temporal feature copy, at separation $\lfloor\operatorname{Re}z\rfloor$ or $\lceil\operatorname{Re}z\rceil$. The reflected pair therefore has the top bound of §1 with $\Lambda_P^2$ in place of $\Lambda$, where $\Lambda_P$ is the individual Gaussian top. Both separations exceed $D_0$ also at neighboring integer powers. The same proof gives $C\Lambda_Q^2$ for $B$, interchanging the two uncovered lengths. Hölder interpolation and Cauchy give (9) since $\Lambda=\Lambda_P\Lambda_Q$. The finite Schmidt proof extends by density. The reflected tensors used here need no positivity of a fractional-power kernel.

## 3. From analytic disks to the signed sum

By Cauchy in (9), on $|z-a|\le c h_j/L^2$ we have $\|M(z)-M(a)\|_{\rm op}\le c'\Lambda/L^2$ with $c'$ as small as needed. By (1a) the top of the positive $M(a)$ is simple and separated by $c''\Lambda/L$. Integrate the resolvent on a circle of radius one third this separation about the top. The Neumann series gives a rank-one analytic projection $P(z)$ differing from $P(a)$ by $O(c'/L)$, and an eigenvalue $\lambda(z)$ within $O(c'\Lambda/L^2)$ of the original by the normal resolvent bound. Thus $N(z)=M(z)/\lambda(z)-P(z)$ has operator norm $\le1-c'''/L$ and Hilbert–Schmidt norm $\le e^{CL^3}$. For $p=B,2B$,
$$
       |\operatorname{Tr} N(z)^p|\le e^{CL^3}(1-c'''/L)^{p-2}.
$$
For $B\ge CL^4$ the function $2\log(1+\operatorname{Tr}N^B)-\log(1+\operatorname{Tr}N^{2B})$ is analytic and bounded by $Ce^{-cB/L}$. At integers in the disk the continued leading eigenvalue remains the top by separation. Subtract both constant single-cube defects to get an analytic extension of $f$ there with the same bound.

For $d\gg L^2$ take a coordinate attaining $d$. Four differences along it have bound $C e^{-cB/L}(L^2/d)^4$ by Cauchy and iterated integration over unit segments. Applying differences in the other directions costs a constant factor since that coordinate does not change. At smaller distances use the uniform bound. Summing over $O((1+d)^2)$ sites per radius and absorbing polynomial powers of $L$ proves (2).

For (3) partition each signed coordinate by dyadic absolute size $H$, separating zero, the endpoints and the threshold $D_0$. Keep every coordinate of size $O(L^2)$ individually. Split each larger dyadic interval into $O(L^2)$ subintervals of length at most $cH/(4L^2)$. In a product box of maximal scale $R$ set $m=\lceil C\log(2+R)\rceil$. In each nonsingleton interval match its uniform discrete moments through degree $m$ by a probability on at most $m+1$ of its points. This follows by dropping an atom at a time along an affine dependence of the moment vectors until at most $m+1$ remain. Choose the first possible pivot in a fixed ordering to make the rule deterministic. At any fixed choices of the other integer coordinates the Taylor expansion around the first point has remainder $\le Ce^{-cB/L} 2^{-m}$ by the disk bound. Replace the three averages one after another, using only positive unit weights. Multiply the resulting tensor weights by the box count. Exclude boxes below threshold. There are $O(R^3)$ points at each maximal dyadic scale and $\sum_R R^3 2^{-m}<\infty$ for the indicated large constant. This proves the error and the count in (3).

## 4. The rate at separation proportional to side

Here is the additional argument for (1a). It also distinguishes the summable Gaussian part from the Wilson error. Write $\rho=\min(\rho_P,\rho_Q)$, $h$ as in (4), and $f_{\rm G}$, zero below $D_0$, for the same two subtractions with the Gaussian crossings and their true **joint** Gaussian row. We obtain
$$
 \sum_r |f_{\rm G}(r)|\le e^{-cB/L},\qquad
 |f(r)-f_{\rm G}(r)|\le \beta^{-1/45}e^{-cB/L}.                 \tag{10}
$$
The last inequality has no decay in $d$. It gives a one-volume bound for arbitrary lists of up to $\beta^{1/45} e^{cB/(2L)}$ destinations. At fixed $B,\beta$ this leaves the infinite list open.

**The ring with a twist.** Scale $H$ to $\eta H$ in the density $w_\eta$, initially $0\le\eta\le 1$. Let $T_0$ denote the Gaussian product without rotation projections. The separate projections average over $\mathcal G=SO(3)\times SO(3)$ acting on the respective colours. They commute with $T_0$. In $T^{1/2} w_\eta T^{1/2}$ one may replace $w_\eta$ by $\bar w_\eta(z)=\int w_\eta(Oz)\,dO$ exactly because the two sides are independently invariant. Thus the projected trace of power $N$ is the integral over $g\in\mathcal G$ of the unprojected product with $\bar w_\eta$ inserted at every time and a single final twist $g$. Denote this averaged trace by $Z_N(\eta)$. All ground factors in CT111i §5 are invariant. Their eigenvalue is $\Lambda$ as before.

For each scalar mode $j$ (a colour triple in one cube), use the correlation $t_j$ and variance $s_j$ in §1 and let $g_j$ be the corresponding rotation. Write $C(k)$ for the block diagonal covariance with blocks $s_j t_j^{|k|} I_3$. At fixed twist the normalized free trace and the covariance on its circle are
$$
 Q_N(g)=\prod_j\det(I-t_j^N g_j)^{-1},\qquad
 C_g(i,j')=\sum_{m\in\mathbb Z} C(j'-i+mN) g^m ,                \tag{11}
$$
up to replacing $g$ by its inverse throughout. The determinant follows by integrating the $N$-step normal transition density at the rotated starting point. The second formula follows by applying the scalar precision with diagonal $(1+t_j^2)/[s_j(1-t_j^2)]$ and nearest off-diagonals $-t_j/[s_j(1-t_j^2)]$, with the same twisted continuation. On the line this gives the unit delta. The periodization imposes the required boundary condition. Each mode has $\sum_k s_j t_j^{|k|}=1$, whence $\|C_g\|\le1$.

Use independent Haar $O_i\in\mathcal G$ on the time vertices and set $D_i=O_i^t[I-(I+\eta H)^{-1}]O_i$, $D$ block diagonal in time. Gaussian integration gives
$$
 Z_N(\eta)/\Lambda^N
 =\det(I+\eta H)^{-N/2}\int Q_N(g)\, E_O
 \exp\left\{\sum_{n\ge1}\operatorname{Tr}[(C_gD)^n]/(2n)\right\} dg.   \tag{12}
$$
For $|\eta|h$ small the convergent series gives the complex continuation, since $\|C_gD\|<1$. The key length estimate, for $0<\delta\le 1/2$ and $a=(1-\delta)\rho/2$, is
$$
             \sup_j\sum_k e^{a|k|}s_j t_j^{|k|}\le C/\delta .       \tag{13}
$$
Indeed $t_j\le e^{-\rho/2}$ and $1-t_j^\delta\ge\delta(1-t_j)$. Modes at zero are included.

**Closed walks and intersections.** Expand each trace in (12) into based time walks $\alpha$ of $n$ steps with integer increments $k_i$ from (11), closing modulo $N$. Put $|\alpha|=\sum |k_i|$, let $S_\alpha$ be the visited time residues, and include $1/(2n)$ in the walk function $U_\alpha(O)$. For $\delta\ge C_*|\eta|h$ with a sufficiently large $C_*$, uniformly in $g$,
$$
 \sup_x\sum_{\alpha:x\in S_\alpha}
 e^{a|\alpha|+|S_\alpha|}\|U_\alpha\|_\infty\le 1/8 .             \tag{14}
$$
To verify, diagonalize $I-(I+\eta H)^{-1}$ in the real eigenvectors of $H$. The eigenvalues have sum of moduli at most $2|\eta|h$. Each contraction of two eigenvectors $v,v'$ along an increment is bounded by $\sum_j |v_j||v'_j|s_j t_j^{|k|}$, uniformly in both rotations, using lengths of the colour triples. Its weighted sum is $\le C/\delta$ by (13) and Cauchy. Mark one of at most $n$ positions at $x$ and drop closure after taking these bounds. The result is at most $\frac12\sum_{n\ge1}(Ce|\eta|h/\delta)^n$. This proves (14) also on the infinite line with ordinary closed walks.

For clarity, expand the logarithm of the orientation expectation in joint cumulants. Use the tree bound of [Valentin Féray, Pierre-Loïc Méliot and Ashkan Nikeghbali, §§9.3.3, 9.4, (43),(46),(47)](https://arxiv.org/pdf/1304.2934#page=75). The dependency graph of a list of $m$ walk functions joins overlapping sets $S_\alpha$, including repetitions, because the $O_i$ are independent. The joint cumulant is bounded by $2^{m-1}$ times the number of its spanning trees times the product of the sup norms. Here is the argument also for complex variables. In the moment-cumulant formula refine each partition block into graph components, using independence. The coefficient of a fixed connected-block refinement is the linear coefficient of the chromatic polynomial of its contracted graph (drop intra-block edges and retain parallel interblock edges), since a coarsening groups blocks into independent sets and the linear coefficient of the falling factorial of order $b$ is $(-1)^{b-1}(b-1)!$. Its modulus is bounded by the spanning-tree count by deletion-contraction, allowing parallel edges and zero polynomial for loops. Bound each connected-block indicator by its own spanning-tree count. Summing the product of internal and contracted tree counts gives the two-coloured spanning trees of the original graph, by colouring the internal edges.

In the tree sum with weights $b_\alpha=e^{a|\alpha|}\|U_\alpha\|_\infty$, fix the first walk's starting time. Replacing $1/m!$ by $1/(m-1)!$ only enlarges the bound. The rooted labelled tree sum at a prescribed root walk is bounded by iteration from zero of
$$
  T_\alpha=b_\alpha\exp\{2\sum_{\gamma:S_\gamma\cap S_\alpha\ne\varnothing} T_\gamma\}.
$$
Expanding the exponential distributes the other labels among unordered child subtrees and pays two per edge. By (14) each iterate is bounded by $b_\alpha e^{|S_\alpha|}$. Hence the anchored weighted cumulant sum is absolutely bounded on the line and on every circle. The strict margin allows a scalar multiplier of modulus slightly greater than one on all $U_\alpha$. This proves that the logarithm series, initially near multiplier zero, exponentiates to the expectation at one. It also justifies all regroupings below.

**Winding and projection.** Let $p(\eta)$ be the line cumulant sum anchored by the start of the first walk at zero, including its original $1/m!$, minus $\tfrac12\log\det(I+\eta H)$. At fixed twist compare the circular logarithm in (12) after including its determinant factor to $Np(\eta)$. For a connected tuple count total length with multiplicity over all traversed unit bonds. Those of length $\ge2N$ in either expansion cost at most $CN e^{-2aN}$ by (14) and its tree bound. Each integer displacement traverses its straight interval, even though only its endpoints enter the dependency graph.

A shorter tuple with an unused cut between consecutive time vertices lifts across the complement to a unique line tuple once the first starting point is fixed. It has no twist dependence, by moving the twist to that cut. Conversely the connected union of closed line walks has span at most half their total length, hence less than $N$. Its projection preserves every coincidence and has such a cut. Moving the twist is permitted by separate changes of frame at time vertices with powers of $g$, absorbed into the independent Haar $O_i$. Each covariance factor commutes with these rotations. This is valid in every moment of the cumulant. Thus the unused-cut terms exactly match the corresponding line terms.

Every other shorter circular tuple crosses all $N$ cuts and crosses at least one exactly once. Move the twist to the first such cut chosen by the tuple alone. Its cumulant is linear in one matrix $g_j$ or $g_j^{-1}$, since precisely one covariance factor traverses that cut once. Its Haar average is zero. All such terms in the fixed-twist logarithm together cost $\le CN e^{-aN}$. Also $\log Q_N(g)=\sum_{j,m\ge1}t_j^{mN}\operatorname{tr}(g_j^m)/m$. The $m=1$ terms have zero average and total modulus $\le CL^3e^{-\rho N/2}$, and the rest cost $CL^3 e^{-\rho N}$ for large $N/L$. Exponentiate before taking the final Haar average. The zero-mean terms contribute only at quadratic order in the error, using $|e^v-1-v|\le |v|^2e^{|v|}$. For $N\ge CL\log(2L)$ this gives
$$
 \log(Z_N(\eta)/\Lambda^N)=Np(\eta)+\zeta_N(\eta),\qquad
 |\zeta_N(\eta)|\le C(N+L^3)^2 e^{-2aN}.                         \tag{15}
$$
For complex parameters the last logarithm uses the branch near one after removing $\exp(Np)$.

At $\eta=1$ and $h>0$ take $\delta=C_*h$ with $C_0$ large enough. In (15) the extensive term identifies the logarithm of the projected top relative to $\Lambda$ by the large-$N$ trace limit. The remainder bounds $\log(1+(\Lambda_1^{\rm G}/\Lambda_0^{\rm G})^N)$ from above by positivity. Letting $N$ grow gives Gaussian log gap at least $(1-C_*h)\rho$. For $h=0$ the product calculation is exact. Transfer to the Wilson kernel by the same min-max comparison as in §1. This proves (1a).

Finally take $\delta=1/2$ and $|\eta|\le c/h$, choosing $C_0$ large so this disk contains radius two. The first derivative at zero in the determinant and all walk traces vanishes because $H$ is off diagonal and $C_g$ preserves the two cubes. Hence $\zeta_N'(0)=0$. Cauchy in (15) gives $|\zeta_N(1)-\zeta_N(0)|\le C h^2 (N+L^3)^2 e^{-\rho N/2}$. The difference at $\eta=0$ subtracts exactly the two singles after doubling the period. Sum (4) squared and absorb polynomial factors in $B,L$ to get (10)'s first part. For the second, interpolate linearly from each Gaussian kernel to the corresponding weighted Wilson kernel on its joint comparison space. By IN111i (10) and §1 the operator difference costs $C\beta^{-1/45}$ times the Gaussian top, with both Hilbert–Schmidt norms at most $e^{CL^3}$. The resolvent argument of §3 applies on the complex interpolation disk of radius $c\beta^{1/45}/L^2$ about zero, still with Hilbert–Schmidt norm $\le e^{CL^3}$ since the relative pointwise error bounds its Hilbert–Schmidt norm by $C\beta^{-1/45}e^{CL^3}$ and the tail is freely small. Cauchy at parameter one and absorption of $L^2$ give the remaining estimate.

## 5. A smaller Wilson remainder by conditioning before taking norms

For $d\ge D_0$ and $B\ge C L^4$ one has on the actual row
$$
 |f(r)|\le e^{-cB/L}\big[d^{-4}\log^6(2d)+
                              \beta^{-1/4}\log^6(2\beta)\big].   \tag{16}
$$
Thus $\sum_{r\in J}|f(r)|\le e^{-c'B/L}$ for arbitrary lists of distinct destinations of size at most $\beta^{1/4}\log^{-6}(2\beta)e^{cB/(2L)}$. The first term in (16) is summable in three dimensions. The second remains a plateau.

Put $R=\lfloor\min(d/10,\beta^{1/16})\rfloor$, $u=K(L^3+\log(2R))$, $\lambda=\sqrt\beta$, with $K$ a sufficiently large fixed constant. Use two disjoint patches of radius $R$ about the cube corners, with all tangential boundary links fixed. They are separated by more than an edge. Their interiors are independent conditional on the common exterior $\mathcal E$. In what follows constants in probability exponents can be made large by choosing $K$ first. For bounded $R$ use (2) and increase the period threshold or decrease $c$. We have $R^8\le\lambda$ and $L\le R$.

**A central tree and conditional chart.** In one patch use IN111i §§2–3 with a boundary tree and an interior forest also containing a prescribed coordinate spanning tree of the central cube. All tree paths to a common root can consist of a bounded number of straight segments of length $O(R)$. Indeed tree the bottom face by ordered coordinates. Attach side columns vertically, then attach the top face interior along parallel lines to one side. Attach interior columns to the bottom. For columns passing through the central cube retain the direct lower part up to just below that cube, join the cube tree at its lower corner only to the column below it, and attach the upper parts to the cube. This is still a forest relative to the surface. Each link loop consequently has an additive filling $b_e$ of norm $\le CR$ and area $\le CR^2$ by sorting the bounded list of segments, one rectangle per interchange. The same rectangles give the nonlinear chord bound by conjugating each plaquette. In tree frames $X_e=\langle b_e,dX\rangle$ by additive Stokes since every tree value is zero. In these gauges the true central link logs are determined by the central additive curls $Y$ alone, since their tree values vanish.

Let $F=dX$ be the additive curls of the scaled principal link logs and $P_f,P_0$ as in IN111i (4). With failure probability at most $e^{-cu}$ we have
$$
 |F|\le CR^{3/2}\sqrt u,\quad
 \max_e\big\{|X_e|,\ |\langle b_e,(P_f-P_0)F\rangle|\big\}\le CR^{3/2}u,
 \quad
 \max_{p\text{ central}}|[(P_f-P_0)F]_p|\le Cu/R .               \tag{17}
$$
Here and below $|F|$ is the Euclidean norm of the full list. Indeed all scaled plaquette chords are at most $C\sqrt u$ with the asserted tail by OA64. Initially $\max|X_e|\le C R^2\sqrt u$ and the face error against the scaled imaginary chord is $O(R^4u/\lambda)$. This gives the first bound. For each deterministic face array $b$ under consideration, IN111i (3) with odd moment order comparable to $u$, followed by its sheet summation and the path comparison in IN111i (6), gives the bound
$$
 |\langle b,F\rangle|
 \le C\big[u\sqrt R\|b\|_2+(u^2 R/\lambda+R^4u/\lambda)\|b\|_1\big]
$$
with the same failure exponent, after a union over the polynomially many tests. Explicitly, use prefixes of length $O(R)$ within each sheet. Their rotation in tree frames differs from identity by at most $CR^3\sqrt u/\lambda$ on the chord event. Apply the sheet estimate to the gauge-invariant vector length, then sum sheet second norms by Cauchy. For $b_e,(P_f-P_0)b_e$ use $\|b\|_2\le CR$, $\|b\|_1\le CR^{5/2}$. For a projected central unit face use IN111i (5) with radius $R$. This proves (17) since $u\le C_K R^3$. No power range from the final statement of IN111i is extrapolated here. The unrestricted sheet and additive arguments are used with these new chart bounds.

Except on exteriors of probability $\le e^{-c'u}$, the conditional true law gives (17) probability at least $1-e^{-c'u}$. The linear conditional Gaussian has mean $(P_f-P_0)F$ determined entirely by the exterior and covariance $P_0$ on the patch. Its mean norm is bounded by the first estimate in (17) on choosing any good true completion. Its individual link means are bounded by the second, and the link variances by $C R^2$ from the fillings. Gaussian tails and the dimension bound thus put both laws on the common chart $|F|\le CR^{3/2}\sqrt u$, $\max |X_e|\le CR^{3/2}u$ with the same probability control, enlarging the constants.

On this chart the error in the **list** of scaled chords relative to the embedded linear curls is at most $CR^{3/2}(R^{3/2}u)^2/\lambda$. Compare squared norms using the bound for $|F|$ and add the log Haar error. The two conditional log densities differ up to a constant by at most
$$
 C\left[R^6 u^{5/2}/\lambda+R^9u^4/\lambda^2+R^6u^2/\beta\right]
 \le C R^{-2}u^{5/2}.
$$
The chart is inside the principal domain for large $R$. As in IN111i §3, the two omitted probabilities fix the normalization. Use this as a small relative error only in the small-$\xi$ case below.

**Compare the two conditional feature means.** Put $\xi=L^3 u^3/R^2$. It suffices to work at $\xi$ below a small absolute constant. Otherwise (2) already gives the desired bound $C\xi^2 e^{-cB/L}$. For $P$, define the reference positive matrix $M_*$ by evaluating $F_P$ of (7) on the exponentials of the central tree section of a centered Gaussian curl $Y$ of covariance $\Sigma_P$. The same definition works independently for $Q$. On a good exterior the linear conditional central Gaussian has mean $m$ with $|m|\le C L^{3/2}u/R$, and covariance $\Sigma_0$ with $0\le\Sigma_P-\Sigma_0$, $\operatorname{tr}(\Sigma_P-\Sigma_0)\le C L^3/R^3$ by the additive proof of (4). The uniform lower bound of §1 holds for $\Sigma_0$ too, using the folded extension inside the patch.

On $|Y|\le C\sqrt u$ the covariance and squared-mean terms in the Gaussian log ratio are bounded by $C[(1+u)L^3/R^3+L^3u^2/R^2]$. The linear term $m^t\Sigma_0^{-1}Y$ has square at most $C\xi$. The matrix $F_P$ is invariant under simultaneous colour rotation, since the feature itself is a vertex-gauge average. Average the exponential over that rotation of $Y$ before estimating its integral. The linear term now vanishes to first order and the density error is $O(\xi)$. Both Gaussian tails beyond the ball cost $\le e^{-c'u}$, and the true conditional comparison on the chart costs $O(\xi)$ relatively plus the omitted masses. The bounded features have trace norm at most $e^{CL^3}$. Therefore for $M_P(\mathcal E)=E[F_P\mid\mathcal E]$ one has in quadratic forms
$$
 -C\xi M_*-\epsilon I\le M_P(\mathcal E)-M_*\le C\xi M_*+\epsilon I,
 \qquad \epsilon\le e^{CL^3-c'u}.
$$
The same integrations also give a trace-norm bound $C\xi e^{CL^3}+\epsilon$ by integrating the absolute averaged density error. Averaging over all exteriors with the exceptional bound shows $\|M_*\|\le C\Lambda_P$ by the individual top estimate. It follows on good exteriors that $\|M_P(\mathcal E)-E F_P\|\le C\xi\Lambda_P$, and similarly for $Q$. Here choose $K$ large to absorb the exceptional probabilities against all factors $e^{CL^3}$ and $R^{-4}$.

Conditional independence now gives the exact difference from the product in (7),
$$
 M(r)-(E F_P)\otimes(E F_{Q_r})=
 E[(M_P(\mathcal E)-E F_P)\otimes(M_{Q_r}(\mathcal E)-E F_{Q_r})].
$$
It costs $C\xi^2\Lambda$ in operator norm and $C\xi^2 e^{CL^3}$ in Hilbert–Schmidt norm. The product operator has defect exactly the sum of the two singles. If $L^2\xi^2$ is small, use the interpolation argument after (15) on the disk of radius $c/(L^2\xi^2)$, now about the product. Otherwise use the individual estimates. In both cases
$$
                     |f(r)|\le C L^2\xi^2 e^{-cB/L}.
$$
Absorb all fixed powers of $L$ by reducing the period exponent, and use the two possible sizes of $R$ to obtain (16).

## 6. The signed zero frequency on the actual modified row

Write $V=s^3$, $M_P=E_\mu F_P$, $X_P(x)=F_{P_x}-M_P$ for translated feature matrices, and similarly for $Q$. Use a common independent row copy, indicated by a prime, and define
$$
 A_{P,N}(x)=\frac{\operatorname{Tr}(F_{P_x}M_P^{N-1})}{\operatorname{Tr}M_P^N},
 \qquad J_P(x)=\langle X_P(x),X'_P(x)\rangle_{\rm HS}.
$$
For scalar fields on the row or the two rows put
$$
 \chi(U,W)=V^{-1}\operatorname{Cov}\Big(\sum_x U(x),\sum_y W(y)\Big),
 \qquad \chi(U)=\chi(U,U).
$$
All normalizers are for the actual Wilson row. In particular $E A_{P,N}=1$ and $E J_P=0$. With the same uniform constants as above, allowing reductions of $c$, one has
$$
 \left|\sum_r f(r)-2B\{\chi(A_{P,B},A_{Q,B})
                  -\chi(A_{P,2B},A_{Q,2B})\}\right|
 \le e^{-cB/L}\left[1+
   \min\left\{\sqrt{\chi(J_P)\chi(J_Q)},\quad
                 V\beta^{-1/2}\log^{12}(2\beta)\right\}\right].   \tag{18}
$$
The two susceptibilities on the left are subtracted **before** taking a norm. The first alternative on the right has no volume prefactor and involves a single scalar overlap per cube on two independent rows. No uniform bound on these susceptibilities is assumed or obtained.

Indeed set $\Gamma_r=E[X_P(0)\otimes X_Q(r)]$, including the overlapping positions, and $M=M_P\otimes M_Q$. For $d\ge D_0$, (7) is $M+\Gamma_r$. Let $\mathscr D(M)=2\log\operatorname{Tr}M^B-\log\operatorname{Tr}M^{2B}$. Since $\mathscr D(M)$ is the sum of the two single-cube defects, the derivative at this product in direction $\Gamma_r$ is
$$
 2B\{\operatorname{Cov}(A_{P,B}(0),A_{Q,B}(r))
        -\operatorname{Cov}(A_{P,2B}(0),A_{Q,2B}(r))\}
$$
by trace cyclicity. For any Hilbert–Schmidt unit direction the resolvent argument of §3 applies in a disk of radius $e^{-CL^3}$ about the product (its top is $\ge e^{-CL^3}$ and its relative spectral gap $\ge c/L$). Cauchy on half the disk therefore bounds the Taylor remainder by $e^{CL^3-cB/L}\|\Gamma_r\|_{\rm HS}^2$. Outside half the disk the same bound with enlarged constants follows from (2) and the derivative estimate, since $\|\Gamma_r\|_{\rm HS}\ge e^{-C'L^3}$. For $d<D_0$ use just the derivative bound and $\|\Gamma_r\|_{\rm HS}\le e^{CL^3}$, paying $O(L^3)$ positions. These polynomial and exponential side costs fit the period threshold. Summing the linear term gives the claimed signed difference by translation invariance.

For the first remainder estimate use the identity
$$
 \sum_r\|\Gamma_r\|_{\rm HS}^2
   =\sum_r E[J_P(0)J_Q(r)]=\chi(J_P,J_Q)
   \le\sqrt{\chi(J_P)\chi(J_Q)} .
$$
The middle contraction uses independence of the two copies, keeping the common spatial law within each. Alternatively §5 gives $\|\Gamma_r\|_{\rm HS}\le C\xi^2e^{CL^3}$ for every retained displacement, using the trivial bound also when $\xi$ is large. Squaring, summing the $d^{-8}\log^{12}(2d)$ tail and absorbing side powers gives the second option in (18).

The signed susceptibility difference has its own pointwise late rate. Indeed set $\widehat A_P=e^{c_1 B/L}(A_{P,B}-A_{P,2B})$ for a small absolute $c_1>0$. The spectral decomposition of $M_P$ gives $\|\widehat A_P\|_\infty\le e^{CL^3}$, since the excited terms in the numerator are bounded by $\|F_P\|_1\Lambda_{P,\mathrm{Wilson}}^{B-1}e^{-c(B-1)/L}$ and the normalized excited trace by CT111i (9). Here $\Lambda_{P,\mathrm{Wilson}}=\|M_P\|$. The difference on the left of (18) inside braces is exactly
$$
 e^{-c_1B/L}\{\chi(\widehat A_P,A_{Q,B})
                    +\chi(A_{P,2B},\widehat A_Q)\}.
$$
Thus the open test is on bounded one-row signals and a two-row overlap. The small pointwise difference does not justify summing a displacement-independent error over an infinite list.

**Controls.** Independent row marginals make the full defect zero even with nonzero singles. A constant on all retained displacements is exactly integrated by (3) and has volume-size sum, showing why sparse cardinality is insufficient. Omitting $\Delta_3^4$ in the first-norm test (2) leaves a factor $s$ for $\mathbf1_{r_1=r_2=0}$, although its Fourier transform vanishes when $k_3\ne 0$. In (5), setting $u=0$ gives the norm of multiplication on a normalized Gaussian rank-one range, exactly $e^{b^2}$. If the separate projections in (6) are removed the first variation between the two degree-one marginal modes is nonzero already for a correlated scalar Gaussian.

Search record. Live branch followup files CT111i, IN111i, ST111i, PW111i, VS111i, RM111i, RC103i, DP103i, AR106, DA114i, PC114i and handoffs, main code search “susceptibility pressure Wilson” (no match), open PR search “Yang Mills”. Searches for 3D Wilson weak-coupling correlations, SU(2) Ginibre bounds and reflection positivity did not yield a load-bearing arbitrary-coupling estimate. Benjamin Lees and Lorenzo Taggi's site-monotonicity work was a contextual result. No spin-model inequality was imported. The tensor estimate uses Uffe Haagerup’s inequality as stated and proved by Gilles Pisier at the cited location and rederived here.


[Exact rational checks](cubes115.py) of the signed derivative and overlap contraction use a four-site control. Python 3 output was `DC115 derivative and replica identity pass 1425/1024 copy reuse gives 6025/1024`. No estimate for the unsummed Wilson susceptibility or check of the full analytic argument follows from this test.

# SW132i. A small-coupling switch bound and a maximal full-row signal

21 December 2026 UTC. OpenAI Codex, switch probe and lead. Working proof at f5936d8 using [RMJ131](remote131.md), [JN131](join131.md) and [TH131](thermal131.md). For one-link estimates compare [OF55 §3](outside55.md) and [SC102](strong102.md). Independent verification open.

**Partial result.** For the prescribed pure isotropic Wilson SU(2) experiment, $b=2n$, each even $n\ge4$, and each fixed
$$
 0<\beta<1/(3\sqrt3),\quad
 \frac{\beta}{\sqrt3}(6+\cosh a+2\cosh(a/2))=1,\quad a>0,
$$
the argument below gives $T_R\le C_\beta n^6 e^{-2an}$ for every $R\ge n$ and hence the same upper on $T$. Constants absorb fixed offsets and depend only on $\beta$. Thus it suffices for $g/m\le a$ on this domain. Neither the general fixed-coupling statement nor a large-coupling physical rate follows.

## Two costs of a direct comparison

A direct comparison of the changed distant plaquettes against the support of $J$ pays only the distance $n/2+O(1)$, even before charging their number. At finite spatial width a stronger route conditions on both endpoint rows of the complementary arc. The full swap changes their pairing. The product of two endpoint kernels would have an extensive likelihood cost even for small errors per link if the width were sent to infinity directly. A local **relative** comparison to a width of order $n$ below handles this issue before the cap limit.

There is a genuine obstruction to the one-link absolute comparison at large coupling. On any fully interior link let the six staple quaternions be three $+1$ and three $-1$. This assignment is realized by taking all surrounding links equal to $1$ except the three corresponding opposite parallel links, set to $-1$. Use an ordinary region away from the temporal joins. Each of the eighteen other links in those faces appears exactly once there. Perturbing any one along a unit tangent to its sphere moves the conditional field at speed $\beta$ from zero. The derivative of the mean quaternion at zero field is $I/4$ by Haar symmetry. Testing its corresponding real component of Lipschitz constant one, a uniform matrix of **separate** absolute Lipschitz influences must have each such entry at least $\beta/4$. The uniform bulk row sum is thus at least $9\beta/2$. Even arbitrary positive weights cannot give a contraction bounded away from one uniformly in all sizes for $\beta\ge 2/9$. Restrict to the symmetric face adjacency on a large interior box and test its Rayleigh quotient on constants, losing only a vanishing boundary fraction. Domination by any such nonnegative matrix bounds its spectral radius from below by that quotient. This finite configuration obstructs the comparison. The scalar law can still obey the target.

## Single-link bound

Represent links by unit quaternions, with geodesic distance and normalized sphere area. Each fixed-neighbor law is $\mu_h(dx)\propto e^{h\cdot x}dx$, $r=|h|\le6\beta$. In the two interpolations a face has its indicated weight, and a terminal edge occurs once per assignment across both sheets. Every edge has total weighted incidence at most six, including both spatial halves, with four distinct links per face. No gauge fixing or removal of time links is used.

For $r^2\le4/3$ one has
$$
 3\operatorname{Var}_{\mu_h} f\le E_{\mu_h}|\nabla f|^2.
$$
Here are details of the harmonic estimate. Write $h\cdot x=rt$ with $t=x_1$ after rotation. Take $u=(f-c)e^{rt/2}$ with $c$ chosen so $u$ has zero Haar mean. Integration by parts gives
$$
 \int e^{rt}|\nabla f|^2=\int \big(|\nabla u|^2 + [r^2(1-t^2)/4-3rt/2]u^2\big).
$$
Decompose $u=v+q+w$ into degree one, odd degrees at least three and even degrees at least two. Write $D=r\|v\|_2$, $Q=\|q\|_2$, $W=\|w\|_2$. The sphere Laplacian has eigenvalue $-k(k+2)$ on restrictions of homogeneous harmonic polynomials of degree $k$, by radial separation. These span densely by decomposing polynomials into harmonics times powers of $|x|^2$ and polynomial approximation. For unit $v$ the following bounds hold, with $P_j$ projecting onto degree $j$,
$$
 \|tv\|_2^2\le1/2,\qquad \|(1-P_0)tv\|_2\le 1/2,\qquad
 \|(1-P_1)t^2v\|_2\le1/4.
$$
Indeed use $v=2x_1,2x_2$ separately, since axial and transverse pieces are orthogonal in each expression. Haar moments of $t^2,t^4,t^6$ are $1/4,1/8,5/64$ by the density proportional to $\sqrt{1-t^2}$, and $E(x_2^2\mid t)=(1-t^2)/3$. The three squared norms for the axial choice are $1/2,1/4,1/16$ and for the transverse choice $1/6,1/6,5/144$. Hence the last energy integral less $3\|u\|_2^2$ is bounded below by
$$
 \begin{split}
 D^2/8+12Q^2+5W^2-rDQ/8-3DW/2-3rQW
 &= (D-rQ/2-6W)^2/8 \\
 &\quad +(12-r^2/32)Q^2+W^2/2-15rQW/4\ge0 .
 \end{split}
$$
The last determinant is $6-113r^2/32>0$. This proves the variance estimate for smooth $f$, sufficient throughout by differentiation of finite smooth kernels.

Also $\operatorname{Cov}_{\mu_h}(x)\preceq I/4$ by OF55 §3. Explicitly $m=E t$ obeys $m'=1-3m/r-m^2$ by polar integration. The transverse variance $p=m/r$ starts at $1/4-r^2/96+O(r^4)$ and decreases, since $rp'=1-4p-r^2p^2$ implies $p''=-2p^2$ at any stationary point with $r>0$. The axial variance is $m'=p+rp'\le p$. Thus differentiating a conditional expectation along a field segment and using Cauchy gives
$$
 |E_h f-E_{h'}f|\le \operatorname{Lip}(f)|h-h'|/(2\sqrt3).
$$
A changed neighbor moves the field by at most $\beta$ times its geodesic displacement per unit shared face, by invariance of quaternion length under multiplication and inversion. This yields the nonnegative symmetric matrix $M_{ij}=\beta/(2\sqrt3)$ times total weighted shared faces for distinct links and zero on the diagonal. Its row sums are at most $3\sqrt3\beta<1$.

## Propagation and relative densities

For a finite free set $I$ and varying prescribed boundary links $B$, hold any other prescribed links fixed. The change of the expectation of a common smooth function $f$ on $I$ is at most
$$
 \pi\, d(f)^T(1-M_{II})^{-1}M_{IB}\mathbf1,
$$
where $d_i$ is the coordinate Lipschitz constant. Indeed for the uniform single-site update $P$ on $I$ leaving its Gibbs measure invariant,
$d(Pf)\le[(1-1/|I|)1_{\rm id}+M_{II}^T/|I|]d(f)$.
At a fixed argument two updates differing on $B$ differ by at most $\pi d(f)^TM_{IB}\mathbf1/|I|$. Iterate the two expectation differences, using the first update on the common test, and sum the geometric series. The terminal oscillation tends to zero by strict contraction of the sum of coordinate slopes. The empty interior is immediate.

In either the ordinary time direction on an open time arc or the $x$ direction in both sewn geometries, measure position $s$ at a link midpoint. On $e^{\pm as}$ the bulk multiplier for links transverse to the direction is $\beta(6+\cosh a+2\cosh(a/2))/\sqrt3=1$. Links parallel to it have multiplier $\beta(3+6\cosh(a/2))/\sqrt3\le1$. Indeed a transverse link has twelve same-position neighbors, one at each unit displacement and two at each half displacement. A parallel link has six same-position neighbors and six at each half displacement. Missing faces only reduce this, and sheet changes with weighted half faces preserve the spatial counts. Thus a boundary plane at $s_0$ on one end contributes at most $e^{-a|s-s_0|}$ to the displayed inverse applied to the boundary source, by positivity of the inverse and comparison to that exponential. Sum both exponentials for two ends.

For pinned links $A$ at least $k\ge2$ steps from varying end planes $B$, compare the two log weights after integrating the remaining links. Their difference has oscillation at most $C_\beta |A|e^{-a(k-1)}$ as $A$ varies. To see this change one prescribed link at a time along a geodesic of length at most $\pi$. The derivative of each log weight is the conditional expectation of minus the corresponding action derivative. This is the same local test in both laws, supported within one step of the link and of summed slopes at most $C\beta$ by the face product formula. The propagation estimate applies with the other pinned links fixed, including the current value of the moving link. Integrate and telescope. For normalized densities the absolute log ratio is bounded by that oscillation since the ratio averages to one.

## Application to the two marginal laws

Let $A$ contain all links used by $J$ on the closing step, with midpoints in $[0,c]$. These include the necessary time links, and $|A|\le C b^2$. Compare an original free cap $R\ge n$ to cap $n$ in **each** experiment separately at fixed interpolation. Condition on all plane-tangential links at $x=-n,c+n$, including time links. The conditional law of the inside given those links is the same in both cap sizes, since every crossing face beyond those planes uses only exterior and prescribed links. The preceding comparison for any pair of end data therefore bounds the log ratio of normalized $A$ marginals by $C_\beta b^2 e^{-a(n-1)}$, also for arbitrary mixtures of the end data.

At cap $n$, retain the spatial rows $X,Z$ at $0,n-1$ on both replicas and the time links starting at $n-1$. The closing step contributes the same unintegrated factor in both laws, including the two assignments in the terminal spatial half. The remaining factor is $G(X,Z)=(K^{n-1})^{\otimes 2}(X,Z)$ or $G(X,\sigma Z)$, with ordinary gauge-projected one-step **time** kernel $K$ and sheet exchange $\sigma$. This follows by relabelling the sheets on the complementary arc from the remote join to its end, carrying each intermediate time link by its starting sheet. Each ordinary factor contains both spatial half weights. Endpoint variables in the closing step keep their original labels. No extra Gauss constraint is imposed on a cut.

Apply the log oscillation estimate in time to that arc, varying $X$ and prescribing $Z$ versus $\sigma Z$. At identical sheets of $X$ the ratio is exactly one. There are $O(n b^2)$ links in $X$, so
$$
 |\log(G(X,\sigma Z)/G(X,Z))|\le C_\beta n b^2 e^{-a(n-2)}.
$$
Normalizing the two densities separately costs a factor two in this log bound. Projection to $A$ and to $Y=J/b^2$ preserves a uniform likelihood ratio bound. Chaining the two cap comparisons gives $|\log(dP_\alpha/dQ_\alpha)|\le C_\beta n^3e^{-an}$ uniformly for every $R\ge n$. The inner discrimination integrates $\tanh^2(\frac12\log(dP_\alpha/dQ_\alpha))$ against $P_\alpha+Q_\alpha$, of mass two. Square the bound and integrate both changes. The limit inferior in $R$ is taken at each fixed $n$ before any late-period limit.

For the sign, $\partial_\alpha\log Z=-EJ$ and the reflected, sheet-relabelled law maps $Q_\alpha$ to the law of $-Y$ under $P_{1-\alpha}$ for the corresponding normalized integrals. Hence the signed half difference integrates to the negative normalized log partition ratio in RMJ131. Moving the interface right grows the $2n$ region and shrinks two $n$ regions, giving $2F_n-F_{2n}$ with this minus sign after summing and taking the cap limit. The discrimination itself is insensitive to that sign. Replacing the central law by the full cap law before the volume bound would retain a factor of $R$ in the last log estimate.

No toy system is used to infer a Wilson failure. All finite tests here are algebraic. The range $1/(3\sqrt3)\le\beta<2/9$ exceeds the proved comparison. At $\beta\ge2/9$ the uniform separate-influence mechanism is obstructed. A large-coupling bound must exploit more than that absolute one-link matrix.

## Second mechanism, failure of enlarging the observation at arbitrary coupling

There is a stronger obstruction than the factor $R$ in the endpoint comparison. At any fixed $0<\beta<\infty$, even $n\ge4$, $b=2n$, either of the two changes and any fixed interpolation, observe only the full spatial row at time zero on both sheets. Its triangular discrimination tends to **two** as $R\to\infty$. The same holds for observing the two endpoint rows of the complementary arc. Consequently enlarging the scalar observation by either record gives limiting integrated discrimination four by data processing. The scalar itself also uses closing time links. This uses the actual Wilson experiment.

**An opposite-row signal.** First take an ordinary $2n$ time circle with free spatial $x$ ends of any length and the stated periodic spectators. Write $K$ for its time transfer, $X_i$ for a spatial row at time $i$, $f$ for half the real trace of one transverse spatial plaquette based at a chosen $x$, and $C(j)=\operatorname{Cov}(f(X_0),f(X_j))$. For a constant $d_\beta>0$ independent of sizes,
$$
 C(2)\ge d_\beta,\qquad C(n)\ge d_\beta^{n/2}.
$$
To see the first inequality, reflect in time through rows $Y=X_0$ and $Z=X_n$. Given these rows the two halves are independent with equal laws after reflection. Hence $C(2)=\operatorname{Var}(E[f(X_1)\mid Y,Z])$ by the two observations at $1,-1$.

Hold all of $Z$ fixed and fix $Y$ off the four plaquette links. Call the remaining four variables $y$ and their counterparts on $X_1$ $u$. Put $D$ equal to the spatial half weight and normalize the one-edge kernel $k$ proportional to $\exp(\beta\operatorname{ReTr}(uv^{-1})/2)$ to unit Haar integral. The conditional mean $g(y)$ just displayed is
$$
 g(y)=\frac{\int f(u) A(u)\prod_{e=1}^4 k(u_e,y_e)\,du}{B(y)},\qquad
 B(y)=\int A(u)\prod_{e=1}^4 k(u_e,y_e)\,du .
$$
In fact $X_1$ has conditional weights $K(Y,X_1)K^{n-1}(X_1,Z)$. The initial gauge average in $K$ may be integrated by changing the $X_1$ variables at the vertices. Both $f$ and $D(X_1)K^{n-1}(X_1,Z)$ are invariant under those changes. The first half factor $D(Y)$ cancels from the conditional mean. Integrate $X_1$ off the four links with the remaining one-link kernels and the latter endpoint factor, and normalize the resulting $A$ to unit integral. This removes no gauge projection from the original experiment.

Uniformly $e^{-C\beta}\le A,B\le e^{C\beta}$. Indeed varying four endpoint links of a positive power of $K$ changes only a bounded number of plaquette factors in its first step pointwise in all integrated variables. The same comparison applies to each $D$ and to positive integrals. The actual conditional law of $y$ is proportional to $K^n(Y,Z)^2$ against Haar, so its density relative to $B(y)dy$ is at least $e^{-C\beta}$ by this same argument.

Under the auxiliary normalized joint density $A(u)\prod k(u_e,y_e)$ the mean of $f(y)$ given $u$ is $c_1^4 f(u)$, since each one-link convolution has fundamental eigenvalue $c_1=\int (\operatorname{ReTr}v/2) k(v,1)\,dv>0$ by pairing $v$ with $-v$. This holds for the inverse links too. Thus
$$
 \operatorname{Cov}_{B}(g(y),f(y))=c_1^4\operatorname{Var}_A f(u)\ge c_1^4 e^{-C\beta}/4.
$$
The last bound uses Haar plaquette variance $1/4$. Since $|f|\le1$, Cauchy and the density comparison give $\operatorname{Var}(g(y)\mid Y_{\rm off}, Z)\ge d_\beta>0$ under the actual law. Averaging proves the first inequality.

For the second, $C(j)$ equals the normalized trace of $M K^j M K^{2n-j}$ with $M$ multiplication by $f-E f$. In a spectral basis of the positive transfer the coefficients are absolute squares. Thus the sequence is log convex by Cauchy, including the endpoint $j=0$ with identity there. In particular $C(2)\le C(0)^{1-2/n} C(n)^{2/n}$, and $C(0)\le1$. All bounds persist in the infinite $x$ bulk law at fixed $n,b$ by the positive simple leading eigenvector of the transfer in $x$.

**Distinguishing the two normalized laws.** In the right cap away from the interface, the ordinary law has two independent $n$ circles in its bulk limit. The starred law has a single $2n$ circle because only the remote join switches the sheets there. The two time-zero plaquettes on the two sheets therefore have bulk covariance zero and at least $d_\beta^{n/2}$ respectively. Use the empirical covariance along $x$ of the same two transverse plaquettes, averaging in the middle third of the right cap. For each of the three bounded observables $f_1,f_2,f_1 f_2$, the average tends in probability to its indicated bulk mean. Indeed the right-cap transfer in $x$ is $K_n^{\otimes2}$ or $K_{2n}$ in TH131 notation after relabelling. Its normalized powers differ from the top projection in operator norm by $O(\theta^j)$ for some $\theta<1$ at these fixed parameters. The left cap, normalized by its own top power, supplies a bounded vector converging through the fixed interface integral to one of strictly positive top overlap. The free right vector has positive overlap too. A single insertion at distance $\ell$ from both ends thus has mean error $O(\theta^\ell)$, and two separated by $j$ have covariance $O(\theta^j+\theta^\ell)$ by inserting the middle projection. Sum these bounds for the stated averages. This argument divides by the cap partition of each experiment separately.

The test at threshold $d_\beta^{n/2}/2$ has both errors tending to zero. Total variation therefore tends to one, and the triangular discrimination is between twice its square and two by Cauchy. Bounded convergence gives the assertion after interpolation. The observation window grows with $R$ before $n$ is increased. This mechanism supplies no lower on an observation confined to the interface, and in particular coexists with the small-coupling scalar upper proved above.

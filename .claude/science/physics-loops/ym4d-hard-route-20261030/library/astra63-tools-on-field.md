*Row 2753, state after its first session, 29 December 2026, 15:30 UTC. gpt-6.3-astra max. Written by the author, NOT CHECKED by another model, Lean draft not run. The job goes on; the final file will replace this one.*

# What survives integration over the links?

**Expert prompt for David Brydges** (my reconstruction, not a quotation)

> Start with exact conditional integration on a gauge-invariant block and keep the boundary dependence. Find a loss or gain you can sum over scales in the actual Wilson measure. A finite-size test leaves the first bound unpaid, a bare expansion loses control at crossover, and a comparison of two copies can miss the field's curvature. Prove an inequality uniform in volume, exhibit what it does under iteration, and test its sharpest step on a gapless field.

## Current summary

**ARGUED.** Keep the Jaffe–Witten problem, including its axiomatic and short-distance requirements. The ambiguity is in the intermediate aim. An order-one bare coefficient in an isotropic lattice, an order-one coefficient on a wall in a refined lattice and an order-one renormalized coupling in the bulk are three different questions. I obtain unconditional results for the first two. The third remains open. No money, account or owner action was needed.

**PROVED on paper, ordinary field.** On the four-dimensional Wilson SU(2) torus with all periods at least four, $0\le\beta\le17/20$, the absolute normalized expected trace of an ordinary rectangle of area $dt$ is at most $\exp(-dt/40000)$, (25), with $d$ no more than half its period and $t$ below its period. The proof also gives exponential suppression of a winding electric sector (17) and a length tail for individual loops of the full transfer through a specified bond (§6.1). The latter estimates include time periods $\ge2000$ of either parity and the infinite-time limit. Spatial couplings up to $5/4$ are allowed with the stated time-like coupling. The small positive numerical margin is specific to the estimates, not a proposed phase boundary.

**Mechanism.** The partition ratio for weakening any collection of time-like faces is at most the independent one-face ratio (2), at every coupling. Opening a spin line at a wall changes the radii at the visited sites, leaving just such a weakened Wilson integral. Its colours become a positive operator after rearranging indices. In the product of two different words a link used once supplies a quantitative loss on alternating time slices. Equations (10) and (13) pay for retracing and for common segments separately.

**PROVED on paper, arbitrary bulk coupling.** One wall at strength $b\le4/5$ suppresses winding in the actual exterior (19). At any wall strength a multiscale gauge estimate (20) bounds the error in using flat spin free energies, (23), and gives an integrated bound on the absolute change in a plaquette when the period doubles, (24). For $0\le b\le b_0<2/3$ the full neutral-sensitive pressure satisfies
\[
 0\le p_L(b)\le C_{b_0} M b^4[(1+\beta)^{-2}+e^{-c_{b_0}N}],
\]
where $M$ counts the spatial bonds and $N$ is the shortest spatial period. This is (26), obtained by removing the two single-boundary contributions before estimating the remaining interaction. The projection used there really loses order $M b^4/(1+\beta)^2$ even at infinite separation. Every deterministic replacement and even a positive list of subexponential size at the rate in (30) has an extensive cost at fixed couplings.

**FAILED / open.** There is no proof of the Yang–Mills gap here. The walk prices fail at isotropic $\beta=1$, and the volume factor in (26) defeats its use at fixed physical size. The first loss for that projection is now proved sharp in its power of $\beta$. A fluctuating boundary law is the next route (§12). The analytic work is a written proof, with no second reader. The finite arithmetic Lean draft has not been run.

## 1. The slice calculation

**ARGUED, choice of attack.** The record distinguishes the open wall (2669 §4.6), a full layer with arbitrary spatial background (834 §3), and the product of conditional norms without the denominators (1984 §2). The last still throws out the relative phases of different spatial paths. I keep the charged transfer operator. The prices below apply for arbitrary finite nonnegative coupling, including the middle of the range. Whether they sum will be a separate issue. The earlier charged result at $2/3$ and the different strong expansion endpoint in the yardstick of record/FINISH.md are context only.

**PROVED, notation and normalization.** Use SU(2) as unit quaternions with unit Haar mass. Space is a finite three-dimensional rectangular torus (periods at least 3), or an open rectangular grid. Write $A,B$ for spatial connections and $D(A)=\exp[(\beta/2)\sum_{p\text{ spatial}}\operatorname{Re}A_p]$. A wall joining them consists of independent Haar variables $u_v$ before weighting, one per site. Write
\[
 K_b(A,B)=D(A)D(B)\int\exp\Big(\sum_{e=vw} b_e\,u_v\cdot A_e u_w B_e^{-1}\Big)\,du,
 \qquad T=K_\beta .
\]
The subscript $\beta$ means all $b_e=\beta$. The dot is the ordinary real four-dimensional scalar product. These are the actual mixed plaquettes, by cyclicity of the real part. The time-periodic integral is $\operatorname{Tr} T^L$ for period $L\ge3$. Overall plaquette constants cancel. All the kernels used below are bounded on compact spaces.

Put $z(b)=\int e^{b\operatorname{Re}u}du$. For $0\le b_e\le\beta$ there is an **operator** inequality
\[
 0\le K_b\le\left[\prod_e z(b_e)/z(\beta)\right] T. \tag{1}
\]
It does not state a pointwise bound. Indeed between the two multipliers $D$ the wall is the product of the central link convolutions followed by orthogonal gauge averaging. The convolutions commute with the averaging by left and right invariance. On the degree $l$ spherical harmonics of the unit three-sphere, convolution divided by $z$ has eigenvalue $I_{l+1}(b)/I_1(b)$. Here is a derivation. Integrating a homogeneous harmonic polynomial of degree $l$ against the exponential, pair indices in the sphere moments. The coefficient of each pairing of $2j$ coordinates is $1/[4\cdot6\cdots(2j+2)]$, by rotational symmetry and contraction of one pair (or the moments of a standard Gaussian divided by the radial moment). Internal traces vanish, so all $l$ indices pair to the source. The remaining $2k$ source indices pair among themselves. The multiplier is
$\sum_{k\ge0}(b/2)^{l+2k}/[k!(l+k+1)!]=2I_{l+1}(b)/b$, defining the Bessel functions by this series. Harmonics suffice since repeated subtraction of traces decomposes polynomials on the sphere and polynomials are dense. For $n\ge1$ the quotient $I_{n+1}/I_n$ is the mean of the first coordinate of a sphere in $\mathbb R^{2n+2}$ tilted by its exponential with slope $b$, by the same calculation with $l=1,0$. Its derivative is a variance, and the quotient is nonnegative. Multiply consecutive quotients to prove (1), with the values at zero by continuity. In particular the transfer is positive and has finite trace by summability of the harmonic expansion (polynomial multiplicities and factorial tails, on finitely many edges).

**PROVED, a repeatable estimate in the Wilson measure.** Arbitrarily weaken *only* the time-like faces, independently at every location and time. Then
\[
 \frac{Z(\{b_{te}\})}{Z(\beta)}\le
 \prod_{t,e}\frac{z(b_{te})}{z(\beta)}. \tag{2}
\]
By (1) the ordered eigenvalues satisfy the same bound by the variational principle. Apply trace Hölder with exponent $L$ to each of the $L$ factors. This keeps every spatial face, including those between changed links. It works unchanged for any common spatial multiplier $D$. For a single wall the proof needs only positivity of $T^{L-1}$. For instance the exponential moment of $\sum_p(\beta-b_p)(-\operatorname{Re}U_p)$ on this set of plaquettes is bounded by its value on independent one-plaquette variables tilted by $\beta$. No assertion of arbitrary-coupling monotonicity follows by differentiating at a modified background.

## 2. A walk whose residual integral is still Wilson's

**PROVED.** Instead of a signed vacuum loop expansion use projected sphere measures $\nu_j$, the laws in the first four coordinates of a uniform unit vector in $4+2j$ dimensions. Their squared radii have law $t=1$ for $j=0$ and density $j(j+1)t(1-t)^{j-1}$ on $(0,1)$ for $j\ge1$ by spherical slicing. For smooth functions of these coordinates,
\[
 \int u_i f(u)d\nu_j(u)=\frac1{4+2j}\int\partial_i f(u)d\nu_{j+1}(u). \tag{3}
\]
For $j=0$ this is the divergence theorem on the ball, and for $j>0$ integrate the radial density proportional to $(1-|u|^2)^j$ by parts. Apply (3) to one free spin index at $x$ in a wall. If it hits the exponent it moves to a neighbour $w$ with transport $R_{vw}u=A_{vw}u B_{vw}^{-1}$, factor $\beta/(4+2j_v)$, and increments $j_v$. For a second spin at $y$ one can stop on first arrival, leaving a second moment there, or continue and differentiate that spin to finish with the identity matrix. In the latter convention the final derivative increments $j_y$ once more, with no $\beta$. In particular for the unnormalised $4\times4$ matrix of $u_x u_y^t$ including both $D$ factors the answer is
\[
 \sum_{\gamma:x\to y}\beta^{|\gamma|}
 \prod_v d_{j_v(\gamma)}
 \ R_\gamma(A,B)\ \mathbb E_t K_{\beta\sqrt{t_vt_w}}(A,B),
 \qquad d_j=\frac1{2^j(j+1)!}. \tag{4}
\]
Here all walks are permitted, $j_v$ counts vertex occurrences including both endpoints, and all $t_v$ are independent with the above laws. The angular integral after shrinking the radii is exactly the displayed wall. The last-step remainder at length $n$ in any fixed finite volume tends uniformly to zero since there are at most $6^n$ walks, all spins and rotations have norm at most one, the exponential is bounded, and at least one visit count is at least $\lfloor n/|V|\rfloor$. This argument justifies the exact identity at each coupling. It gives no volume-uniform convergence estimate.

**FAILED, first bound.** Throw away all rotations in (4), bound $d_j\le4^{-j}$, and drop the weakening. The six neighbours cost $6\beta/4$ per step. The problem is already present for a flat background. In particular (2) alone with that deletion does not attack the middle range. The next step is to keep the rotations when the matrix is used as a transfer operator.


## 3. Keeping the colour of the two paths

Use the static-pair operator $T_{xy}$ with the same integral as $T$ and with $a\mapsto u_x a u_y^{-1}$ inserted. It acts on quaternion-valued functions (real Hilbert space, or its complexification). For a path $\gamma$ put $V_\gamma f(A)=A_\gamma f(A)$ for scalar $f$. Each $V_\gamma$ is an isometry. Use ordered products and inverse matrices on reversed edges.

**PROVED.** Under the rearrangement of indices in this operator, $R_\gamma$ in (4) becomes $4 A_\gamma B_\gamma^t$, with both holonomies regarded as real unit column vectors. Indeed summing in a quaternion basis $e_i=1,i,j,k$ gives $\sum_i A_\gamma e_i B_\gamma^{-1} a\bar e_i=4 A_\gamma \operatorname{Re}(B_\gamma^{-1}a)$. Thus (1) and (4) give
\[
 0\le T_{xy}\le\sum_\gamma p_\gamma V_\gamma T V_\gamma^*,\qquad
 p_\gamma=4\beta^{|\gamma|}\prod_v d_{j_v}\,
 \mathbb E_t\prod_{vw}\frac{z(\beta\sqrt{t_vt_w})}{z(\beta)}. \tag{5}
\]
This use of (1) needs the index rearrangement. Positive order before rearranging would not imply the result. The estimates below work for each finite grid, where the sums converge by the factorial argument. On erasing consecutive reversals one gets a reduced (non-backtracking) path $\sigma$ and *the same* $V_\gamma=V_\sigma$. Regroup $p_\gamma$ by this reduction, with total $p(\sigma)$.

Write $\lambda=\|T\|$. For any pair $\sigma,\tau$, the operator $V_\sigma^*V_\tau$ is multiplication by the real trace $W=\operatorname{Re}(A_\sigma^{-1}A_\tau)$, always in $[-1,1]$. For any two disjoint sets $I_0,I_1$ of spatial links each used exactly once in the combined word, require that no two members of the **same** set occur together in a spatial plaquette. Then for every $\beta>0$
\[
 \frac{\|T^{1/2} W T^{1/2}\|}{\lambda}
 \le q^{|I_0|+|I_1|},\qquad q=\sqrt{I_2(6\beta)/I_1(6\beta)}<1. \tag{6}
\]
**Proof.** The trace of the $2n$-th power, divided by $\operatorname{Tr}T^{2n}$, is the ordinary periodic Wilson expectation of $\prod_{i=1}^{2n} W(A_i)$. At even times integrate $I_0$, and at odd times $I_1$. No plaquette contains two selected variables, including across the seam. Each conditional law is a sphere tilted by a vector of length at most $6\beta$, since all its staples are unit quaternions. Its mean has norm at most $q^2$ by §1. At each time $W$ is multilinear in the variables being integrated, even for inverse links since inversion on the sphere is quaternion conjugation. Replacing them by their means bounds the absolute value by the product of their norms. There are $n(|I_0|+|I_1|)$ such integrations. The even roots of the traces tend to the respective norms by the summability of eigenvalue powers. This proves (6). The use of the two colours recovers the full exponent shown even when consecutive edges turn a corner.

**PROVED, summing in operator norm.** For each fixed reduced length $m$ keep only that group in (5). Its norm divided by $\lambda$ is at most
\[
 \max_{|\sigma|=m} \sum_{|\tau|=m} p(\tau)\ q^{i(\sigma,\tau)}, \tag{7}
\]
where $i$ is the largest total size in (6). Indeed take the map with columns $\sqrt{p(\sigma)} V_\sigma T^{1/2}$. Its product with its adjoint has the same norm as its block Gram matrix. Bound the block norms by (6) and use the scalar Schur bound with weights $\sqrt{p(\sigma)}$ (equivalently use $2ab\le a^2+b^2$ with this scaling). A weighted version with extra positive factors $s(\sigma)$ puts $s(\tau)/s(\sigma)$ inside the sum. Zero columns can be omitted. This keeps the signed product until the intermediate Wilson slice has been integrated. A fixed flat spatial exterior would allow $W=1$ for every pair. The estimate uses both the common temporal transfer and the spatial plaquettes of the actual theory.

## 4. Summing all radial variables and all immediate reversals

**PROVED.** On a spatial torus of degree six put
\[
 w_j=\frac{(\beta/2)^j}{(j+1)!}\left[
 \mathbb E_{s,t\ {\rm iid}\ j}
 \left(\frac{z(\beta\sqrt{st})}{z(\beta)}\right)^6\right]^{1/2},\qquad w_0=1 .
 \tag{8}
\]
Then $p_\gamma\le(4/\beta)\prod_v w_{j_v}$. Integrate the independent variables of (5) successively, applying Hölder with exponent six to the incident edge factors. This bounds the product integral by the product of the edge $L^6$ norms (the successive sixth powers inside each norm cancel the preceding sixth roots). The kernel $z(\beta\sqrt{st})^6$ has a series with nonnegative coefficients in $st$, so Cauchy–Schwarz splits the resulting mixed moment between its two equal-law versions. Collect six half contributions per vertex. The formula for (8) without quadrature, writing $A_k=[r^k] z(\beta\sqrt r)^6$, is
\[
 w_j^2=\frac{(\beta/2)^{2j}}{z(\beta)^6}
 \sum_{k\ge0} A_k\left(\frac{(k+1)!}{(k+1+j)!}\right)^2. \tag{9}
\]
Here the moment $\mathbb E t^k=(k+1)!(j+1)!/(k+j+1)!$ follows by integration. This also shows $w_{j+1}/w_j\le(\beta/2)/(j+2)$.

Suppose $w_{j+k}\le h w_j w_k$ for positive indices, $0<h<1$. Let $f(z)=\sum_{j\ge0}w_{j+1} z^j$. If $f(5H)\le H$ and $B=f((4+h)H)$ then for a specified reduced path of length $m\ge1$ with $r$ repeated vertex arrivals (number of vertices in the list minus number of distinct vertices),
\[
 p(\sigma)\le(4/\beta)\ f(6H)\,H\,B^{m-1}h^r . \tag{10}
\]
**Proof.** Lift the walk from its starting point to the tree of reduced words, adjacent by appending an edge and reducing. Each lift ending at the prescribed word has that word as its unique simple path from the root. Before the final departure towards the next vertex of this simple path, each vertex makes an ordered list of complete excursions to children and back. At the endpoint take all excursions up to termination. Every nonroot vertex has five possible children. For a single visit from a parent until return, $j$ such excursions give $j+1$ occurrences of the base vertex. Split all the separate child visits into separate copies, which increases the bound by the assumed inequality. Induction on excursion depth bounds the contribution of one visit by $H$ since it costs at most $f(5H)$. At each interior vertex of the simple path, one of the five children is the next vertex on the path. Each excursion to that child can retain an additional factor $h$ upon splitting since one more visit there is certain. This gives $B$. At the root use $f(6H)$, at the endpoint $H$. In projecting distinct tree vertices to the original graph at least $r$ additional splits of positive counts were available from the simple path alone. The splits just charged to excursions were at the same tree vertex, so there is no overlap. Monotone summation of the nonnegative bounds gives (10).


## 5. A uniform estimate beyond the single-wall comparison

**PROVED, by hand.** Use a spatial three-torus with all periods at least four. The following proof allows a common spatial action $D$ with each elementary plaquette having any coefficient of absolute value at most $5/4$, identical from slice to slice. All time-like coefficients are $\beta\in(0,17/20]$. In particular this includes the ordinary isotropic Wilson measure. The conditional tilt in (6) is now bounded by $4(5/4)+2\beta\le 67/10$. In this section use the fixed upper bound
\[
 Q=89/100\ \text{ for }q,\quad
 h=731/1000,\quad H=214/1000,\quad B\le B_*=212/1000,\quad
 \rho=47/10,\qquad \rho B_*=2491/2500<1. \tag{11}
\]
The small numerical inequalities are proved below. The following count is the reason the last product suffices.

Fix a reduced reference word $\sigma$ from $x$ of length $m$. It need not be simple. At a site $v$ let $e_v$ be the positive part of the number of distinct incident edges used by $\sigma$ minus two. Then $e_v\le4$ and $\sum_v e_v\le2r(\sigma)$ by counting the at most two incidences at each occurrence. Use Schur weights $s(\sigma)=g^{r(\sigma)}$ with $g=(1.016)^2$. All finite decimals in this proof are rationals.

Grow a second reduced word $\tau$ from $x$, one step at a time. Call a site fresh at its first occurrence. Select a step only if both endpoints are fresh at their respective occurrences and the edge is absent from $\sigma$. Give it one of two colours if possible, forbidding a common spatial face with any earlier step of that colour. Select whenever possible. Keep the selections for the purpose of deciding the colours even if they are later invalidated. At the end discard a selection if the edge was used again. Every surviving selection gives a factor $Q$ by (6). Thus charge $Q$ on selection and at most $Q^{-1}$ on *each* subsequent traversal of a selected edge. The latter always goes from a repeated to a repeated site. The extra charges for third or later traversals only enlarge the bound.

**Count at a fresh site.** After the first step there are five directions. Write $k$ for those leading to previously visited sites. A fresh arrival $v$ has $k+1$ previously visited neighbours including its predecessor. Split the $5-k$ steps into $c$ shared with $\sigma$, $b$ unshared but blocked by both colours, and $l$ selected. Use four states, with the following positive weights.
 
| State | Current arrival | Weight | $d$ | $a$ |
|---|---|---:|---:|---:|
| D | fresh, previous step selected after another selection, or from a repeated site | 1 | 1 | 0 |
| S | fresh, from a fresh site, other than D or C | .981 | 0 | 0 |
| C | fresh, from a fresh site along a reference edge | .966 | 0 | 1 |
| R | repeated | 1.065 | | |

Allow D also for an initial fresh step if needed. At any fresh site
\[
 b\le k+d,\qquad c\le2+e_v-a . \tag{12}
\]
Here and below a fresh step means the indicated endpoint is fresh. To see the first bound, consider a prospective departure to a fresh neighbour. Of edges touching the two ends only the just-arrived edge could have been selected. Any remaining obstruction must be a parallel opposite side of a plaquette at one of the $k+1$ old neighbours. For each colour at each such neighbour there is at most one selected edge incident there. Indeed selections have fresh endpoints, so the only possible two were a consecutive arrival and departure. **For consecutive collinear steps the two colours need not differ under the face rule alone.** For this reason impose the additional colouring convention that successive selected steps take different colours even on a straight passage. This also forbids repeating a colour at a shared vertex and is allowed in (6). Each incident selected edge blocks at most one candidate direction at $v$ (periods at least four).
 
If the arrival was selected, use the other colour. At its predecessor that colour has no incidence unless the preceding step was also selected. This costs at most $k+d$ directions. If the arrival was unselected from a fresh site, its predecessor has at most one incidence, so at most $2k+1$ incidences can block directions, with two required per blocked direction. After a repeated site use the crude $2(k+1)$ instead. This proves the first bound including straight passages. The second just excludes the edge by which we arrived when $a=1$.

A blocked step goes to S, a shared fresh step to C, a selection to a state of weight at most one. A repeated arrival costs $hg$ including its Schur factor, hence at most $hg(1.065)<.804$ with its new state weight. In the following inequality $w$ is the weight of the old state. By (12),
\[
 \begin{aligned}
 .804 k+.966 c+.981 b+.89 l
 &=4.830-.162k+.015 b-.076 l\\
 &\le4.830-.147k+.015d-.0735(3-2k-d+a-e_v)\\
 &=4.6095+.0885d-.0735a+.0735e_v\\
 &\le4.7\,w(1+.016 e_v)\le \rho w\, g^{e_v/2}. \tag{13}
 \end{aligned}
\]
In the last inequality before Bernoulli, for D and S both intercept and slope fit, and for C the smallest margin is at $e_v=4$ where $4.830<4.7(.966)(1.064)$. For R, a fresh arrival costs at most one, a repeat at most $.804/Q<1$ even if it cancels a selection, and $5<4.7(1.065)$. Thus one can sum successive extensions with the state weights, dividing out $g^{e_v/2}$ on the first departure from each site. Their product costs at most $s(\sigma)$, **once**. The first step costs at most six and the final weight at least $.966$. Consequently
\[
 \sum_{\tau} h^{r(\tau)} Q^{i(\sigma,\tau)}
              \frac{s(\tau)}{s(\sigma)}
 \le \frac6{.966}\rho^{m-1}. \tag{14}
\]
This includes walks crowding into a small part of the box. The sum can require a prescribed endpoint, or allow all endpoints. No random-background assumption has entered the count.

### 5.1 Arithmetic for (11)

**PROVED.** For the mean at $b=67/10$ use the recurrence $I_n-I_{n+2}=2(n+1)I_{n+1}/b$ obtained by subtracting the series. Start with $I_{10}/I_9\ge0$ and substitute zero for this ratio in the eight decreasing maps with numerators $67$ and denominators $20j+67x$, $j=9,8,\dots,2$. The result after eight maps is a **lower** bound. For the upper bound start instead with $I_{11}/I_{10}\ge0$ and use the nine maps $j=10,9,\dots,2$. This last fraction is less than $(89/100)^2$ by cross multiplication. Only the upper bound is needed.

Use the prices (8) at $\beta_* =17/20$ throughout. They dominate all the smaller parameters for $j\ge1$ since in (9) the numerator sum is increasing and $\beta^j/z(\beta)^3$ is increasing by $3\beta I_2/I_1\le3\beta^2/4<1$. The latter ratio bound follows from the recurrence. Set $u=17/40$. For $z=z(\beta_*)$ the sum $\sum_{i=0}^4 u^{2i}/(i!(i+1)!)$ is a lower bound and adding twice the next term is an upper bound, since successive ratios are below $1/2$. This gives $1.09307<z<1.09308$, hence $1.7056<z^6<1.7058$. In (9) use
\[
 A_0=1,\quad A_1=.541875,\quad
 .138657<A_2<.138658,\qquad .022344<A_3<.022345 .
\]
These are respectively the coefficients of degrees zero through three in $(1+u^2 r/2+u^4 r^2/12+u^6 r^3/144)^6$. With $d(k,j)=((k+1)!/(k+1+j)!)^2$ the following rational operations give the indicated bounds. For a lower square use $u^{2j}\sum_{k<4}A_k^-d(k,j)/1.7058$ and for an upper square use
\[
 u^{2j}\left[d(4,j)+\sum_{k<4} A_k^+(d(k,j)-d(4,j))/1.7056\right].
\]
Here $A^\pm$ are the rounded endpoints, and the upper estimate uses decreasing $d(k,j)$ on the whole omitted tail. Comparing to the squares gives
\[
 .184<w_1<.18406,\qquad w_2<.02472,\quad w_3<.00257,\quad w_4<.00022 .
\]
For splitting two units $.02472<.731(.184)^2$. For splitting off one unit from an index at least three, $w_{j+1}/w_j\le u/4<.731(.184)$ for $j\ge2$. For $j,k\ge2$ the ratio $w_{j+k}/(w_j w_k)$ is at most $z^3(j+1)!(k+1)!/(j+k+1)!$ by the successive quotient bound and the $A_0$ term. It is greatest in this bound at $j=k=2$, giving less than $.731$. Finally for $0\le v\le1.284$
\[
 f(v)\le F(v)=.18406+.02472v+.00257v^2+
       .00022v^3/(1-.071v)
\]
by the quotient from $j=4$ onward. Direct multiplication gives $F(1.07)<.214,\ F(1.012434)<.212,\ F(1.284)<.221$. This proves all the prices in (11). The decimal arithmetic has an unrun Lean companion in the work folder. No numerical fit is an input.


## 6. What decays in the unmodified theory

**PROVED.** Let $L$ be an even time period at least 2000 or $L=\infty$. Use the Schatten $L$ norm, with infinity meaning the operator norm. Under §5's hypotheses, spatial distance $d=d(x,y)\ge1$,
\[
 \frac{\|T_{xy}\|_L}{\|T\|_L}\ \le C_\beta (.998)^d. \tag{15}
\]
Constants here and below do not depend on the volume or the endpoints. In particular, for two arbitrary spatial paths joining the same endpoints, with straight time segments of length $t\le L$ joining their ends, the normalized real Wilson trace around this contour satisfies
\[
 \left|\mathbb E W_{\rm contour}\right|
 \le \big[C_\beta (.998)^d\big]^t. \tag{16}
\]
For a rectangle this is a genuine area law at large widths. For finite $L$, the assertion is about the periodic Wilson integral, without taking an infinite-time limit. The bound can always be intersected with 1.

**Proof.** For finite even $L$, the *same* trace proof as (6), before taking roots to infinity, shows $\|T^{1/2} W T^{1/2}\|_L\le Q^i\|T\|_L$. For a fixed reduced length write the trace of the $L$-th power of the block Gram matrix as a sum around cycles of blocks. Trace Hölder bounds it by $\|T\|_L^L$ times the trace of the $L$-th power of the scalar matrix with entries $\sqrt{p(\sigma)p(\tau)}Q^{i(\sigma,\tau)}$. The scalar trace is at most its dimension times the $L$-th power of the weighted row bound. The dimension is at most $6^m$. Combine (7), (10) and (14), and sum over $m\ge d$. The ratio of the geometric bound is at most
$6^{1/L}\rho B_*<1.001(.9964)<.998$ since $(1.001)^{2000}>6$ already by its first four binomial terms. This proves (15) also for $L=\infty$ by (7). For (16) insert the two isometries for the spatial paths at the ends of $T_{xy}^t$ and close with $T^{L-t}$. Multiplying the quaternion transports gives exactly the contour trace (reverse one path). Apply Hölder and divide by $\|T\|_L^L$. At infinite time use a normalized top eigenfunction of $T$ at the ends. Existence follows from compactness, positivity and a positive Rayleigh quotient. Strict positivity of the kernel makes the top simple since a sign change would strictly increase the quotient on taking absolute values, and two strictly positive eigenfunctions cannot be orthogonal. This also proves convergence from finite time.

### 6.1 Winding and loop lengths, including the neutral transfer

**PROVED.** There is an exact positive-operator decomposition of the *whole* transfer $T$ into loops. A specified link belongs to a loop of length $\ge n$ in this decomposition at a cost bounded by $C_\beta (4000/4001)^n$ in normalized Schatten norm. In particular, if $P_-$ selects odd electric centre flux through the $j$-cut, $N_j$ is the period in that spatial direction and $A_j$ the number of links across the cut, then
\[
 \frac{\|P_- T\|_L}{\|T\|_L}
       \le C_\beta A_j (.998)^{N_j-1}. \tag{17}
\]
Thus odd flux costs energy at least $(N_j-1)\log(1/.998)-\log(C_\beta A_j)$ in lattice units when the sector is present. This is an energy above the vacuum, with no vacuum-energy term to estimate. For a twist $Z_{\rm tw}=\operatorname{Tr}[(1-2P_-)T^L]$ at the same finite even period,
\[
 0\le 1-Z_{\rm tw}/Z\le 2\big[C_\beta A_j (.998)^{N_j-1}\big]^L .
\]

**Construction and proof.** Expand the wall exponential on each edge, distinguish the copies of that edge temporarily and pair the spin indices at every vertex by the sphere moment formula in §1. Odd degrees vanish. At degree $2j$ the price of each pairing is $d_j$. The paired strands form closed unoriented walks. Each contributes a trace of its orthogonal transport in four real dimensions,
\[
 \operatorname{tr}_{\mathbb R^4} R_\ell(A,B)
      =4\,\operatorname{Re} A_\ell\,\operatorname{Re} B_\ell.
\]
This follows by summing $A_\ell e_i B_\ell^{-1}\bar e_i$ and taking real parts. All remaining coefficients, including $\beta^{n_e}/n_e!$ at each edge, are positive. Hence each diagram gives a positive rank-one operator with vector $D(A)\prod_\ell\operatorname{Re} A_\ell$. Individual kernels can have either sign. Absolute convergence follows by bounding loop traces by four, realized when both connections are trivial, and using the convergent wall integral there. The trace sums also converge by the same bound on the diagonal. In particular these are legitimate positive sub-sums, also when tested against a state.

Mark one occurrence of an unoriented edge $e=xy$. The sum weighted by the number of eligible marks majorizes the sub-sum with at least one, in positive order. Cutting there gives the open path $\gamma:x\to y$ of the remaining strand, and its vector multiplier is $M_\gamma(A)=\operatorname{Re}(A_\gamma A_e^{-1})$. The marked operator is exactly the sum
\[
 4\beta\sum_\gamma\beta^{|\gamma|}\prod_v d_{j_v(\gamma)}
 \ M_\gamma\,(\mathbb E_t K_{\beta\sqrt{t_vt_w}})\, M_\gamma . \tag{18}
\]
Restrictions on the marked walk can be imposed term by term. To see the combinatorial factor, start at the marked copy with the orientation fixed by the cut, then follow the strand in order. Choosing the edge copies for this ordered list uses the falling factorial at each edge, leaving just the factorial denominator for unused copies. Each pairing on the strand is prescribed. With $j$ strand occurrences and $k$ residual pairs at a site, $d_{j+k}=d_j d_k\,\mathbb E_j t^k$. This proves (18) with the residual exponential *fully* restored. The extra $\beta$ is for the marked edge.

The same proof of (6) works for $M_\sigma M_\tau$ in place of $W$, since each trace is bounded by one and every singly used variable is linear. Exclude $e$ from the two chosen sets, losing at most a factor $Q^{-1}$. Equations (7)–(14) now apply to (18), with multiplication operators of norm at most one in place of isometries. A centre cut multiplies each spatial link across a fixed coordinate plane by $-1$. It preserves $D$ and acts diagonally on each diagram vector by its total crossing parity. $P_-$ is the orthogonal projection onto the minus eigenspace of this operation. Every odd vector has at least one loop winding oddly and hence a possible mark on the cut. Even after reducing the open part, restoring the marked edge gives length at least $N_j$ by lifting the winding coordinate to the line. Sum the bound for $m\ge N_j-1$ over $A_j$ possible marks. This proves (17) and the trace consequence by commutation.

For the asserted tail in *unreduced* length set $\alpha=4001/4000$ and count the marks with extra weight $\alpha^{|\gamma|+1}$. This replaces $w_j$ by $\alpha^j w_j$ throughout the tree proof, leaving the splitting penalty unchanged. Now
\[
 \alpha F(1.07\alpha)<.214,\qquad
 \alpha F(1.012434\alpha)<.2121 .
\]
The same rational function bound for $F$ still holds at $6H\alpha$ by the quotient proof. Since $1.001(4.7)(.2121)<.998$, the series over all $m\ge1$ converges uniformly after normalization. Dividing by $\alpha^n$ proves the tail. Its content at one wall of a periodic box is literal probability: give diagram $G$ with operator $T_G$ weight $\operatorname{Tr}(T_G T^{L-1})/\operatorname{Tr}T^L$, nonnegative and summing to one. Trace Hölder gives the same tail on that wall. No simultaneous positive diagram law at different times is assumed.


## 7. One wall inside an arbitrarily strongly tilted bulk

**PROVED.** In the full periodic Wilson integral let one time step have all its mixed coefficients $b\le4/5$, while all other steps have their original common coupling $\beta$, as large as desired. Spatial couplings can also be arbitrarily large, common across time. Let $T_b$ denote the step and $S=T^{L-1}$ the rest. For any time period $L\ge3$, without an evenness restriction, the probability of a long loop through a given edge in the diagram law
\[
 \mathbb P_b(G)=\frac{\operatorname{Tr}((T_b)_G S)}{\operatorname{Tr}(T_b S)}
\]
is at most $C(4000/4001)^n$ for length at least $n$. The constant is absolute. Moreover
\[
 0\le\frac{\operatorname{Tr}(P_- T_b S)}{\operatorname{Tr}(T_b S)}
       \le C A_j (.998)^{N_j-1}. \tag{19}
\]
This is a relative estimate with the **actual modified partition function** in the denominator. In particular at a bounded physical size with a growing lattice count, the contribution of this range of wall strengths to the *change of the electric twist free energy* vanishes exponentially in the lattice width on cubes. This follows by evaluating the log twist ratio at the two ends (at zero the ratio is one), since $1-Z_{\rm tw}/Z$ is twice (19). It gives no such conclusion for the neutral pressure.

**Proof.** In (18) apply (1) with reference $b$, *inside the trace against $S$*. Both $S$ and its conjugate by a real multiplier $M_\gamma$ are positive operators. Also $T_b$ and $S$ have nonnegative pointwise kernels, so
\[
 0\le\operatorname{Tr}(M_\gamma T_b M_\gamma S)\le\operatorname{Tr}(T_b S)
\]
by $|M_\gamma|\le1$. Thus here one can sum the scalar weights without a loss depending on the bulk. The factor $b$ for the mark cancels $1/b$ in (10). For $b=0$ there are no marks. Use the following second set of rational bounds from (9), at $u=2/5$:
\[
 1.08216<z<1.08217,\quad 1.6060<z^6<1.6062,\quad
 A_1=.48,\ A_2=.1088,\quad .015530<A_3<.015531,
\]
\[
 .1759<w_1<.176,\quad w_2<.02238,\quad w_3<.00220,\quad w_4<.00018 .
\]
Use the identical four-term lower and upper sums in §5.1. Again take $h=.731$ since $.02238<.731(.1759)^2$ and $u/4<.731(.1759)$, with the same estimate for larger indices. Use the new upper coefficients in $F$ with the same $.071$. At $H=.2011$, $\alpha F(5H\alpha)<H$, $\alpha F(4.731H\alpha)<.1996$. Thus (10) sums even with just the $6\cdot5^{m-1}$ possible reduced words, since $5(.1996)=.998$. Restrict the mark as in §6.1 to finish both bounds. All products are taken *before* conditioning on the diagram. This avoids any assumption of independence of successive slices.

**PROVED, scope.** The argument works with any exterior $S$ which is both a positive operator and pointwise nonnegative, commuting with the centre cut for the flux interpretation. In particular a pattern of strengths on one side of the cut and its exact reflection on the other side is permitted, as is a positive central step between them. One cannot automatically iterate it with unrelated exterior factors since products of different positive operators need not be positive. The homogeneous theory of §6 permits iteration with no such requirement.


## 8. Through order-one wall strength, with the bulk coupling unrestricted

Here is a second result, for the neutral response. It does not use the walk count, and in particular does not stop at $17/20$. Use time periods $L\ge3$, any spatial periods $\ge4$ with minimum $N$, and arbitrary nonnegative strengths of the time steps, constant across each step. The spatial plaquettes have the original common coefficient $\beta>0$. A set of selected time steps is initially open, meaning zero mixed coefficients. This base measure is denoted by $\mu_0$. At any one selected step the links to be inserted are indexed by spatial sites.

**PROVED, mean square size in a gauge.** For the spatial field $A$ at *any* time there is a random choice of unit quaternions $g_x$, depending just on that slice and auxiliary randomness, such that for every spatial edge
\[
 \mathbb E_{\mu_0,g}|g_x-A_{xy}g_y|^2\le C\,\epsilon,\qquad
 \epsilon=\min\{1,\ N^{-2}+(1+\log(1+\beta))^4/\beta\}. \tag{20}
\]
The constant is absolute, including for the unmodified Wilson measure. Thus the assertion about the minimum of the sum over any weighted list of links follows by averaging, without any gauge-fixing determinant. No assertion about every gauge representative is meant.

**Step 1, the curvature estimate.** For every spatial $a\times b$ rectangle on a fixed slice, with sides shorter than the corresponding periods,
\[
 \mathbb E |1-A_{\partial(a\times b)}|^2\le 3ab/\beta. \tag{21}
\]
Take a spatial axis for transfer time. In this direction every transfer step is identical, since all the original time-step strengths are spatially homogeneous. The mixed coefficients for this new transfer may depend on which transverse link is used. The argument for (1) and (2) works verbatim, now with these edgewise reference strengths. Lowering just one spatial plaquette strength from $\beta$ and taking the left derivative gives $\mathbb E\operatorname{Re} A_p\ge z'(\beta)/z(\beta)$. The mean of $s=1-\operatorname{Re}u$ for this tilted single link is at most $3/(2\beta)$: the density is proportional to $s^{1/2}e^{-\beta s}$ multiplied by the decreasing function $\sqrt{(2-s)_+}$. The unmultiplied mean follows by integration by parts, and multiplying by a decreasing function lowers the mean by the sign of its covariance with $s$.

For one side fixed, the loop expectation as a function of the other integer length $t$ is convex. Indeed in that transfer direction it is
$\operatorname{Tr}(T^{P-t}V^*T_{xy}^t V)/\operatorname{Tr}T^P$ for period $P$ and the straight spatial transporter $V$. Both transfers are positive, including with varying transverse couplings, by (4) and its index rearrangement with a separate factor for each edge traversed. Expanding in both eigenbases gives a sum of geometric sequences with nonnegative weights. Zero eigenvalues give either zeros or nonnegative endpoint spikes, also convex. The value at zero is one. Thus the deficit at $t$ is at most $t$ times the deficit at one. Apply this in the two spatial directions in turn and use $|1-U|^2=2(1-\operatorname{Re}U)$. This proves (21). The same argument applies on all coordinate planes in the homogeneous four-dimensional problem.

**Step 2, interpolating parallel transports.** A direct spanning tree pays for a thin rectangle for each link, still growing with the length of the tree. Use all dyadic grids simultaneously. Lift the field periodically to $\mathbb Z^3$ temporarily. Write $R=2^K$ with $1\le R\le N/8$, treating bounded small $N$ by increasing $C$. On the $t$-grid, $t=R,R/2,\ldots,1$, use products along straight edges of length $t$. Call a $t$-square bad if its chord distance from 1 exceeds
$\delta=1/[1000(K+1)]$. For each specified square the probability of this event is at most $3t^2/(\beta\delta^2)$ by (21). No independence of bad squares will be needed.

A field $Y_t$ on the grid takes values in a direct sum of copies of the quaternions, acted on by the same transport in each coordinate. Give all $R$-grid vertices distinct orthogonal unit coordinates. From $2t$ to $t$, use multilinear interpolation in the enclosing cube. Thus at a fine vertex use the average of the corners with positive interpolation weight, transported to the vertex by $t$-edges in a fixed axis order. Coordinates already on the coarser grid do not move in that axis. Then at each $t$-vertex within sup distance $8t$ of any bad $t$-square add a new orthogonal unit coordinate, different for every vertex and scale. Use distance to the nearest point of the square. These additions do not erase old coordinates. At all levels the norm is at most $\sqrt{K+1}$ by convexity within each set of new coordinates.

There is also a **deterministic lower bound** $|Y_1(x)|\ge1/16$. For the given $x$, take the finest level $t$ with a bad square within $4t$ of $x$, or $R$ if none. All its ancestors at that level have a fresh unit coordinate there, since they are at most $t$ away. They lie among at most eight enclosing corners, so one receives at least $1/8$ of the interpolation weight. Compare any two interpolation paths from $x$ to this same ancestor. At each finer scale $s<t$, their $s$-ancestors can be joined inside the enclosing $s$-cube by at most three $s$-edges. Collapse a coordinate if $x$ already lies on that grid plane. The two joins at $s,2s$ and the two parent paths between them give a closed word of at most $3+6+3+3=15$ steps of size $s$ inside the enclosing $2s$-cube. All its elementary $s$-squares are good. Sorting the word by coordinate with adjacent interchanges, then cancelling inverse pairs on each axis, costs at most $15^2$ elementary squares. The interchange rectangle stays in the cube because the relative order on each axis is preserved. Each interchange costs at most $\delta$ in chord distance by unitarity. Summing along the ladder of joins, with the initial and final joins empty, gives a discrepancy at most $225K\delta<1/2$. The designated coordinate therefore has norm at least half its weight. This explains why the new coordinates are added locally even on very rare large curvatures.

For the upper energy bound put
\[
 D_t=\sup_{v,i}(\mathbb E |Y_t(v)-A_{v,v+te_i}Y_t(v+te_i)|^2)^{1/2}.
\]
Then
\[
 D_R\le2,\qquad D_t\le \tfrac12 D_{2t}+ C(K+1)t/\sqrt\beta . \tag{22}
\]
For two adjacent $t$-vertices couple the interpolation choices to agree on every transverse coordinate. In the edge direction one vertex is on a coarse plane, and the other chooses its plane or the next one equally. Thus half the averaged weight has the same parent, the other half has adjacent parents. Compare first with transports made consistent along the parent edge. The difference of the averages in $L^2$ costs at most **one half**, by the triangle inequality on the average before squaring. To restore the actual transports each discrepancy is a closed word of length at most $3+1+3+2$ in the common $2t$-cube. Sorting as before and using (21) in $L^2$ costs at most $C\sqrt{K+1}\,t/\sqrt\beta$, including the norm of the input. Finally the probability of adding a unit coordinate at either endpoint is at most $C(K+1)^2t^2/\beta$ by a union over a bounded number of squares. This proves (22). Hence $D_1\le 2/R+C(K+1)^2/\sqrt\beta$.

**Step 3, seams and normalization.** To make this construction periodic for arbitrary side lengths, use a separate orthogonal copy for every patch centred at $c$ on the torus, in the lift about $c$. Multiply it by $\phi_c(x)=(1-\operatorname{dist}_\infty(x,c)/R)_+$ and divide the whole direct sum by $(\sum_c\phi_c(x)^2)^{1/2}$. This denominator is constant by translation and between positive constants times $R^{3/2}$ by counting the half cube. Patches lift consistently across every edge where both weights are positive. On an edge the squared norm of the difference of the normalized weight vectors is at most $C/R^2$ by the Lipschitz bound and support count. The direct sum $Y$ has norm at least $1/16$ and mean squared edge error at most $C[D_1^2+(K+1)/R^2]$. In the last term one can avoid the extra $K+1$: at any fixed vertex, contributions from scale $s<R$ have squared norm at most one and are zero unless one of its at most eight ancestors at that scale received a new coordinate. Hence
\[
 \mathbb E |Y_1(v)|^2\le1+C\sum_{s<R,\ \mathrm{dyadic}} (K+1)^2s^2/\beta
 \le1+C(K+1)^2R^2/\beta .
\]
Use this bound on the term from differentiating the patch weights. The squared edge error is consequently at most $C[R^{-2}+(K+1)^4/\beta]$.

Finally multiply the components of $Y$ on the **right** by independent standard real four-dimensional Gaussian quaternions and sum, using the same Gaussian per component at every site. Normalize this single quaternion at each site to unit length. Conditional on $A$, each sum is isotropic with coordinate variance $|Y(x)|^2$ and the difference across an edge is isotropic with coordinate variance the squared vector error. For two sums $X,Z$ use
$|X/|X|-Z/|Z||\le2|X-Z|/|X|$. To take the squared expectation, regress $X-Z$ on $X$. The linear part has operator norm at most the ratio of their coordinate standard deviations by covariance Cauchy–Schwarz. The residual is independent Gaussian with no larger total variance than that of the difference, and $\mathbb E|X|^{-2}=1/(2|Y(x)|^2)$ by the radial integral in dimension four. This bounds the expected squared difference after normalization by an absolute multiple of the vector error squared. Take $R$ the largest dyadic at most $\min(N/8,\sqrt\beta)$, using the trivial bound when this is below one. This proves (20).


### 8.1 A comparison over the entire interval of strengths

**PROVED.** In any set of the open steps now put arbitrary nonnegative coefficients $b_{te}$, including coefficients varying from bond to bond. Denote the resulting partition function by $Z(\mathbf b)$ and let
\[
 Z_{\rm spin}(b_t)=\int\exp\Big(\sum_{e=xy}b_{te} u_x\cdot u_y\Big)\prod_x d u_x
\]
be the ordinary three-dimensional four-component unit-spin partition function on one spatial slice. Then with the same volume-independent convention on constants,
\[
 0\le\sum_t\log Z_{\rm spin}(b_t)
       -\log\frac{Z(\mathbf b)}{Z(\mathbf 0)}
 \le C\epsilon\sum_{t,e} b_{te} . \tag{23}
\]
There is no hypothesis on whether the spin system orders, nor a restriction to small $b$. Thus the error per spatial bond tends to zero uniformly up to $b=o(\epsilon^{-1})$. It measures the error of a flat-wall approximation to the Wilson free energy, with the field on both sides still integrated in four dimensions.

**Proof.** The upper bound on the partition function follows for each fixed pair of spatial fields from the loop expansion of §6.1: a loop trace is at most four in absolute value, with simultaneous equality at the flat pair. The open spins on different walls are independent before the insertions. For the reverse comparison choose the gauges of (20) on the two sides and change the wall variables by $u_x\mapsto g_x u_x h_x^{-1}$ with $h$ the upper gauge. In the comparison spin law $\mathbb E(u_y u_x^t)=m_e I/4$ by orthogonal invariance, $|m_e|\le1$. Thus the mean of the new mixed face is $m_e\operatorname{Re}(g_x^{-1}A_e g_y)\operatorname{Re}(h_x^{-1}B_e h_y)$ by the real trace identity. The deficit relative to $m_e$ is bounded above by half the sum of the two squared gauge errors, since $1-ab\le(1-a)+(1-b)$ for $a,b\in[-1,1]$. Jensen on the product of the open field, the gauge choice and the independent comparison spin laws gives (23).

**PROVED, relative error and the field itself.** Let $\Delta=C\epsilon\sum b_{te}$. The law of the exterior (all links except the inserted time links) has density at most $e^\Delta$ relative to its open law, by the pointwise upper bound and the lower bound in (23). For the full field, keep the auxiliary gauges, and express the formerly open links in their chosen frames. Let $P$ be the open exterior with these gauges and independent comparison spins, $Q'$ the actual inserted field in those frames, with the same conditional gauge choices. Then $D(P\|Q')\le\Delta$ by exactly the preceding mean-deficit calculation and the upper partition bound. Consequently $\|P-Q'\|_{\rm TV}\le\sqrt{\Delta/2}$. For completeness, projecting onto the event attaining total variation decreases entropy by Jensen on each part. Binary entropy relative to a fixed success probability has second derivative $1/[p(1-p)]\ge4$ in the first argument and vanishes to second order at equality, yielding the stated inequality. Forgetting the gauges and mapping back to raw links cannot enlarge this discrepancy. This controls the whole law for a patch or several patches of total strength $o(1/\epsilon)$, with no restriction on how large the rest of the lattice is.

**PROVED, actual time-like plaquette response.** Use a single spatially homogeneous wall $b$ with $M=3|\Lambda_{\rm space}|$ mixed faces. Write $f_L(b)=M^{-1}\log[Z_L(b)/Z_L(0)]$, $f_*(b)=M^{-1}\log Z_{\rm spin}(b)$ and $u_L(b)$ for the mean over these faces of $1-\operatorname{Re}U_p$. For every $B>0$,
\[
 \int_0^B |u_{2L}(b)-u_L(b)|\,db\ \le C B\sqrt{\epsilon}. \tag{24}
\]
Indeed $f'_L=1-u_L$ and both convex functions have slopes between $-1$ and 1. On $[0,B]$ their difference is at most $C B\epsilon$ by (23). At $s$ at least $h$ from the endpoints bound $f'_L(s)$ by the two secants of span $h$, change to $f_*$ with cost $2CB\epsilon/h$, and bracket by $f_*'(s\pm h)$. The integral of the gap of the brackets is at most $4h$ by translation and the slope bound. The ends cost at most $4h$. Choose $h=B\sqrt\epsilon$ for $\epsilon\le1/4$ and use the trivial bound otherwise. Apply this on both volumes. This bounds the **absolute** difference through the transition region, even if the two derivative curves are not ordered. In a spatial cube each face has the indicated mean by symmetry. The same argument compares two arbitrary exteriors allowed in (20).

**Scale of the loss, PROVED.** In the one-wall normalization $p_L(b)=2\log Z_L(b)-\log Z_{2L}(b,b)$ the double has two equally spaced modified walls. At zero it splits into two independent pieces so $p_L(0)=0$. In (23) the two copies of $\log Z_{\rm spin}$ cancel and $|p_L(b)|\le C M b\epsilon$. In (24) the same estimate on the integral of the absolute difference holds when $u_{2L}$ uses the two opposite walls, by dividing the double free energy by $2M$. Neither bound removes $M$. In particular for cubic spatial width $N$ and $\beta$ proportional to $\log N$, (24) goes to zero per face but the bound after multiplication by $M$ grows. This is the line where the conclusion about the pressure fails. A uniform per-face estimate of the same form could hold in the presence of a separate gapless sector.


## 9. Removing parity and prefactors

**PROVED, uniform rectangle estimate.** With the couplings of §5, in particular with the original isotropic four-dimensional Wilson law for $0\le\beta\le17/20$, every ordinary spatial-by-temporal rectangle of width $1\le d\le N_i/2$ and height $1\le t<L$ obeys
\[
 \boxed{\displaystyle
 |\langle \tfrac12\operatorname{Tr}U_{\partial(d\times t)}\rangle|
 \ \le\ \exp(-dt/40000).} \tag{25}
\]
All spatial periods are at least four and the time period at least three. By symmetry all orientations are covered in the isotropic case. The numerical rate is deliberately rounded down.

For odd $L\ge2000$, let $A=T^{1/2}WT^{1/2}$ for either real multiplier in §6. Since $-T\le A\le T$, for each unit eigenvector $v$ of $A$ with eigenvalue $a$ one has $|a|\le(v,Tv)$. Sum after multiplication by $a^{L-1}$ to obtain
\[
 \operatorname{Tr}|A|^L\le\operatorname{Tr}(A^{L-1}T).
\]
The right side has $L-1$ consecutive marked slices and one blank. Alternate the two colours, leaving the blank untouched. The resulting price per selected edge after the $L$-th root is at most $.888^{1-1/L}\le .89$. Indeed the upper fraction in §5.1 is $17750354911034558947/22581229471476384600<.888^2$, and $(.89/.888)^L\ge1+2L/888>1/.888$. The block Gram trace bound still works: the Gram operator is positive and the scalar matrix trace in absolute value is bounded by dimension times norm to the $L$-th power. This proves (15)–(17) and the marked tail also for odd $L\ge2000$.

The constant in (15) can be taken to be 2000. In (8) for **one** occupied site retain the factor $1.32\beta/\beta_*$ relative to its endpoint weight, valid from (9) since $z(\beta_*)^3<1.32$ and the numerator series apart from the leading power is increasing. This cancels $1/\beta$ before any splitting. Using (10), (14) and $6^{1/L}<1.001$, the prefactor of $.998^d$ is at most
\[
 (4\cdot1.32/.85)(.221)(.214)(6/.966)(1.001)(500)/.998<2000 .
\]
Thus for $d\ge8000$ the single-step price is at most $e^{-.001d}$, since $e^8>2000$ and $1-.002\le e^{-.002}$. For $d<8000$, integrate the $t$ time links on one vertical side. No two share a plaquette. Their means have norm below $.8$ by §5.1, so the bound is at most $.8^t\le e^{-t/5}$. For any $L<2000$ integrate instead the $d$ collinear links on the bottom. These too share no plaquette, each sees at most $4(5/4)+2\beta$, and they occur only once since $t<L$. This gives at most $e^{-d/5}$. All cases imply (25), also at zero time coupling by continuity.


## 10. A direct bound on the neutral pressure, with the first two field factors saved

**PROVED.** Take the spatial three-torus with minimum period $N\ge4$, $M$ bonds, and identical bulk steps with the original Wilson coefficient $\beta>0$. In every $L\ge3$ steps replace the mixed plaquettes of one step by coefficient $b$. Fix $b_0<2/3$. For $0\le b\le b_0$ the one-wall reading of §8.1 satisfies
\[
 0\le p_L(b)\le C_{b_0} M b^4
       \left[(1+\beta)^{-2}+e^{-c_{b_0}N}\right]. \tag{26}
\]
This is an absolute bound on the log trace ratio of the **full theory**, with no electric-sector restriction. It allows $b$ of order one even when the bulk is on the cutoff trajectory. At fixed $b$ the area factor remains. The argument needs no assumptions about the bulk spectrum. In fact one may keep any common nonnegative bulk time-like strength if the spatial strength is $\beta$.

### 10.1 The one-dimensional projection

Write $K(A,B)$ for the spin integral of that wall **without** $D(A)D(B)$, let $I$ be the trivial spatial field and put $H=\log K$. By the rank-one expansion in §6.1, also valid as a positive definite kernel on any finite list of backgrounds,
\[
 T_b\ \ge\ P,\qquad
 P(A,B)=D(A)D(B)\frac{K(A,I)K(I,B)}{K(I,I)}.
\]
Indeed this just projects the vectors of the Gram kernel onto the vector at $I$. Write $S=T^{L-1}$, $Z=\operatorname{Tr}(T_b S)$. Order after multiplication on both sides by $S^{1/2}$ and the eigenvalue comparison give $\operatorname{Tr}(T_b S T_b S)\ge (\operatorname{Tr} P S)^2$ since the comparison is rank one. Thus
\[
 p_L(b)\le -2\log \mathbb E_b e^{-J(A,B)}
       \le 2\mathbb E_b J(A,B),\qquad
 J=H(A,B)-H(A,I)-H(I,B)+H(I,I). \tag{27}
\]
Here the pair law is exactly $T_b(A,B)S(B,A)/Z$ in the changed Wilson box. Both kernels are pointwise positive. Nonnegativity of $p_L$ is the elementary sum-of-squares inequality on the nonnegative eigenvalues of $S^{1/2}T_b S^{1/2}$. No sign of $J$ at a specified pair was assumed. Replacing $K$ by a constant would keep the much larger single-side terms. This projection removes them.

A second ingredient is the uniform fourth moment of an elementary *spatial* holonomy $P_s$ on either side under $\mathbb E_b$:
\[
 \mathbb E_b |1-P_s|^4\le C/(1+\beta)^2. \tag{28}
\]
Use (2) in a spatial direction as in §8 with the strength on that face lowered to $\beta/2$. The exponential moment of $(\beta/2)(1-\operatorname{Re}P_s)$ is at most $e^{\beta/2}z(\beta/2)/z(\beta)\le 2^{3/2}$ by integrating the gamma mean bound in §8. The fourth chord moment follows from $u^2\le2e^u$ for $u\ge0$, using the trivial bound for small $\beta$.

### 10.2 Localizing the logarithm with its derivatives

Here are the details because locality of the density alone would not imply locality of its logarithm after integration.

**PROVED, the single-site input.** Use the interior vector field of record/library/gap-vmf-lip.md §1, equations (1)–(6). For a unit-chord-Lipschitz function $\phi$ on $S^3$ and the probability tilted by $e^{F\cdot h}$, one has
$|\operatorname{Cov}(\phi,e\cdot h)|\le1/4$ for $|e|=1$. To reproduce the argument, let $k=|F|$, $a$ the ratio of the integrals of $e^{F\cdot x}$ on the unit ball and sphere with unnormalized measures. The divergence theorem gives $\mathbb E h=aF$, and $a\le1/4$ by polar integration and monotonicity of $z$. For $k>0$ set $B(x)=z(k|x|)/z(k)$, $w=(1-B)/k^2$, $V=-\nabla w+Fw$. The formula for $B$ as an average of $e^{kx\cdot h}$ gives $\Delta B=k^2B$. Consequently $\operatorname{div}(e^{F\cdot x}V)=e^{F\cdot x}$, and $V\cdot h=a$ on the boundary by differentiating $B$. Thus $e^{F\cdot x}(e-(F\cdot e)V)$ is divergence free with the required centred normal component. For $x=rh$, $u=F/k$, $e=e_\perp+c u$, the vector in parentheses equals
$e_\perp+cB(x)(u-m(kr)h)$, $m=z'/z$. In the tilted ball conditional on $r$, $\mathbb E h=m(kr)u$, so its mean squared norm is $|e_\perp|^2+c^2 B^2(1-m^2)\le1$. Apply the divergence theorem with a unit-Lipschitz extension (infimum of $\phi(h)+|x-h|$ over the sphere, then smooth by convolution and pass to the uniform limit). Cauchy–Schwarz gives the bound $a$. At $k=0$ use the constant vector $e$. Integrating the covariance along a field segment proves that one neighbour changes a spin expectation by at most $s/4$ times the neighbour's chord distance times the test's Lipschitz constant at mixed strength $s$.

For clarity, this gives the following finite comparison without any uniqueness theorem. On a graph of degree at most six let $P_i$ redraw one spin and $P$ be the uniform average, on $n$ sites. If $\ell_i(f)$ is the separate chord Lipschitz constant, then
\[
 \ell(Pf)\le [(1-1/n)I+C^t/n]\ell(f),\quad C_{ij}=(s/4)1_{\{i\sim j\}} .
\]
For a redraw, the old variable at that site disappears, the change of a different argument acts directly and through the changed kernel. This proves the inequality. The sum of the Lipschitz constants contracts by at least the factor $1-(1-3s/2)/n$ in the sense of an upper bound. For a second law differing only on update sites in $D_0$, its mean of $(P-P')f$ has modulus at most $2\sum_{i\in D_0}\ell_i(f)/n$ by sphere diameter. Telescope the means of $P^j f$ under that law, using its invariance under $P'$ and convergence of the oscillation to zero. The geometric matrix sum bounds the difference by
$2\sum_{i\in D_0}[(I-C^t)^{-1}\ell(f)]_i$. If these sites are distance at least $r$ from the support, this is at most $2\|\ell(f)\|_1(3s/2)^r/(1-3s/2)$ by the walk series. The rotations of the bonds are immaterial to this bound.

For a spatial bond $e=xy$, write $F_{e,r}(s)$ for the expectation of $u_x\cdot A_e u_y B_e^{-1}$ in the free induced graph within distance $r$ of the two sites. Set $F_{e,-1}=0$ and use $\infty$ for the whole torus. All bonds in that integral have coefficient $s$. By differentiation
\[
 H(A,B)=\sum_e\int_0^b F_{e,\infty}(s)\,ds .
\]
Cutting the graph and adding independent spins outside changes updates only at distance at least $r$. Therefore the replacement of $\infty$ by $r$ costs at most $C_{b_0}(3s/2)^r$ per bond. Telescope the resulting integrands into $G_{e,r}=F_{e,r}-F_{e,r-1}$, each separately invariant under changes of spatial gauge on either side. For $r\ge1$ the uniform bound on $G$ is $C_{b_0}(3s/2)^{r-1}$. Use $r$ up to $R=\lfloor N/8\rfloor$ when $N\ge32$. The remainder in $J$ after integration costs at most $CM b^4 e^{-cN}$ since $R\ge4$ and $3b_0/2<1$.

On a ball in this range put $A(t)_i=\exp(t X_i)$, $B(v)_i=\exp(v Y_i)$ in arbitrary gauges, $X_i,Y_i$ imaginary quaternions of norms at most one for now. The following bound is uniform in these directions and in $t,v\in\mathbb R$:
\[
 \left|\partial_t^2\partial_v^2
 G_{e,r}(s;A(t),B(v))\right|\le C e^{-cr}s^3. \tag{29}
\]
To prove it, derivatives of each fixed order in $s,t,v$ are bounded by a polynomial in $1+r$ on $[0,b_0]$. Indeed differentiating an expectation gives the expectation of the derivative plus covariance with the derivative of the exponent. The exponent and every fixed derivative are bounded by a constant times the number of edges, at most $C(1+r)^3$. Iteration gives the polynomial, uniformly even with arbitrary rotations. To get exponential decay of the mixed derivative including three $s$ derivatives, use the order-seven iterated first difference quotient in the listed directions with step $h$ (take the $s$ direction inwards). By seven integrations of derivatives it is the desired derivative averaged over the corresponding small parallelepiped and differs by at most $C(1+r)^C h$ by the order-eight bound. Its absolute value is at most $2^7\sup|G|/h^7$. Choose $h=(b_0/10)\exp[-r|\log(3b_0/2)|/9]$ when $b_0>0$. This fits the interval in either half, and both terms decay exponentially after reducing the rate. For $r=0$ the polynomial bound suffices. The first three Taylor coefficients of $F_{e,r}$ at $s=0$ are independent of the rotations: expand numerator and denominator through degree two. There are at most three bond occurrences including the test. The underlying simple graph has no cycle of length at most three, so this support is a forest. Site rotations remove its edge rotations recursively and preserve the independent Haar law. Hence the mixed derivative and its first two $s$ derivatives vanish at zero. Integrate the order-seven bound three times to get (29).

### 10.3 Spending the two curvature factors

Take a coordinate spanning tree inside a slightly larger lifted box about $e$, keeping side lengths below the periods. Gauge the tree to the identity separately on the two sides. For vertices in the ball a path from the base can be taken in fixed coordinate order with length $O(1+r)$. Each remaining link in this gauge is a loop of length $O(1+r)$ in the original field, with a filling of at most $C(1+r)^2$ unit faces by sorting the steps as in §8. A principal imaginary logarithm has norm at most $\pi/2$ times the chord distance to 1. Thus for the maximum logarithm lengths $a_A,a_B$ on the ball, (28), the triangle inequality in $L^4$ and a sum over at most $C(1+r)^3$ links give
\[
 \mathbb E_b a_A^4+\mathbb E_b a_B^4
       \le C(1+r)^{11}/(1+\beta)^2 .
\]
The choices of gauge can be made separately in each term of the telescoping sum because of its exact invariance. At $A=I$ the first derivative in $A$ vanishes for **every** $B$: constant conjugation of all $A$ links leaves the function invariant, and averaging the rotated imaginary directions gives zero. The same holds with the two sides exchanged. Consequently the rectangular difference in (27) of each $G$ is bounded by integrating (29) twice in each variable, with directions divided by $a_A,a_B$ and lengths $a_A,a_B$ (zero length gives zero). This is at most $C s^3 e^{-cr}a_A^2 a_B^2$. Cauchy–Schwarz, summation in $r$ and integration in $s$ give (26). For $4\le N<32$ one may instead cut the comparison at graph radius three, with no gauge choice. The remainder is $O(b^4)$ per edge by the comparison, and through radius three the first three Taylor coefficients still cancel by the forest argument. Increase the constant in the $e^{-cN}$ term for those finitely many values of the minimum period.

**What was gained.** The square in $(1+\beta)^{-2}$ comes from an actual single-step projection followed by separate colour invariance at both flat fields. The whole estimate is before any spectral gap assumption. For instance on cubes along a trajectory with $\beta$ tending to infinity, $b=\eta\sqrt{1+\beta}\,M^{-1/4}$ gives $p_L(b)\le C\eta^4+o(1)$ when $\beta=O(\log N)$. The interval on which this last smallness is proved still shrinks. At fixed $b$ the bound (26) is extensive, and $s/4$ times six no longer contracts at $s=2/3$.


## 11. The price of every deterministic boundary

The next obstruction is on the field itself. It explains why improving the correlation estimate in §10 will not suffice.

**PROVED.** Keep the ordinary bulk coupling $\beta$, one wall of **any** fixed strength $b>0$ and any $L\ge3$. Write $P_C$ for the rank-one comparison of §10.1 with $I$ replaced by any deterministic spatial connection $C$. There are positive constants depending only on $b$ such that
\[
 \begin{split}
 \frac{\operatorname{Tr}(P_I S)}{\operatorname{Tr}(T_b S)}
   &\le \exp[-c_b M/(1+\beta)^2],\\
 \sup_C\frac{\operatorname{Tr}(P_C S)}{\operatorname{Tr}(T_b S)}
   &\le \exp[-c'_b M/(1+\beta)^4]. \tag{30}
 \end{split}
\]
For the first bound one may take $c_b$ at least a positive constant times $b^4$ for $0<b\le1$. The loss measured by the first upper bound in (27) thus has the same $M b^4/(1+\beta)^2$ order as (26) when the exponential finite-size term is negligible and $b$ is bounded away from $2/3$ on the low side. This is a **lower bound on the cost of the projection**, not on $p_L(b)$. At fixed spatial box $p_L(b)\to0$ as $L\to\infty$ since $S/\lambda^{L-1}$ converges to the strictly positive vacuum projection, by the spectral argument in §6.

**Proof, two probability laws.** In §6.1 write $K(A,B)=\sum_G c_G f_G(A)f_G(B)$ with $c_G>0$ and $f_G$ the product of the real parts, $D$ not included. Define
\[
 \pi(G)=c_G\|S^{1/2}D f_G\|^2/Z,\qquad
 \pi_C(G)=c_G f_G(C)^2/K(C,C).
\]
These are probabilities, since the sums restore the wall kernels. By the triangle inequality in the formula for $S^{1/2}D K(\cdot,C)$ and then scalar Cauchy–Schwarz, for any bounded, strictly positive weight $w$ with bounded inverse,
\[
 \frac{\operatorname{Tr}(P_C S)}{Z}
 \le \left(\sum_G\sqrt{\pi(G)\pi_C(G)}\right)^2
 \le \mathbb E_\pi w\ \mathbb E_{\pi_C}(1/w). \tag{31}
\]

**Isolated plaquettes.** Choose at least $cM$ spatial plaquettes, with their four-vertex sets separated by graph distance at least two. For instance use a greedy selection in one orientation, deleting only a bounded number of neighbours at each choice. Denote the number selected by $n$. For each $p$ let $B_p$ consist of all spatial bonds incident to its vertices, at most 24. The $B_p$ are disjoint. Distinguish the following local patterns of the wall expansion, with no other copies anywhere in $B_p$:
* no strand, of coefficient 1,
* one traversal round $p$, of coefficient $r=4b^4/4^4=b^4/64$,
* two separate identical traversals, of coefficient $r_2>0$,
* one traversal going twice round $p$, of coefficient $r'_2>0$.

For the last two take all pairings with the indicated routing, keeping the factorial denominators. Both are possible, by matching the two strands to the next side in parallel at each corner and either swapping or not swapping at the final corner. They have strictly positive coefficients depending only on $b$. At the four corners no strand can leave the pattern. Equivalently work throughout with the temporarily labelled copies of §6.1. Write $x=\operatorname{Re}A_p,\ y=\operatorname{Re}B_p^{\rm hol}$, where $B_p^{\rm hol}$ is the upper plaquette holonomy, separate from the set of bonds. The four kernel factors from these isolated patterns are respectively
\[
 1,\qquad X=xy,\qquad X^2,\qquad Y=(2x^2-1)(2y^2-1).
\]
The last uses the real part of the square of a unit quaternion.

For a local score $j$ taking values $j_i$ on these four events and zero otherwise, let $F_j(x,y)=j_0+rj_1 X+r_2j_2 X^2+r'_2j_3Y$. If $w=\prod_p(1+\tau j_p)$ then, exactly,
\[
 \mathbb E_\pi w
   =\mathbb E_b \prod_p [1+\tau\, e^{-b H_p} F_j(x_p,y_p)], \tag{32}
\]
where $H_p$ is the sum of the actual mixed face real parts over $B_p$. To prove this expand in subsets of the selected squares. A marked square fixes every copy on its incident bonds, with no pairing to the rest. All unmarked bonds sum back to the exponential of their interactions. Dividing out the original interactions on the marked bonds gives precisely $e^{-bH_p}$. The same formula for $\pi_C$ uses both backgrounds equal to $C$ and integrates only the wall spins with their original Gibbs weight. In particular the inverse weight has the same rule with $\tau j_i$ replaced by $-\tau j_i/(1+\tau j_i)$. No assumption about the sign of a multi-wall diagram is made.

**Separating every background at once.** Choose the four scores by the coefficients of
\[
 F_j(x,y)=-(x-y)^2=-\tfrac12+2X-2X^2+\tfrac12Y .
\]
They are finite for fixed $b$, and $F_j(z,z)=0$ identically. If $|\tau j_i|\le1/2$, the inverse expansion at equal backgrounds has the first-order term zero and the rest bounded above by $2\tau^2\sum_i r_i j_i^2$ with $r_i=1,r,r_2,r'_2$. As $|H_p|\le24$ it follows that $\mathbb E_{\pi_C}(1/w)\le\exp(C_b n\tau^2)$ for all $C$. Choose $\tau>0$ small enough that the factors on the right of (32) are nonnegative. They are bounded above by $1-\tau e^{-24b}(x_p-y_p)^2$.

Given every other variable, a single spatial link on the lower square has the tilted sphere law with tilt length $k\le 6\beta+2b$. Its scalar projection on any unit direction has variance at least $c/(1+k)^2$. Here are details. Transverse variance is $m(k)/k\ge1/(4+k)$ by the recurrence in §5.1 and the bound 1 for the next ratio (or use the uniform sphere at zero). Axial variance is the variance of $s=1-h\cdot u$ with density proportional to $s^{1/2}(2-s)^{1/2}e^{-ks}$. With $a=1/(1+k)$ each of $[a/4,a/2]$ and $[a,5a/4]$ has probability bounded below by a positive constant: its integral is at least $c a^{3/2}$ and the total is at most $C a^{3/2}$ by gamma integration for $k\ge1$ and boundedness for $k<1$. Two independent draws prove the variance claim. Rotational symmetry makes the covariance diagonal in this decomposition. The lower trace $x_p$ is just such a scalar projection, while $y_p$ is now fixed. Integrate a private lower link for one square at a time in the upper product. Every remaining factor is independent of that variable as a function, so iterated conditional expectation gives
\[
 \mathbb E_\pi w\le\exp[-c_b n\tau/(1+\beta)^2].
\]
Taking $\tau$ a sufficiently small positive multiple depending on $b$ of $(1+\beta)^{-2}$ in (31) proves the second assertion of (30).

**Sharper at the flat field.** Use just $j_0=-r,\ j_1=1$. Now $F_j=-r(1-xy)$, zero at $(1,1)$. The inverse cost at $I$ is at most $\exp[2 e^{24b}n\tau^2(r+r^2)]$. On the Wilson side $1-xy\ge1-|x|\ge(1-x^2)/2$. A coordinate perpendicular both to the projection for $x$ and to the tilt vector has mean square at least $1/(4+k)$, giving a conditional mean deficit at least $1/[2(4+k)]$. Thus the negative exponent in (32) is at least $c_b n r\tau/(1+\beta)$ in magnitude, with the coefficient bounded below uniformly for $b\le1$. Choose $\tau$ a sufficiently small multiple of $(1+\beta)^{-1}$, uniformly for $b\le1$, to prove the first assertion. This finishes (30).

**PROVED, even a positive list is expensive.** In the Gram coordinates $v_C=(\sqrt{c_G} f_G(C))_G/\sqrt{K(C,C)}$ the inner products of any two deterministic unit representatives are positive since $K(C,C')>0$. A unit vector proportional to a nonnegative combination of $m$ such vectors therefore has coefficient sum at most $\sqrt m$ after normalization. By the triangle inequality applied after the map $v\mapsto S^{1/2}\sum_G v_G\sqrt{c_G}D f_G/\sqrt Z$, its captured fraction is at most $m\exp[-c'_b M/(1+\beta)^4]$. For fixed $b$ and $\beta=O(\log N)$ even a polynomial number of positive representatives misses almost everything. This claim does not cover arbitrary signed combinations or the projection onto their entire span.


## 12. Limits and checks against gapless alternatives

**FAILED at the isotropic coupling one.** There is a simple exact obstruction to using the *same prices* further. At $\beta=1$, $z<1.132$ by bounding its series as in §5.1, hence $z^3<1.5$ and $z^6<2.11$. In (9) keep the first three coefficients $1,3/4,17/64$ for $w_1$ and the first for $w_2$. This gives
\[
 w_1^2\ge\frac{1/4}{z^6}\left(\frac14+\frac{3/4}9+\frac{17/64}{16}\right)>.04,
 \qquad w_2\ge1/(24z^3)> .027.
\]
Every admissible $H$ in (10) is at least $w_1$, and $B\ge w_1+4Hw_2>.221$. Thus $\rho B>1$ with (13)'s $\rho$, even before a finite-time loss. The positive cost of repeated short excursions is already present in these terms. This does not show divergence of the exact operator sum or loss of confinement. A smaller constant in a final geometric tail estimate cannot repair this product.

**FAILED as a source of neutral decay.** Suppressing a large *individual* loop does not suppress transmission by products of small loops. The simplest failure of treating the expansion as a probability on multiple successive steps can be seen without a limit theorem. Take independent Haar $X,Y$, the ordinary fundamental characters $a=\operatorname{Tr}(XY)$, $b=\operatorname{Tr}(XY^{-1})$, $c=\operatorname{Tr}X\operatorname{Tr}Y$. Quaternion multiplication gives $c=a+b$. Each has second moment one by the coordinate variance $1/4$ and Haar invariance. Thus the cyclic product of overlaps is $(-1/2)(1/2)(1/2)=-1/8$. This is the sign example from the local 27 December scan, §11. It is why (6) and (32) use one marked operator or a trace power before taking norms. No assertion about a positive law of entire four-dimensional histories was used. At the other extreme (30) is a quantitative obstruction in the real Wilson measure with the exact exterior. Its loss persists after the time separation tends to infinity.

**ARGUED, items 82 and 83 of the brief.** The cell-sign construction in 2732 §4.9 hides an interaction from planar loops. Even without invoking the critical exponents asserted there, the algebraic reason is that the product of fair signs is invisible if a factor remains free in each block. A plane that misses one such cell in every block cannot see the reweighting. Thus the *conclusion* (25) is not a discriminator against such an extra sector. Our proof uses much more than its conclusion: the actual common one-step convolution in (1), conditional independence at alternating times in (6), and the four-link plaquette pairing in (18). A long-range product of cell signs does not have these conditional kernels. The scalar-improvement example in 2744 §14.1 concerns equality of stress two-point tables. There is no use of such a table here. In particular none of these bounds is a conclusion about a stress sign.

**PROVED, independent logical check.** Tensor the transfer matrix with an independent positive diagonal matrix with eigenvalues $1,e^{-1/N}$. This leaves normalized Wilson expectations and twist ratios unchanged. It multiplies both charged and vacuum operator norms by the same factor. But the normalized spectrum of the enlarged system contains $e^{-1/N}$ and its log trace reading acquires $2\log(1+e^{-L/N})-\log(1+e^{-2L/N})$. This is a gapless sequence at fixed lattice units. It is not a one-field Wilson counterexample. It confirms why neither a charged estimate nor a bound on a pressure *per spatial bond* establishes a neutral gap. In particular the rank-one property of a fully open step used in §10 does not pass to this tensor product.

**PROVED, the trace inequality used here.** For clarity, the trace Hölder step follows in finite dimension by taking exterior powers of a product: the product of its first $k$ singular values is at most the product of the corresponding first $k$ for each factor, by submultiplicativity of operator norm. Taking logs gives the partial-sum inequalities for decreasing lists. Consequently sums of $(x-c)_+$ obey the same order for every $c$ (maximize the initial sum minus $kc$). Integrating against $e^c\,dc$ gives the inequality for sums of exponentials, with zeros by continuity. This bounds the trace norm by the sum of the entrywise products of singular values. Apply ordinary Hölder to that sum and bound the absolute trace by the trace norm. Truncating singular decompositions passes the inequality to finite Schatten exponents by the resulting multilinear Cauchy bound, using the operator norm for bounded factors. These are the only trace product inequalities needed.

## Work checkpoint

* **PROVED on paper, not independently refereed.** The field bounds are (2), (15)–(21), (23)–(26) and the projection obstruction (30). No continuum input is used in them. The proof uses normalized real traces on SU(2). Coupling $b$ is the *coefficient of the wall plaquette*, equal to $\beta t$ in the notation of 2669, not the fraction $t$. A small bare lattice box at fixed $\beta$ is not a fixed physical box along refinement.
* **FAILED / skipped.** No neutral gap claim, no neutral cold box at physical size, no certification of the external constructions. Lean is unavailable as stipulated. The arithmetic companion [WallPrices.lean](work/WallPrices.lean) uses Init and kernel decision procedures in source, but has not been run. It encodes finite comparisons, not the analytic proof. [rationals.py](work/rationals.py) and [its log](work/rationals.log) give direct fraction calculations for the rounded series and tree prices. [prices.py](work/prices.py) and [row.py](work/row.py) are floating-point exploration only, with [prices.log](work/prices.log) and [row.log](work/row.log). The first price scan overflowed in an out-of-range scalar iteration after the 1.5 entry. The guard added to the guide records exit from its search interval at 2 and 2.3 in [prices-tail.log](work/prices-tail.log). That failure proves nothing. No numerical output supplies a proof step.
* **Open, next decision.** For charged transmission the first loss at one with these estimates is already in the excursion and overlap prices of (10), (13). For neutral transmission the first lost cancellation in §10 is the projection *before* Jensen. The exact obstruction (30) says to keep a distribution over the boundary field. A concrete next calculation is to use the exterior of a finite open strip as the comparison vector and estimate its error in the isolated-square calculation (32) as the strip grows. The open question is whether the **connected** error between two such strips can be summed without the spatial volume factor. Even a successful estimate below $2/3$ must still be carried beyond the spin comparison. Further work is warranted.


## Sources and scope of reading

**CITED, read directly.**

* Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf), §4, p. 6, definition of the gap and the problem paragraph. The opening judgment concerns that formulation.
* Sky Cao, Ron Nissim and Scott Sheffield, [Dynamical approach to area law for lattice Yang–Mills](https://arxiv.org/pdf/2509.04688), §2, Definition 2.1 and Theorem 2.3 with the conditioning argument on pp. 3–4. Credit for the layer viewpoint. Their uniform spin-correlation premise is not assumed here.
* The supplied [Wilson Yang–Mills comparators](_releases/OpenAI-YM-20261104/README.md), “What the comparators verify”, and the associated [verification notes](_releases/OpenAI-YM-20261104/NOTES.md). Read as statements of scope, without importing any existence, matching, or spectral result. No comparator was run.

**CITED, primary paper not read in full or not accessible.**

* Bergfinnur Durhuus and Jürg Fröhlich, [A connection between ν-dimensional Yang–Mills theory and (ν−1)-dimensional, non-linear σ-models](https://doi.org/10.1007/BF01222514), Theorems 1.2–1.3 via Cao–Nissim–Sheffield §2. Read the bibliographic abstract and the latter account. The proof above constructs its transfer directly.
* Kévin Rémondière, [Zenodo 25694870](https://doi.org/10.5281/zenodo.25694870), Theorem 1.1, §§3 and 6 as located by the supplied [27 December reading, §11]( _math-tools/coverage/scan-2026-12-27.md#L405 ) and [Equal-occupation detours for quaternion rotations](_math-tools/tools/equal-visits.md). The primary paper and its exact title were not retrievable here. “Equal-occupation detours” is the title of the library note. The reading raised the path cancellation issue and gave the negative cyclic example rederived in §12. No result about the one-period model, insertion probabilities or positive history expansions was imported.
* Zain Khan, [Reducing the Four-Dimensional SU(2) Yang–Mills Mass Gap to a Finite-Box Inequality](https://github.com/zainkhan20078-spec/yang-mills-mass-gap-attempt/blob/1d284b2a4f3fb6a4ffd0407a2b10fc3101ee3d98/Zain-Khan-Yang-Mills-paper.pdf), §3, Lemmas 3.1 and 3.3, via [Steklov comparison for a tilted sphere](_math-tools/tools/tilted-ball.md). The PDF was inaccessible. Section 10.2 here proves the single-site bound using the interior vector field from row 785. No Steklov result is used.

**CITED, supplied research notes read at the indicated places.** Links are to the local snapshot. Names or row numbers refer to the credits in that record, with no priority claim.

* [Findings 1–83](drafts/push/README.md), especially 1, 27, 28, 56, 82 and 83, and the opening of the [strong-endpoint yardstick](record/FINISH.md#L73), for orientation only. The old $0.816009490$ price concerns a different expansion and a different conclusion. This note does not claim to extend that neutral expansion.
* [Row 834](record/library/gap-arealaw2-opus.md#L150), §§3.3–4.4 on the conditional wall, and [row 1984](record/library/gap-dia-fable.md#L25), §§1–2 and the limits in §§3, 6, on losing relative phases. The path calculation in §§2–6 of this note uses the Wilson pairing on the whole operator.
* [Row 785](record/library/gap-vmf-lip.md#L57), Theorem V, §1 and §2 through Corollary V1, the explicit ball flux proof and the finite influence method attributed there to Dobrushin. The proof of the two needed estimates is included in §10.2.
* [Row 2669](drafts/push/2669.md#L457), §4.6, especially (4.9), for the one-wall reading and the proposed flat-spin picture. [Row 2732](drafts/push/2732.md#L268), §4.9, construction and invisible slabs. [Row 2744](drafts/push/2744.md#L39), §14.1, the two-point limitation. Only the questions and negative controls were taken from these passages. In particular there is no use of an asserted Ising critical exponent or continuum comparison.


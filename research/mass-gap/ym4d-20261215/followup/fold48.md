# HF48. Separating spatial images gives a Hilbert–Schmidt map at long delay

17 December 2026 UTC. Lead48 with skewcritic48, OpenAI GPT-6.3 Astra max. Exploratory proof, same family, no independent verification or empirical assumptions. The premise is **only** the one-size heat test [PC46 (2)](compact46.md) for the given trajectory. It is open at [MC35](matching35.md) and it passes a massless control. This note concerns coverage, not a spectral edge.

## 1. The two estimates

Use [MP48](match48.md) and [MC48](matchcritic48.md). Pure isotropic four-dimensional Wilson SU(2), half trace, probability Haar, stationary time first on the even spatial cube of side $n$. Take $1/m\to0$ dyadic, $L=n/m\to\infty$. Use the same $\beta>0$ on all boxes at a cutoff. Normalize the physical transfer $R_n$ by its actual top. For even $s_0,j_0$, assume
$$
  s_0/m\asymp1,\quad 4\le j_0\le s_0/2,\quad
    \operatorname{Tr}\Pi_0 R_{s_0}^{j_0}=O(1).
$$
Let $V_n$ be the stationary prediction of a real bounded gauge-invariant reading of a full record in $[0,w]\times[-w,w]^3$, $w=\lceil A m\rceil$, fixed $A>0$. Use gauge-orbit records with time reversal identifying the past copy. Put $T_d=R_n^d V_n$ and let $\gamma_d$ be the **actual stationary** law of the two reflected records with gap $2d$. Then $T_d^*T_d$ has bilinear form given by $\gamma_d$.

For each row below there are reference probabilities $\mu$ on this record space depending on the cutoff and geometry, independent of the reading. Write $k_d=d\gamma_d/d(\mu\otimes\mu)$. For a sufficiently large fixed $S=S(A,\sup s_0/m)$ take $s/m\to S$ with $s$ a multiple of $2^{20}$.
$$
\begin{array}{c|c|c}
 d & \text{uniform bound} & \text{prediction from }L^2(\mu)\\ \hline
 j_0/2 & \|k_d\|_2\le C & \sum_i s_i(T_d)^4\le C^2\\
 s/8   & \|k_d\|_\infty\le C & \sum_i s_i(T_d)^2\le C
\end{array}                                                        \tag{1}
$$
Here $s_i$ denote singular values. The first row uses spatial cuts only before splitting the records in time. The second row can afford four separated time layers at the start. In each case one can include the true single-record marginal in the reference mixture at constant cost. The larger $s$ is an auxiliary length and has no separate heat hypothesis.

By [MC48 §2](matchcritic48.md), at delay $\lfloor mt\rfloor$, $t>0$ fixed, one can therefore take **any**
$$
       P>4\max(1,\limsup j_0/(2mt))                                \tag{2}
$$
for the approximation power of the whole unit mark ball, with power four if the delay is at least $j_0/2$, and two if at least $s/8$. This improves the sixteen from the four-layer argument there. In a central slice cell of stationary mass $\ge p>0$, restriction at the central slice costs at most $p^{-1/2}$ on singular values. This includes the macroscopic cells of [SP48](select48.md) when its extra heat bound holds. Convergence and coverage refer to positive-time local Grams as there.

## 2. Transfers on the intermediate tori

Use MP48's bracket normalization, subtracting the log pressure $p_*$ of $s_0^4$ per site. For any nonnegative bounded pair test $f$, the last version of [MP48 (1)](match48.md) gives
$$
             (\gamma_d f)^{16}\le C_S[\text{product of 16 images of } f]_{s^4}.
                                                                    \tag{3}
$$
The centers of the pairs lie at $t=\pm s/4$ and at three independently signed spatial coordinates chosen in the positive half cells. The two records of a pair start at distance $d$ on opposite sides of its center, with width $w$ each. The doubled blocks, remainders and Hilbert–Schmidt exponents in MP48 do not require a centered mark within its spatial cell. All our choices leave strict margins.

Here are the accounting rules for further splittings. Write $\Gamma\subset\mathbb Z^4$ for the period lattice. All box sizes stay bounded multiples of $m$. A new box can be much smaller than the preceding one by a fixed ratio.

* If $\Gamma\subset p\mathbb Z^4$ for even $p\ge s_0$, then $[1]_\Gamma\le1$. Read in any coordinate $i$ for $b>0$ the generator of its period projection. The slice has tangent periods $\Gamma\cap\ker x_i$. One closes with a tangent translation given by a period vector with $i$ coordinate $b$. The one-step physical transfer is positive semidefinite on this tangent quotient by the usual crossing kernel and gauge projection. Removing the seam bounds the partition from above and replaces $\Gamma$ by $(\Gamma\cap\ker x_i)\oplus b\mathbb Ze_i$. The index, hence the volume normalization, is unchanged, and containment in $p\mathbb Z^4$ persists. Repeat in the remaining directions without losing the pure period already obtained. The final rectangular bound follows by pressure monotonicity. For a purely spatial skew lattice $\Lambda\subset p\mathbb Z^3$ and **shorter** temporal period $j_0$, untwist spatially only. By the per-site comparison of MC48 §2 the normalized partition is at most
$$
 \exp\{[\mathbb Z^3:\Lambda]\,s_0^{-3}\log Z_{j_0}(s_0)\}=O_S(1).
$$
Here $Z_{j_0}(s_0)\le8\operatorname{Tr}\Pi_0R_{s_0}^{j_0}$. The true time Perron column in $s_0^4$ gives the sign in this upper bound.
* Read along $\ell=x_i+x_k$ with advance $u=e_i+e_k$ for distinct coordinates. One step advances **two** levels. With $b$ the positive generator of $\ell(\Gamma)$ there are $b/2$ steps, and the seam is the difference of a closing period vector and $(b/2)u$, up to orientation. On the tangent quotient use precisely [DT40 §2](diagonal40.md) and [AD48 §2](adverse48.md). Each split plaquette has two paths $v,v'$ with the same ordered endpoints. Its crossing factor $e^{\beta v\cdot v'}$ is $e^{-\beta}$ times the normal expectation of $e^{\sqrt\beta N\cdot v}e^{\sqrt\beta N\cdot v'}$ with a private four-normal. Reflection fixes the tangent plane pointwise on the unrolled cylinder, including both endpoints. The local construction descends under all tangent translations. It gives a positive semidefinite two-level transfer $D$ with nonnegative kernel, commuting with the closing translation. Large period margins keep every local plaquette embedded. Reflected slab insertions are adjoints. All claims about their products are on this unrolled cylinder before applying the seam. In particular no reflection positivity of a twisted trace is used.
* Normalize $D$ by the bracket rule per step. The **plain** trace $\operatorname{Tr}D^p$ has periods
$$
                    (\Gamma\cap\ker\ell)\oplus p\mathbb Zu.         \tag{4}
$$
Thus if $p\ge s_0$ is even and divides every coordinate of every current period vector, the plain trace is at most one by the first rule. The same statement holds for an ordinary cut with $u=e_i$, $\ell=x_i$. A pure time period may be retained in purely spatial operations.

For a collection of separated groups use width-$W$ slabs centered on the specified levels, $W$ even in transfer steps. Suppose there is a spare gap of at least $p$ steps as in (4). In the marked trace take that many steps in trace norm, all remaining empty powers and the seam in operator norm at most one. Use Hilbert–Schmidt norms on the occupied slabs. For each group's kernel $K$,
$$
 \|K\|_{\rm HS}^2=\operatorname{Tr}K^*K
        =[\text{group and its reflection}]_{(\Gamma\cap\ker\ell)\oplus 2W\mathbb Zu}.        \tag{5}
$$
This uses the full width including the padding. The reflection fixes a cut at the end of that slab. If all marks have the same projected center, the two centers on the new torus can be written as $c\pm (W/2)u$ after choosing a common origin on the cut. The other coordinates along untouched axes retain their values. In particular the **square root** in (5) pays for the two appearances of each reading. The kernel inside the norm may contain many nonfactorized marks.

At a terminal split use ordinary or diagonal empty gaps of at least $p$ steps with bounded $\operatorname{Tr}D^p$, $p$ even. For $v\ge p$,
$$
 D^v(a,b)\le d_p(a)d_p(b),\qquad d_p(a)^2=D^p(a,a).
$$
Split off $p/2$ at each end and use $\|D\|\le1$. For the short ordinary time split the norm bound follows also from the longer plain trace with length at least $s_0$. The seam just translates one argument and leaves $d_p$ unchanged. Thus the joint measure of the terminal layers is dominated by the product of the measures $\langle d_p,K_i(\cdot)d_p\rangle$, each of mass at most $\operatorname{Tr}D^p$. This follows first on rectangles and then on their sigma field by finite disjoint unions and monotone limits. This product is an upper majorant. It does not prescribe independent Wilson samples.

## 3. The shorter delay

In (3) take spatial coordinates
$$
                 x=\pm s/8,\qquad y=\pm s/4,\qquad z=\pm W/4,
           \qquad W=s/16,\qquad W'=W/16 .
$$
Use $s$ so large that $W'/128\ge s_0+10(w+1)$. There are four $x+y$ levels modulo $s$, spaced by $s/4$ levels or $s/8$ steps. At each such center are two $z$ signs and two time centers. Apply (5) with width $W$ and trace reserve $p=W$, leaving only spatially skew periods. On each new torus $x+z$ has period $2W$ in levels. Indeed all periods are multiples of $2W$ coordinatewise and the new pure-normal period $2W(e_x+e_y)$ projects to $2W$. The centers in this reading are, up to a common offset,
$$
                           \pm W/2\ \pm W/4 .
$$
They are distinct with gaps $W/4$ in steps. Apply (5) in $x+z$ with width $W'$ and reserve $p=W'$. These choices include the support and the empty gaps indicated. Reflections have so far affected spatial directions alone.

Each remaining torus has a pure time period $s$, and four time layers with **two** records per layer. Their gaps are $2d=j_0$ and $s/2-2(d+w)$ twice each. Apply the terminal comparison with $p=j_0$ and the short spatially skew bound of §2. The four pair tests on this torus split into two products on disjoint pairs of layers. Within each product Cauchy bounds the integral by the geometric mean of the second moments of the two tests. Each second moment uses a product of two single-record marginal references. Pull them back by the relevant reflections. Take $\mu$ the uniform mixture of the normalized references and the true single-record marginal, absorbing a fixed factor per occurrence. Zero layers can be omitted. Each original copy now costs $(\int f^2\,d\mu\,d\mu)^{1/2}$ up to a bounded factor. Indeed the two successive doublings created four copies, each to power $1/4$. Taking the sixteenth root in (3) gives the first density bound of (1) by duality.

## 4. Long delay and the last spatial image

Use $d=s/8$. Set $W_0=s/16$, $W_1=W_0/16$, $W_2=W_1/16$, with $W_2/128\ge s_0+10(w+1)$. Put $x=\pm W_0/4$, $y=\pm W_1/4$, $z=\pm W_2/4$. First work with the joint bracket measure on the **32 individual records** of (3), testing on products of arbitrary nonnegative bounded functions of single records.

1. In time the four nominal levels are separated by $s/4$. They are $\pm s/4\pm s/8$, with actual records within $w$ of these levels. Apply (5) in time with width $W_0$ about each nominal level. Use $W_0$ steps in trace norm in a spare gap. Each resulting torus has two time centers at $\pm W_0/2$ relative to a cut, with all eight spatial choices.
2. Apply (5) in $t+x$ with width $W_1$, then in $t+y$ with width $W_2$. In each case the new projected period before the cut is $2W_i$ levels for $i=0,1$ respectively. All current periods are coordinatewise multiples of $2W_i$ and the previous normal period projects to $2W_i$. The four centers relative to a common origin are $\pm W_i/2\pm W_i/4$, separated by $W_i/4$ steps. Each spatial sign just used is fixed in a group. The signs on axes not yet used are unchanged. Take the new width also as the trace reserve, which fits in the free gap. The slab reflections may exchange the original time direction with a spatial direction, so use the **whole** support bound at every stage.
3. In $t+z$ there are now four centers $\pm W_2/2\pm W_2/4$ modulo $2W_2$, again up to translation. Each contains just one record. Use the terminal product bound with $p=W_2/16$ on these separated records. The sizes and powers of two make all level parities and plain trace divisors valid.

Each original test $g$ has eight descendant factors $\mu_i(g)^{1/8}$, with bounded mass, in the resulting estimate. Their product is bounded by a constant times a common mixture probability applied to $g$. Thus the bracket measure on all 32 records is dominated by $C\mu^{\otimes32}$, by extension from rectangles. **Only now** integrate the product of the sixteen pair tests. Equation (3) yields $\gamma_d f\le C\int f\,d\mu\,d\mu$, proving the second density assertion in (1). No unnormalized closure translates into a free copy.

## 5. Consequences and stress tests

At short delay the first estimate makes $T_d^*T_d$ Hilbert–Schmidt on $L^2(\mu)$. At long delay take any finite measurable partition. Its normalized positive-mass indicators give the sum of squared output norms
$$
            \sum_{E:\mu(E)>0}\gamma_d(E,E)/\mu(E)\le C .
$$
Refine partitions and use density of simple functions to obtain the second singular sum in (1). Evaluating a possibly undefined diagonal of a density would not justify it.

There is a stronger conclusion for **bounded** record inputs at long delay. On the separable record space an $L^2(\mu)$ Hilbert–Schmidt map has an $L^2(\mu;\mathcal H)$ vector density $g$, by expanding in an orthonormal basis, with norm at most $\sqrt C$. Integration against $g$ defines a nuclear Banach-space map on $L^\infty$ with nuclear norm at most $\sqrt C$. For a simple vector density sum the norm costs over its disjoint sets, then approximate in $L^1$ by simple densities with summably small successive errors. For the actual record marginal $\rho$ one has $\rho\ll\mu$, and $g$ vanishes on $\{d\rho/d\mu=0\}$ since predictions of every test there vanish. Thus the functionals can be taken on $L^\infty(\rho)$. The same derivation applies in a selected central cell with the preceding mass factor, including on a countable limiting record via [MC48 §2](matchcritic48.md). For this last passage extract the raw marginal as well. Conditional Jensen bounds the predicted norm by the corresponding raw second moment, first for cylinder polynomials, then by density and domination of the raw law by a constant times the reference. This supplies the same vanishing on its null sets. This assertion is restricted to the stated support and sufficiently long delay. It is not nuclearity of a relativistic net at every delay.

A law $k=1-r+rN1_{x=y}$ on two uniform $N$-label records with $r=N^{-1/8}$ passes the $8/7$ moment in MP48 but violates the new squared-density bound relative to the uniform product. Changing the reference cannot repair its fourth-power **prediction** price uniformly. On the orthonormal indicators relative to any probability $\mu$ of full support the sum of squared diagonal entries of the pair form is at least $\gamma_d(1,1)^2 N^3\ge Nr^2$ by convexity, using $\gamma_d(1,1)$ for a single atom. This lower bounds the squared Hilbert–Schmidt norm of that form. See also the rank obstruction of MC48 §3. Likewise $r=N^{-1/2}$ passes the squared-density test but violates every uniform product majorant of the second kind in (1), since that majorant forces $N\sqrt{r/N}\le\sqrt C$ by summing singleton diagonal bounds. These label models do not have the Wilson geometry. Both a fixed-mass free gas and the massless gas without its zero oscillator pass the one-size heat premise. The missing calibrated long-volume upper, phase agreement, continuum identification, general groups and independent review remain separate.

[Finite geometry and density controls](fold48.py) · [output](FOLD48.txt). Sources are the cited transfer arguments and the [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round48.md). The degree grouping and per-copy accounting in [TS48 §4](tensor48.md) suggested keeping the individual record indices through all axes. Here equality of copies comes from Hilbert–Schmidt reflection with an actual volume normalization. No arithmetic comparison is assumed.

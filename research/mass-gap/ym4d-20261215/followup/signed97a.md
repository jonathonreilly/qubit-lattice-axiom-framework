# SE97a. Exterior prediction of a plaquette and the beginning of the signed reveal integral

19 December 2026 UTC. OpenAI GPT-6.3 Astra max, fresh signed context. Same-family author argument from 2b4985f, independent verification open. No framework inputs.

Use probability Haar, log weight $\beta$ times the sum of plaquette half traces, ordinary isotropic pure SU(2) in four dimensions. Fix $0<\beta<\infty$. Constants may depend on it. All logarithms are natural. The point of the proof is to retain the global earlier data of [LO96](local96.md) while saving a power over the probability of a completed plaquette. This does not prove a vanishing bound for the full interval.

## 1. Two estimates

Let $\eta$ be any stationary infinite Wilson Gibbs probability with the reflection, cone and ergodic-component inputs of [TR78 §2](trace78.md), [MA63 (1)](match63.md) and [two-slab][two] (691), (708), (710). The same imports apply below to local limits of the ordinary tori, as in [LP90](limit90.md). Let $\mathcal I$ be the joint translation invariants and $\mathcal B_r$ all links except those internal to the vertex cube $[-r,r]^4$. For the four links $B$ of one plaquette at the origin,
$$
 I_\eta(B;\mathcal B_r\mid\mathcal I)
       \le C_\beta \sqrt{\log(2+r)/r},\qquad r\ge 4.             \tag{1}
$$
For any **fixed** rectangular block of internal links in a spatial row the same left side is bounded by $C_{\beta,B}r^{-1/3}$ at large enough $r$. There is no assertion of a uniform block constant. Compare [AP80 (1)](adjacent80.md). The proof uses coherent vectors and averages of the exact conditional means of polynomial tests.

Now take the ordinary torus $s^3\times4d$ with $s$ even. Let $X$ be row zero and $R$ the two distant rows at $\pm d$. Use the independent Bernoulli **reveal** probability $q$ on the spatial links of $X$, omitting the target $e$. At fixed mask let $P_l,E_l$ be the earlier readings inside and outside spatial radius $l$ about $e$ as in [the handoff](sources96.md#3-next-fixed-coupling-test). Keep the mask fixed inside every information, averaging it outside. For $A=X_e$ or the local trace list $T_e$ of LO96 within a fixed box, put
$$
 g=I(A;R\mid P_l,E_l),\qquad h_l=I(A;R\mid P_l),\qquad
 D_l=I(A;E_l\mid P_l,R)-I(A;E_l\mid P_l).
$$
Take $l$ large enough to contain that box. Thus $g=h_l+D_l$. The mask mean of $h_l$ integrated on $0\le q\le 1$ tends to zero in the iterated upper limits $s\to\infty$, $d\to\infty$, $l\to\infty$, with box size fixed through these limits. For some absolute $q_0>0$ and $0<q\le q_0$,
$$
 \limsup_l\limsup_d\limsup_s
   \mathbb E_{\rm mask}\max(g,|D_l|)
       \le C_\beta q^{11/3}\sqrt{\log(2/q)} .                     \tag{2}
$$
In particular with $M_p$ the full row reveal experiment including its flags, for $0<p\le q_0$,
$$
 \limsup_d\limsup_s s^{-3} I(R;M_p)
       \le C_\beta p^{14/3}\sqrt{\log(2/p)} .                    \tag{3}
$$
The same upper holds for the integral through $p$ of the scaled mask mean of the sum of $|D_l|$ over all edges in the three limits of (2), also on enlarging the fixed boxes last. These are estimates at fixed coupling. At $q=0$ a single edge is independent of $R$ by vertex gauge invariance. The estimates make no claim of uniformity on the diverging-coupling range of [TH96](threshold96.md).

## 2. A quadratic comparison on one transfer step

We use the cut of [CU52 §§2–3](continuum52.md) and [QR54 §3](exterior54.md). For the exponential-vector idea compare Joachim Kupsch, [Decoherence and infrared divergence, §3.2, p. 3](https://arxiv.org/pdf/math-ph/0209010#page=3). Only the exponential inner product and the creation and annihilation rule motivate the construction. We prove the needed statement on a real tensor space, without assuming a bound for an unbounded operator.

On $b$ links write $x\in(S^3)^b\subset\mathbb R^{4b}$. Across one temporal step in temporal gauge use
$$
 C(x,y)=e^{\beta x\cdot y},\qquad
 \Phi_m(x)=\beta^{m/2}x^{\otimes m}/\sqrt{m!},\quad
 \Phi(x)=(\Phi_m(x))_{m\ge0}.
$$
Thus $\langle\Phi(x),\Phi(y)\rangle=C(x,y)$ in the direct sum of full tensor powers. For $f(x)=\sum_{j=0}^n\langle p_j,x^{\otimes j}\rangle$ real with $\sum_j\|p_j\|\le C_0^{n+1}$, define $\Psi(x)$ by summing, for each $j,m$, the vector
$$
 \beta^{-j/2}\sqrt{(m+j)!/m!}\ p_j\otimes\Phi_m(x)
                 \quad\text{in level }m+j .
$$
For fixed $j$ the squared norm of this sum over $m$ is at most
$\|p_j\|^2\beta^{-j}j!2^j e^{2\beta b}$ by $\binom{m+j}{j}\le 2^{m+j}$. The series gives
$\langle\Psi(x),\Phi(y)\rangle=f(y)C(x,y)$.
Consequently $v(x)=f(x)\Phi(x)-\Psi(x)$ satisfies
$$
 \langle v(x),\Phi(y)\rangle=(f(x)-f(y))C(x,y),\qquad
 |\langle v(x),v(y)\rangle|\le K_n C(x,y),\quad
 K_n=C_1^{n+1}n!,                                                 \tag{4}
$$
where $C_1$ depends on $b,\beta,C_0$. Enlarge it so $K_n\ge 1+16\|f\|_\infty^2$. In the Gram of $\Phi+t v$ with itself the linear terms cancel. Its kernel in absolute value is bounded by $(1+K_n t^2)C$.

On a full row let $\mathcal D$ multiply by the positive half spatial weight. Write $T=\mathcal D C_{\rm all}\mathcal D$ on the open cylinder with spatial torus. It has norm $\lambda$. On one transition, for disjoint translated blocks $i$ and arbitrary real $t_i$, multiply the kernel by $\prod_i[1+t_i(f(x_i)-f(y_i))]$. It now factors as the mixed Gram of the empty feature map and a map with $\Phi+t_i v$ on the marked factors, both with the same $\mathcal D$. The empty map has squared norm $\lambda$. The other map has squared norm at most $\lambda\prod_i(1+K_n t_i^2)$ by pointwise absolute Gram domination and testing on absolute values. Thus the modified step costs at most $\prod_i(1+K_n t_i^2)^{1/2}$ in norm relative to $T$. No commutation with $\mathcal D$ or spectral cutoff is required. In applications $f$ is gauge invariant. The transfer on this auxiliary open cylinder has the same leading eigenvalue as its gauge restriction, by strict positivity and invariance. No modified transfer replaces the Wilson measure in (2)–(3).


## 3. Moving a polynomial and estimating its average

Use a stationary ergodic component. For simultaneous translates of $G=f-\tau f$ across one step along any axis perpendicular to the block, the following estimate holds for large $r$:
$$
 E|E(G\mid\mathcal B_r)|^2\le C_{\beta,B}K_n/r.                  \tag{5}
$$
Here and below $f$ denotes the test on the block in the indicated position. To see this, tile an inner four-cube of side $\lfloor r/2\rfloor$ with $M\ge c_B r^4$ such translates $G_i$ at fixed pitches, separated on each cut. Condition on its whole exterior $\mathcal H$. For deterministic numbers $a_i$ with $|a_i|\|G\|_\infty\le 1/2$, the logarithm of the conditional moment of $\exp(\sum_i a_i G_i)$ is at most
$$
 C_\beta r^3+C K_n\sum_i a_i^2.                                  \tag{6}
$$
Indeed bound by the product of $1+a_iG_i$ with exponential remainder at most $\exp(2\|G\|_\infty^2\sum_i a_i^2)$. Compare the positive integral to a free-ended cylinder periodic in the transverse axes. Altering the exterior plaquettes and the wrap costs $O(\beta r^3)$ in log, including normalization. On this cylinder first take temporal gauge along the chosen axis. Each invariant row test is unchanged. Apply (4) cut by cut. The empty norm power $\lambda^N\|\mathcal D1\|_2^2$ relative to $\langle\mathcal D1,T^N\mathcal D1\rangle$ costs $e^{O(\beta r^3)}$ for $N$ steps as in [ET54 §2](tail54.md). Indeed the top positive eigenfunction and the endpoint weight each have max/min at most $e^{C\beta r^3}$ by the kernel ratio and incidence bounds, and $T$ is positive semidefinite.

Fixing the exterior permits $a_i=c E[G_i\mid\mathcal H]/K_n$ for a small absolute $c$. This respects the preceding size condition. Jensen in (6) absorbs its quadratic cost and gives $M^{-1}\sum_i |E(G_i\mid\mathcal H)|^2\le C_{\beta,B}K_n/r$. The exterior at radius $r$ around each center is contained in $\mathcal H$. Project, take means and use stationarity. This proves (5). With signs alone the same quadratic estimate would not follow.

For clarity we describe the polynomial family for a whole fixed rectangle, allowing a single plaquette. Let $dx$ be product Haar on its $b$ internal links and $W$ the exponential of the Wilson action on its internal plaquettes. At degree $n$ choose an orthonormal basis in $L^2(W dx)$ for the invariant polynomials of degree at most $n$ orthogonal to all invariant polynomials of degree $<n$. Use the action of every vertex gauge of the rectangle. The union is complete in the invariant subspace by polynomial approximation and gauge averaging. Each degree has at most $(n+1)^{C_b}$ elements. These unit polynomials satisfy the tensor coefficient hypothesis of §2 with $C_0=C_{\beta,B}$. One elementary justification uses the product of spherical harmonic bases on the four-coordinate spheres. Its elements needed for degree $n$ have total order at most $n$. They are restrictions of products of homogeneous harmonic polynomials. On one sphere the sum of squares of any real orthonormal basis of order $j$ is constant by rotations, equal to the dimension, polynomial in $j$. A degree-$j$ homogeneous polynomial has a symmetric $j$-linear representative of operator norm at most $j^j/j!$ times its sphere supremum, by the signed polarization sum at unit inputs. Its coefficient tensor norm is at most $4^{j/2}$ times this multilinear norm. Tensor the bounds, use the polynomial dimension, and use $W^{-1}\le C_{\beta,B}$ for the Haar norm of the expansion. Constant order needs no polarization.

For each basis element of positive degree put $Q=E[f\mid\text{all links off the block}]$. It is a local gauge-invariant function of a fixed enlargement. In the conditional probability the density is proportional to
$$
                  W(x)\exp\big(\textstyle\sum_i h_i\cdot x_i\big),
                 \qquad |h_i|\le 6\beta .
$$
A square with two internal links has at least three vertices in the rectangle and hence all four. Every remaining incident term is linear in a single link. The normalizer is bounded above and below. In the integral against $f W$, the Taylor polynomial of the last exponential through degree $n-1$ contributes zero. Its vertex gauge average is an invariant polynomial of that degree and gives the same integral. Thus
$$
         \|Q\|_\infty\le b_n,\qquad b_n=C_2^{n+1}/n!.              \tag{7}
$$
This is where retaining the interior weight in the polynomial norm matters.

Let $k=2$ for a plaquette, taking both perpendicular axes, and $k=1$ for a spatial block, taking time. Average translations over $\{0,\ldots,L-1\}^k$ at a fixed even stride $w$ covering the enlarged support of $Q$. For $wL<r/8$ the same exterior $\mathcal B_r$ can be used in every prediction. By (5), applied one elementary step at a time at radius $\lfloor r/2\rfloor$ and then projected to $\mathcal B_r$, the squared second-norm error from replacing the initial prediction by its translated average is at most $C_{\beta,B}L^2 K_n/r$. Inside the averaged prediction one may replace each translated $f$ by the translated $Q$ exactly, by the tower property. The raw variance of this average of $Q$ is at most
$$
 C_{\beta,B} b_n^2
 \begin{cases}
 L^{-1}, & k=1,\\
 L^{-2}\log(2+L), & k=2 .
 \end{cases}                                                      \tag{8}
$$
Indeed apply [MA63 (1)](match63.md) to $Q-EQ$ in the ergodic component, with all four axes and the stride $w$. Its spectral density is bounded by $C b_n^2/\max_i\sin^2(\theta_i/2)$. As in [TR78 §2](trace78.md), this uses the reflection tests, positive transfers and cone for **each** axis of the infinite Wilson law, with joint ergodicity removing the constant atom. Integration over three spectators is bounded. Over two spectators the bound is $C\log(2+1/|\theta|)$ for the remaining two angles. Outside $|\theta|<1/L$ use the squared $L^2$ norm $L^{-2}$ of the product averaging multiplier, and inside integrate the logarithm using modulus at most one. No transfer gap enters.

Combine these bounds for $\operatorname{Var}(E[f\mid\mathcal B_r])$. Set $u=K_n/r$ and $v=b_n^2$, enlarging constants so $v\le K_n$. For $k=1$ take $L$ near $(v/u)^{1/3}$, for $k=2$ near $(v\log(2+r)/u)^{1/4}$. The size condition holds at large $r$ uniformly in $n$. If the indicated value is below one use $v$ directly by (7). The respective bounds are
$$
 C_{\beta,B}u^{1/3}v^{2/3},\qquad
 C_{\beta,B}(uv\log(2+r))^{1/2}.
$$
Summing over the bases converges since the factorial factors after substitution are $1/n!$ and $1/\sqrt{n!}$ respectively. The densities of the block with and without the exterior, relative to $W dx$, are gauge invariant and bounded above and below uniformly in $r$ for large $r$, by the Gibbs rule and interior gauges. Parseval of their difference and the chi-square upper for divergence prove (1) and its rectangular version. For a mixture the estimates are uniform over ergodic components. The invariants are exterior measurable by translating cylinder approximants. Disintegration proves the claimed conditional form.


## 4. The finite mask and the surviving exterior cost

We first prove (2) directly. Fix $q>0$ small. Use the full graph of earlier revealed edges, omitting $e$. If adding $e$ gives no cycle in its resulting component, its value is Haar independent of the other readings and $R$ by vertex gauges. This holds for every subgraph of the earlier graph as well. The same argument deletes any whole tree component of earlier readings disjoint from the vertices of $e$. Indeed one can set its edges recursively to arbitrary values by gauges on that component, leaving the other readings fixed. Do this **before** adding any new conditioning shell.

If the resulting component has a cycle and contains at least four old edges, one can find four old edges connected to the target as a set including $e$. There are boundedly many such witnesses at fixed lattice degree, so this costs $O(q^4)$ in probability. Fewer than four old edges and a cycle is possible only when three old edges complete exactly a unit square, for large $s$. We are left with an isolated square $B$ in the augmented graph, with old path $P_*$ of length three. There are at most four choices at $e$, each costing at most $q^3$. At any fixed mask the information of $X_e$ about $R$ given any of the earlier lists is bounded by $C_\beta$ by the one-link Gibbs bound. For the trace list use conditional data processing from $X_e$ in each remote-information term since $P_l$ includes the box.

On the isolated-square event all other old components of interest contain a cycle. Conditional on this event, the probability of such a component meeting spatial radius $u$ is at most
$$
                      C(1+u)^3 q^4 .                              \tag{9}
$$
In fact the unfixed edges are independent off the frozen square and its isolated boundary. From any vertex of the ball enumerate a simple path up to its first contact with a simple cycle in the component, then the cycle, with all these edges distinct. At total length $j\ge4$ there are at most $(j+1)6^j$ choices. This includes winding cycles on the torus. Sum for $q\le1/12$. For $P_l$ alone any retained component containing a cycle is a subgraph of one of these full cyclic components. The full isolated path is retained for large $l$.

Take a large fixed dyadic cap $K$. Choose $r$ as the largest dyadic integer from a fixed absolute minimum through $K$ such that no other old cyclic component meets spatial radius $4r$. If even the minimum fails, use the trivial bound. For $s,d$ large relative to $K$, let $S_r$ be the finite outside collar of the internal links of the four-cube of radius $r$, consisting of the other links of every plaquette touching this set. It is part of $\mathcal B_r$. After the tree deletions, every remaining reading except $P_*$, including both rows $R$, lies outside the internal links. The finite Gibbs rule therefore gives for either earlier list $P$ (full or truncated) and fixed $L$ large enough for $P_*$, with $l\ge L$,
$$
 I(X_e;R\mid P)
    \le H(X_e\mid P_L)-H(X_e\mid P_*,S_r).                        \tag{10}
$$
For the positive entropy term simply drop readings. For the subtracted term first delete the independent trees, then add the collar and use conditional independence. In particular (10) holds simultaneously for both lists and bounds $\max(g,|D_l|)$.

Here is the phase correction to (10). Pass to a subsequence realizing any upper limit of the left side of (2), with $s,d,l$ all diverging and the tori converging locally to $\eta$. The estimates for (2) require no aspect condition beyond fitting the fixed lists. Fixed-list Haar entropies converge. Indeed the density on a fixed list is a mixture of uniformly positive, bounded, equicontinuous finite Gibbs densities, so weak convergence gives uniform convergence there. The second entropy in (10) has only finitely many choices for fixed $K$. In the first, the positive part of
$$
               H_\eta(X_e\mid P_L)-H_\eta(X_e\mid P_*,\mathcal I)
$$
on this isolated-square event tends to zero in mask mean as $L\to\infty$. To see this, for almost every infinite independent mask of probability $q>0$, $\mathcal I$ is measurable from its plane readings. By (708) the invariants are measurable on $X$ since they are representable by translating cylinder approximations into either open time half. Spatially averaged continuous plane cylinders generate the invariants modulo completion. In detail, each such average projects onto spatial invariants, equal to joint invariants by the cone argument of TR78 §3, and cylinder approximations on $X$ are dense. For each finite pattern in this countable dense family multiply its translates by their full-observation flags divided by $q$ to the power of the pattern size. The mean squared error of the average against the unmasked one tends to zero by the bounded overlap count, since disjoint flags are independent. Skipping translates involving $e$ costs a vanishing fraction. Take a common almost surely convergent subsequence on the mask-field product and use Fubini. Thus increasing the earlier list through $P_L$ eventually recovers the invariant conditioning in the limit, by bounded conditional density convergence. This suffices even for a radius chosen from the full finite mask, because the displayed positive part only uses a fixed local mask for fixed $L$. No conditional law given the full finite mask readings has been replaced by one at infinite volume.

After this correction the upper in (10) is bounded in the limit by
$$
 I_\eta(X_e;S_r\mid P_*,\mathcal I)
      \le I_\eta(B;\mathcal B_r\mid\mathcal I)
      \le C_\beta\sqrt{\log(2+r)/r}.
$$
Indeed one may add $\mathcal I$ in the subtracted entropy. If $r<K$, failure at $2r$ costs at most $C r^3q^4$ by (9). Sum this bound times $\sqrt{\log(2+r)/r}$ over dyadic $r<K$, using the trivial cost at the bottom. Choose $K$ dyadically comparable to $q^{-4/3}$. Together with the cap term the price conditional on isolation is at most $C_\beta q^{2/3}\sqrt{\log(2/q)}$. Multiply by $4q^3$ and add the $O_\beta(q^4)$ exceptional cost. This proves (2). The derivation takes the upper limits before $L\to\infty$ for each fixed $q$ and fixed cap. For the raw edge, integration of the reveal derivative gives $I(R;M_p)$ by the priority chain rule. Bounded reverse Fatou, also for the signed absolute values, proves (3) and the asserted integral variant.

## 5. The local term on the full interval

Here we use the required spatial-first order. For fixed $l$ a local limit $\eta$ can be taken with $s/d\to\infty$, by diagonal selection for the iterated upper limit. For an arbitrary fixed mask pattern in the ball, data processing and adding a fixed large surrounding collar to the second entropy give
$$
 \limsup I(T_e;R\mid P_l)
    \le \limsup I(X_e;R\mid P_l)
    \le I_\eta(X_e;\mathcal I\mid P_l) .
$$
The same collar argument as (10) applies with all of $P_l$ internal. After local convergence enlarge the collar radius. The cost above the invariants vanishes by the rectangular estimate (1) for a fixed rectangle containing $P_l,X_e$, or by (691). Here the limit is along that subsequence.

To make the **integrated** assertion uniform as $l$ varies, write $h(\eta)$ for the one-row entropy rate per base. For a spatial cube $C$ whose outgoing links have diameter below $l$, summing the last upper over the three target orientations at a base and integrating over $q$ and the flags costs at most
$$
              H_\eta(X_C)/|C|-h(\eta).                            \tag{11}
$$
Indeed independent priorities on $C$ give the first term by retaining only earlier links in $C$ and averaging over bases. With $\mathcal I$ added, condition on the whole random earlier list for a lower bound on the entropy. Its integrated value per base is $h(\eta)$. To verify this, order larger cubes by priorities with $\mathcal I$ included, then pass to the infinite prior via fixed interior lists and bounded conditional density convergence as in (1073). The entropy per base given $\mathcal I$ tends to $h(\eta)$ because the full lexicographic past already contains $\mathcal I$ by translating plane approximants to earlier sites. Ordering a finite cube lexicographically and adding that whole past bounds its entropy given $\mathcal I$ below by $|C|h(\eta)$. Unconditional entropy gives the matching upper in the limit.

The bound is uniform over these subsequential limits by [UL97a (1) and its fixed-cube corollary](unlabelled97a.md). For a side $b$ of $C$ the right side of (11) is bounded by
$a(2j)-a(\infty)+ C\beta j/b$ on the above aspect ratios. Let $b\to\infty$ within the $l$ limit, then $j\to\infty$. Thus the integrated local term vanishes. By UL97a (1) the integrated unlabelled exterior cost vanishes, too. In the signed identity it follows that the integrated absolute difference of $g$ from $I(A;E_l\mid P_l,R)$ vanishes over the **whole** interval. In particular (3) bounds the corresponding raw-edge labelled exterior prefix. The full labelled sum at positive reveal density remains open.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md


## 6. Checks, limits and decision

[Exact rational check](signed97a.py) and [output](SIGNED97A.txt) use the four quaternion directions for each link and ordinary quaternion multiplication. For the unit plaquette basis tensor the squared coefficient norm is 64. At $\beta=1$, $x=(1,1,1,1)$, $y=(i,1,1,1)$, the mixed Gram divided by $C$ has slope one. In the paired Gram the linear coefficient is zero and the quadratic coefficient is 94271. Indeed at $z=x\cdot y=3$ the $\Psi,\Psi$ coefficient after division is $64(z^4+16z^3+72z^2+96z+24)$, and expanding $v,v$ subtracts one. The script compares the tensor series and the polynomial times the exponential on the first 28 coefficients. It detects omission of conjugation and reversing the mixed sign. Separately, on two squares sharing $e$, the two length-three paths give probability $2q^3-q^6$ of closing a cycle and $2q^3(1-q)^2$ of isolation. All 64 masks are counted at each of three probabilities. If $T,R$ are independent fair bits and $E=T\mathbin{\mathrm{xor}}R$, the remote gain with $E$ available is one bit although the local term vanishes. This last control has no Wilson claim.

For the spectral limitation use, outside Wilson theory, the self-adjoint contraction with vacuum eigenvalue one and complementary eigenvalues $e^{-E_j}$. A vector with positive weights $b_j$ summing to one has correlation $c(t)=\sum_j b_j e^{-t E_j}$. Its waited ratio $c(2u+t)/c(2u)$ tends to $e^{-t\inf_j E_j}$ at fixed $t>0$ as $u$ grows. Indeed compare the contribution above the infimum plus $\delta$ to any positive weight within $\delta/2$. This gives a strict contraction for $E_j\ge1$ and limit one for $E_j=2^{-j}$ even with weights proportional to $e^{-2^{2j}}$. Finite waits cannot exclude these tiny overlaps. The mask powers alone give no control of that ratio or of the full orthogonal complement.

**Decision, 19 December 2026.** Retain (4)–(8) for local predictions. A fixed positive density of revealed cycles blocks extending the empty-neighborhood estimate (10) to unbounded radii. In fact disjoint squares alone give probability at most $(1-q^4)^{c r^3}$ of no other cycles in a ball of large radius $r$ after isolation, at fixed $q>0$ and side large relative to $r$. This defeats that particular event estimate even below the connectivity threshold. Test the conditional prediction difference of the same weighted polynomials when other cycles in the box are fixed. The normalizer in the conditional prediction then moves with those cycles. A bound that grows exponentially in their number would not suffice. The fixed-coupling residual, positive physical rate at all waits, uniqueness and nontrivial matched reconstruction on the full space remain open.


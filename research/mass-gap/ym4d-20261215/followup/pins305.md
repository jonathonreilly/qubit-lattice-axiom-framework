# PP305. Fixed physical separation after hard pins on Wilson rows

31 December 2026 UTC. Working proof using [DB305 §§1–5](dense305.md), the time dilution argument in [UL304 §2](uniform304.md) and the joint upper [PR176i (1)](perimeter176i.md). [Finite controls](pins305.py). No independent verification. A different issue from (2) of DB305 is that a specified prefix can have arbitrarily small probability.

## 1. Uniform in the pin, without a random observation time

Use DB305's stationary pure isotropic four-dimensional Wilson SU(2) law with integrated time links, both spatial halves, probability Haar and the actual Perron divisor. Let $m\to\infty$ be inverse spacing, $\beta\asymp\log m$, $M/m\to A>0$, $s\ge2M$. Fix $0<\alpha<1/2$. At time zero prescribe **any** $k\le m^{1/2-\alpha}$ distinct spatial links, to **any** values $x$. At time $M$ read all internal links $B_M$ of one cube of side $1\le\ell\le\beta^{1/10}$ steps as in DB305. With continuous conditional kernels,
$$
 \boxed{\quad
 \sup_x H^2(\mathcal L(B_M\mid x),\pi_B)
             \le C(\ell^5\beta^{-1/2}+\ell^9/\beta)=:\epsilon .
 \quad}                                                            \tag{1}
$$
The constant is independent of the locations, values, cutoff and side for sufficiently large $m$ along the stated scaling. The bound also holds for any mixture of these pins on a given set of links. For the analogous $K$ separated traces of TA305 with $K\ge1$, the right side may instead be $C K\beta^{-6/5}$ at the largest radius there.

We first remove a possible time spike. The exterior density after fixing the $k$ links is bounded by $e^{C\beta k}$ relative to the original exterior law. Indeed the conditional density of the links given everything else, and their unconditional density, lie between $e^{-C\beta k}$ and $e^{C\beta k}$ against product Haar by bounded plaquette incidence. Use Bayes and increase $C$. In particular the density $h$ of row one relative to $\pi$ has second norm at most $e^{C\beta k}$. For any row function $|F|\le1$ and integer $t\ge2$ the expectation after pinning is
$$
 u(t)=\langle h,P^{t-1}F\rangle=\int_{[0,1]} \lambda^{t-1}\,d\sigma(\lambda),
                   \qquad \|\sigma\|_{\rm TV}\le e^{C\beta k}.
$$
This uses Markov continuation after time one and the spectral theorem. No bound on the density of a whole prescribed row is used.

On $|t-M|\le M/2$ approximate $u$ by a real polynomial $p$ of degree $n=\lceil C_1(\beta k+\log m)\rceil$ with error at most $m^{-3}$. Indeed the same integral is analytic on the disk of radius $3M/4$ about $M$ for large $M$, with modulus at most $e^{C\beta k}$ there. Ignore the zero eigenvalue. Use the Taylor series and a geometric tail of ratio $2/3$. Write
$$
        T(\theta)=p(M+(M/2)\cos\theta),\qquad H=\sup_{\theta\in\mathbb R}|T(\theta)|.
$$
Multiplying the Laurent polynomial in $z=e^{i\theta}$ by $z^n$ and using the maximum principle inside the unit disk and its reciprocal gives $|T(\theta+i y)|\le H e^{n|y|}$. Cauchy on circles of radius $1/n$ gives first and second derivative bounds $CnH,Cn^2H$. Since $T'$ vanishes at both $0,\pi$, division by $\sin\theta$ gives
$$
    \sup|p'|\le C n^2 H/M,\qquad
    \sup_{|t-M|\le M/4}|p'|\le C n H/M.
$$
Every point has an integer within one in the approximation interval, where $|p|\le1+m^{-3}$. Since $n^2/M\to0$, this gives $H\le2$ eventually. Consequently at every integer in $[M,M+N]$, $N=\lfloor M m^{-\alpha/2}/n\rfloor$, the expectation differs from $u(M)$ by at most $C m^{-\alpha/2}$, uniformly even over the test $F$. This last uniformity gives total variation.

Use the mixture of translated pinned laws observed at times spaced by $C_2 R$ in that window, $R=\lfloor\beta^{1/6}\rfloor$ for the cube, taking $C_2$ sufficiently large. For traces use $C_2 L$ from TA305 instead. The number $J$ of observations satisfies $J/(1+k)\gg\beta^a$ for **every fixed** $a$ in the sense that the ratio to $\beta^a$ tends to infinity. This follows from $m/(1+k)^2\ge c m^{2\alpha}$. For each chart rectangle of longer side $u$ and every fixed moment order $q$, the normalized $q$th powers $Y_i$ of its chords divided by the scale $(u/\beta)^{q/2}$ are bounded by $B_q=2^q\beta^{q/2}$. Their unpinned mixed products over subsets cost $C_q$ per factor by time disjointness of the thickened boxes and PR176i. Expanding $e^{Y_i/B_q}\le1+(e-1)Y_i/B_q$ in the product and using the exterior density bound gives
$$
       J^{-1}E_x\sum_i Y_i\le(e-1)C_q+C\beta k B_q/J .
$$
Here Jensen is applied to the exponential of the sum. Thus all the required moment bounds hold under the translated mixture. Its Gibbs law in each chart stays unchanged, as the pin lies outside. The integration by parts and the uncut, nonadjacent divergence cancellation in DB305 §§3–5 therefore give the same conditional Hellinger estimate there. For the trace option use WH304 as in TA305 §3. Convexity gives the asserted bound on the mixture's reading against $\pi_B$. Its total variation distance from the reading at exactly $M$ is at most $C m^{-\alpha/2}$ by the uniform time estimate. Use $H^2\le2\,{\rm TV}$ and the triangle inequality. This proves (1).

## 2. Simultaneous histories on both ends

For the cube fix $0<\gamma<1/10$, $\ell\le\beta^{1/10-\gamma}$, and take $j\ge1$ chords preceding the next block of chords at the observing end. Use DB305's coordinate tree and assume these $j$ chord loops lie in a subcube of side at most $Cj$ at the root. They can be neighboring cycles sharing links. Let $D$ be their rooted quaternions, $Y$ any reading of the remaining rooted chords. Write $z$ for their $3j$ scaled imaginary coordinates on the all-positive real chart. Take
$$
 1\le j\le(\log\beta)^{1/2-\tau},\quad 0<\tau<1/2,\qquad
 T_0=(\log\beta)^2,\qquad r=\beta^{-4\gamma/(3j+1)}.
$$
Define a bad history at the observing end by departure from the positive chart, $\|z\|_\infty>T_0$, or stationary density of $z$ in that chart below $\sqrt r$. Use Lebesgue density in these **scaled** coordinates. There is no lower bound on the probability of an individual pin. Then at every other history, if the opposite end reveals any portion of its $k$ links followed by any block $X$ of the remaining ones, the conditional maximal correlation satisfies
$$
 \boxed{\quad
       c(X,Y\mid\text{opposite prefix},D)^2\le C^j(1+j)\sqrt r .
 \quad}                                                           \tag{2}
$$
This is uniform in the opposite values. One can first reveal both full spanning trees when the $k$ links are taken instead as rooted chords of **one** source cube containing its coordinate tree, with the union of all needed source loops using at most $k$ links in the pin budget. Indeed holding one root fixed in each row changes the full tree transitively and preserves these rooted lists, exactly as in DB305 §6. The laws of the rooted readings are independent of the full tree values. A rooted pin by itself is a mixture of raw pins on the support, by compact disintegration or continuity in the tree coordinates. For several roots joined by already observed paths see §4 for the case of tree histories.

To prove (2) compare the joint laws of $(D,Y)$ after a full pin $x$ and without it. It suffices to take for $Y$ the entire remaining list. In the chart let $p_x(z),p(z)$ denote the two finite measures on $Y$ per unit volume of $z$. By (1) and data processing,
$$
             \int H^2(p_x(z),p(z))\,dz\le \epsilon .
$$
Both measure-valued densities have first derivatives in each scalar coordinate bounded in total variation norm by $C^j$ on $\|z\|_\infty\le T_0+1$. Here is the reason for the scaling. Given all other links the single-link Haar density is $e^{\beta U\cdot y}/Z(U)$, $|U|\le6$. It is bounded by $C(1+\beta |U|)^{3/2}$ by the cap argument of [CA304 (1)](channels304.md), and by this same bound times $e^{-\beta|U||y-y_*|^2/2}$ about its maximizer. A unit tangent derivative multiplies it by at most $\beta|U||y-y_*|$, so the derivative is bounded by $C(1+\beta|U|)^2$ (zero field is constant). For a joint conditional density, take this link last, multiplying by the marginal density of the others. That marginal is bounded by $(C\beta^{3/2})^{j-1}$ by successive conditional mixtures. Hold the tree and every other link fixed. The coordinate changes to rooted chords are Haar isometries. Each scaled-coordinate Jacobian is $c\beta^{-3/2}/\sqrt{1-|z_b|^2/\beta}$ and its logarithmic derivative is bounded on the stated chart, where the coordinate map costs $O(\beta^{-1/2})$ in derivative norm. Integrate all remaining links, retaining $Y$ which does not use any of the $j$ varied chords. This proves the derivative bound even after the remote pin. Smooth conditional versions exist at finite cutoff.

Compare $z$ to its neighbors in a coordinate cube of radius $r$. The two changes in squared Hellinger distance are bounded separately by the corresponding first-norm changes. The triangle inequality and averaging the middle comparison give
$$
        H^2(p_x(z),p(z))\le 3\epsilon/(2r)^{3j}+C^j j r
                            \le C^j(1+j)r .
$$
For positive masses, normalizing both measures costs at most a factor four in squared distance divided by the mass of $p(z)$. This follows by comparing both square roots first at the same denominator and bounding the difference of their norms. Thus outside the bad history, every conditional law of $Y$ given $x,D$ is within squared distance $C^j(1+j)\sqrt r$ of the same reference. The assertion persists under every mixture over $x$, including its updated posterior given $D$. For two independent draws of $X$ in the conditioned law, the two conditional expectations of a test $F(Y)$ have squared difference at most twice the pairwise squared Hellinger distance times the sum of the conditional second moments. Average and divide by two to bound the variance of the conditional expectation for any centered unit $F$. This proves (2) with an enlarged constant.

## 3. Which law pays for exceptions?

The stationary probability $p_*$ of a bad observing prefix is at most
$$
      p_*\le (2T_0)^{3j}\sqrt r+C_q j(\sqrt{1+j}/T_0)^q                 \tag{3}
$$
for each fixed $q\ge1$. Integrate the density floor over the box and use PR176i path sorting for the other exits. Both (2) and (3) tend to zero, since $j^2\log\log\beta=o(\log\beta)$. The bounds permit a union over all such preceding sizes up to the displayed ceiling, taking $q$ large enough. Under **any** squared tilt supported on the $k$ source links the bad probability is at most $(\sqrt{p_*}+\sqrt\epsilon)^2$ by (1). For *any* full-row unit $v$ the probability at time $M$ under $|v(X_0)|^2$ is at most
$$
       \big(\sqrt{p_*}+C\sqrt{\epsilon+D_d(v)}+\sqrt{2D_M(v)}\big)^2,
             \qquad d=32\lfloor\beta^{1/6}\rfloor .                    \tag{4}
$$
Indeed first use DB305 (2) for the time-$M$ square, then the norm difference of the two endpoint readings. The same bound holds for a union on the same cube with its own stationary probability. This exception vanishes in a putative sequence of arbitrarily slow states at the physical interval, since $d\le M$ eventually. It is **not** an estimate of the sum of exceptional counts over all diagonals. The loss term may not be discarded for a general state.


## 4. Many boxes with observed tree paths joining them

The following extension of DB305 (9) came from the adversarial reading. Use the $K$ charts and side margins there. At corner $o_i$ enter the chart from $z_i=o_i-4R e_1$, with the straight path from $z_i$ to $o_i$ and the coordinate tree of the small cube. Join all $z_i$ to a common root $\rho$ by an exterior tree of spatial links, and extend the resulting tree to a spanning tree. This is possible by taking one outward step at each $z_i$ and routing around the excluded cubes on the shells of radius $4R+1$. These shells are connected in three dimensions and disjoint with positive separation. Replace each passage of an ordinary connecting path through an excluded cube by such a shell path, then take a subtree. No exterior length bound is required.

In **each** row, after the full spanning tree, reveal the whole list of chords of all $K$ cubes as a single block. For every pair of tree values and lag at least $32R$ the squared conditional maximal correlation is at most
$$
                 C K(\ell^5\beta^{-1/2}+\ell^9/\beta).              \tag{5}
$$
The key is to change the root of the differentiated fields **before** conditioning on the exterior. In chart $i$ replace the DB305 paths $G_x$ by $G_{z_i}^{-1}G_x$, cancelling backtracking on the tree. The paths are still simple. Each added run has absolute $h_a$ sum $O(\ell)$ by the same inverse-cube summability. All resulting $Q,W,Z$ are simultaneously conjugated in that chart. Hence DB305 (3)–(5) rotate with their errors: the action derivative in the transported direction uses the field value alone. Divergence is still zero by the simple tree path argument. In DB305 (6) both scalar sums lose the same $h_a(G_{z_i})$, leaving their difference intact. No root path uses a small nontree chord. Thus the single-chord corrections, their uncut orthogonality and the Gaussian score proof are unchanged. Stop this time at the comparison of the rooted quaternions, using identity as the fallback.

Given the exterior, the product on the path $\rho\to z_i$ is fixed. Conjugate the quaternion list by this product. The Gaussian reference is invariant under an arbitrary common color rotation in each separate chart, so all conditional costs still add. TA305 now applies to the globally rooted lists, which are still row functions. Separately changing gauges fixing $\rho$ on each row shows that the complete tree values are independent of these lists, since the gauge changes leave the lists invariant and act transitively on tree values. At fixed tree values the bare chords are obtained by bijections, proving (5).

Compare Laurent Freidel and Etera Livine, [Spin networks for non-compact groups, §2, (2.4)–(2.7)](https://arxiv.org/pdf/hep-th/0205268), for changing tree frames. No noncompact measure is imported. The placement of the change matters: independent fair signs $R_i$ multiplying a common fair sign $V$ have independent uniform outputs $R_i V$ but revealing and undoing the same $R_i$ aligns all the outputs. Blindly conditioning after a marginal comparison would be invalid. A second pinned entrance into the same chart is not covered.

## 5. A sharper bound for a fixed number of pins of moving geometry

Here $j$ is fixed, with no short-loop assumption on the $j$ chords selected inside the observing cube. In the notation of DB305, let $J$ be the $3j$ chosen real coordinates, $I$ the other ones, $A_0=\Sigma_{JJ}^{1/2}$, and write
$$
          y=A_0^{-1} Z_J,\qquad v=Z_I-\Sigma_{IJ}\Sigma_{JJ}^{-1}Z_J .
$$
On the positive chart for the selected quaternions and any fixed ball $|y|\le T$, (2) improves to
$$
                  c^2\le C_{j,T}(\ell^5\beta^{-1/2}+\ell^9/\beta)
                         = C_{j,T}\delta .                          \tag{6}
$$
This is a uniform statement on a changing ellipsoid. Using a lower bound on the unscaled marginal density on a compact set would require a separate uniform upper on the covariance. Here $\|A_0^{-1}\|\le4$, and $\|A_0\|\le C_j\ell$ from the filling and path bounds of DB305.

The time argument of §1 applies also to a bounded spacetime chart test starting $a=O(R)$ steps before its center. Replace the exponent by $t-a-1$ and the row test by its forecast from the first row of the chart. The analytic disk and errors still work. Apply this to each normalized rectangle power divided by $B_q$. Since $B_q m^{-\alpha/2}=o(1)$ for every fixed $q$, the single-time pinned law has all DB305 moment inputs. This matters below for large fixed $q$.

For the proof first condition on all source pins. Under the Gaussian reference, $y,v$ are independent, $y$ standard normal. Write $\varphi,\psi$ for their densities, interpreting an empty $v$ list as a point. Take an integer $p>\max(3j,2)$ and cut by $\chi^{2p}$ instead of $\chi^2$ in DB305 §5. The same calculation gives squared Hellinger cost $C_p\delta$ to this product Gaussian for the cut subdensity $\rho(y,v)$, as only the constant on cutoff derivatives changes. For each $y$ coordinate the vector field
$$
       D_j'=\sum_{i\in J}(A_0^{-1})_{ji} L_i
$$
(where $j$ here indexes a scalar component) differentiates that coordinate and annihilates $v$ on the cutoff. Its residual $B_j'=D_j'S-\operatorname{div}D_j'-y_j$ has $p$-norm $O_p(\sqrt\delta)$ with constants allowed to depend on the fixed number of pins. Indeed DB305 (3)–(5) hold at every fixed moment order. For one selected row the correction sum over $O(\ell^3)$ chords needs only the triangle inequality and costs $O_p(\ell^{9/2}/\sqrt\beta)$. The cutoff derivative has arbitrarily small inverse-power moments by the same tail argument.

On the ball of radius $T+1$ put $U(y)=e^{|y|^2/4}\sqrt{\rho(y,\cdot)}$ in $L^2(dv)$ and $g(y)=\int\rho(y,v)\,dv$. Integration by parts as in DB305 (8) gives
$$
 \|\partial_j U(y)\|_2^2\le C_T g(y)^{1-2/p}h_j(y)^{2/p},\qquad
            \int h_j\le C_{p,j}\delta^{p/2}.
$$
Here $h_j$ is the $y$-density of the weight $\chi^{2p}|B_j'|^p+(2p)^p|D_j'\chi|^p$ in the pinned law. Indeed fiber Cauchy first bounds the squared derivative by the $y$-density of $C_T(\chi^{2p}|B_j'|^2+(2p)^2\chi^{2p-2}|D_j'\chi|^2)$, then apply Hölder at fixed $y$. To regularize at zeros one can add $\xi\varphi\psi$ to $\rho$ in the square root. Its derivative after removing the Gaussian score is zero, and the enlarged denominator only decreases the upper. Pass to zero in local second norm and weak derivatives.

For $M_0=\sup\|U(y)\|_2$ on this ball we get oscillation at most $C_{p,j,T} M_0^{1-2/p}\sqrt\delta$. Indeed compare to the ball average by integration over straight segments. At segment fraction $t$ the averaged gradient costs at most a constant times $t^{-3j/p}$ times its $p$-norm by change of variables and Hölder. Integrate from zero to one. This works also for the regularizations, or by approximation and continuity of the square roots. The supremum is finite at each cutoff by smoothness and compact support. Since the integral of $\|U\|_2^2$ is bounded, the oscillation inequality bounds $M_0$ uniformly for $\delta\le 1$. The joint Hellinger estimate now gives a uniform fiber norm error $O_{p,j,T}(\sqrt\delta)$ from $(2\pi)^{-3j/4}\sqrt\psi$.

For $|y|\le T$ the selected positive chart is in the cutoff core since $|Z_J|\le C_{j,T}\ell$. The other omitted bad chords have negligible density even at prescribed $y$. Hold all links except the selected bare chords fixed. The unselected bad event does not use these links, and has probability smaller than every inverse power by the high chord moments. The selected density in $y$ costs at most $C^j\det A_0$ by the same conditional upper as in §2, only polynomial in $\beta$. This bounds the missing mass at each $y$. Map the unselected variables back at this fixed $y$, choosing the positive real branches on the good part. Normalize using the standard Gaussian marginal bounded below on the fixed ball, then compare the resulting common references as in §2. This proves (6), including arbitrary posterior mixtures. Its constants are not uniform for growing $j,T$.

**Decision.** Keep the asymmetric comparison (2). It removes the time mixture and the first restriction to empty cycle histories in DB305. Relative color comparisons can now follow exact prior cycles on both rows. The elementary density argument loses power for histories of order $\sqrt{\log\beta}$ or larger, and replacing a point density by a typical prior misses the last-bit parity control of DB305. On a parity row with fixed physical attenuation or with attenuation tending to one, every early proper subset is blind and the final cycles differ. The full fixed-interval target rejects the massless case. Next seek a bound on *integrated* squared conditional errors for the growing history, using the same starting weight through many reveals. Neither a complete history sum, compact heat, nontrivial interacting matching, unselected simple vacuum nor physical edge has been proved.

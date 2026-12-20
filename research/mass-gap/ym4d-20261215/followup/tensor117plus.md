# GP117. Short-time assignments survive integration of the temporal links

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, tensor117. Working continuation of [TP117 (1)](tensor117.md) with the torus input [PF115 §2](prefix115.md) to [LR114i (2)](likelihood114i.md), the deterministic chart and tree estimates of [HW114i §§2–3](window114i.md) and the conditional Gaussian coordinates of [PC114i §§3–4](patch114i.md). Independent verification open. No empirical or framework premise.

## 1. Which assignments fail

On the same circle as TP117 set
$$
 R=\lfloor \beta^{1/16}/\log(2\beta)\rfloor,\quad 0<\delta<1,\quad
 N\asymp V/R^3 .
$$
Consider a fixed chain of paired separators as in TP117. Suppose that at each junction some two complete spatial rows retained in its two incident nodes are at time distance $1\le D\le R^{1-\delta}$. The two rows may be on just one arc and the chosen arc may change at the next junction. Suppose the whole radius-$R$ time neighborhood of each chosen pair misses both strips. Then, **uniformly in precision** $0\le h\le H$,
$$
 E(1-|\tau_j|)\le C e^{-c N},\qquad
 U_n(h)=n(1-o(1)),\quad n=S^3,\ 2 .                              \tag{4}
$$
The expectation includes the display. If the neighborhoods touch the strips, the result still holds on $0\le h\le c_0/(w R^3)$ with $c_0$ sufficiently small. The orientation test uses only the gauge-invariant spatial readings constructed below. The nodes must still separate the chain. No intervening temporal link needs to be retained. In particular the upper saturates for a single paired separator near $A$ on one arc and near $C'$ on the other, even though a long integrated transfer enters **each** junction. This rules out a specified estimate on enlarged records. It says nothing against the true deficits.

## 2. Local conditional approximation

At each of $N$ separated spatial centers pack a spacetime cube of radius $R$ centered on the earlier row. Pack at pitch at least $3R$ so no face joins two interiors. Use a cube with boundary edges on the surface fixed, varying every other link. Given both exteriors and a display supported off the cubes, the conditional interior laws are independent ordinary Wilson fillings, over cubes and over both posterior copies. The display may correlate the exteriors arbitrarily. Each whole copy separately has the ordinary law **after** averaging over the display.

Write $\lambda=\sqrt\beta$ and $W^2=\sum_p|\lambda(U_p-1)|^2$ over cube faces. For large fixed $K$ and small fixed $\epsilon>0$, call an exterior bad if its conditional probability of $W>K R^2$ exceeds $\epsilon$. Given any fraction $\eta>0$, the probability that at least $\eta N$ exteriors are bad for either copy is $\le C e^{-cN}$ for large cutoffs. Indeed on any specified list of $j$ cubes, all bad implies conditional probability at least $\epsilon^j$ of the joint excess by disjointness. Its unconditional probability is $\le\exp(-c K^2 j R^4+CjR^4)$ by LR114i (2) on the union. Sum over subsets and the two copies. There is no union bound requiring $R^4\gg\log V$.

For a good exterior use a tree section extending a surface tree in the cube, as in HW114i §2. Boundary coordinates are held fixed. Write $X$ for the scaled logs, $F=dX$ the additive curl and $Z_p=\lambda(U_p-1)$. For each fixed $K'$ on $W\le K'R^2$, or conversely on $\|F\|_2\le K'R^2$ in the additive coordinates, HW114i (2),(4) give
$$
 \max_e |X_e|\le C_{K'} R^{5/2},\qquad
 \|Z-F\|_2\le C_{K'}R^6\log(2R)/\lambda .
$$
Thus the actions differ by $O_{K'}(R^8\log(2R)/\lambda)=o(1)$ and the log Haar Jacobian by $O_{K'}(R^9/\lambda^2)=o(1)$ after removing its constant. The witness $W\le KR^2$ bounds the norm of the minimizing curl $M$ by $C_K R^2$. In the additive Gaussian density proportional to $\exp(-\|F\|_2^2/2)$ the fluctuation is standard on the subspace of curls of zero-boundary variations, by linear change of variables. This subspace has dimension $O(R^4)$, so $\|F\|_2\le C'_K R^2$ off $e^{-cR^4}$ by the Gaussian square exponential moment. Taking $K'$ sufficiently large, that Gaussian set is in the principal chart and inside $W\le K'R^2$. On this latter set normalized restrictions have density ratio $1+o(1)$ by the uniform action and Jacobian comparisons. Thus for bounded tests the conditional comparison costs $O(\epsilon)+o(1)$ uniformly on the good exteriors. This uses a smaller radius than HW114i to get a uniform comparison on the entire retained set.

## 3. A row difference that removes unknown boundary means

Choose fixed integer $k>2/\delta$ and a real, nonnegative, nonzero smooth bump $\phi$ supported in $(-1/4,1/4)^3$ with $\phi(0)>0$. On a central spatial row put weights on spatial 12-plaquettes
$$
 b_D(x)=(1-\mathcal T_{D e_3})^k[D^{-1}\phi(x/D)]
$$
where $\mathcal T$ translates the list. Use the same weights on the row $D$ steps later. Their support is central for large $R$, and $\|b_D\|_1\le C_k D^2$, $\|b_D\|_2\le C_k D^{1/2}$. In the additive law let $Y_i$ be the three-color vector sum of the weighted curls at row $i=0,D$.

The mean curl $M$ is closed and co-closed in the interior by least squares. Variations of any one interior edge are allowed modulo additive gradients fixing the boundary and restoring the tree section. Thus its components are lattice harmonic there. On the central quarter-cube the $k$th unit difference of any component is bounded by $C_k R^{-2-k}\|M\|_2$. Indeed apply the lattice Laplacian to a cutoff times the corresponding translated $k$th difference of its fundamental solution. The sources give the desired differences, and on the cutoff annulus the error is $O_k(R^{-4-k})$ by the first two cutoff differences and the Green derivative estimates. Pair with the harmonic component, using summation by parts and Cauchy. The Green estimates $|\nabla^j G(x)|\le C_j (1+|x|)^{-2-j}$ used here follow by the dyadic argument of [IR111i (5)](return111i.md), with more than $j+2$ integrations by parts on each annulus. Telescoping each length-$D$ difference now gives
$$
          |E Y_i|\le C_{k,K} D^2 (D/R)^k=o(1) .                    \tag{5}
$$
A single undifferenced row packet need not satisfy this for the allowed exteriors.

Each color has variance bounded above and covariance between these two rows bounded below by a fixed positive constant, uniformly in $D$. To see this first take the infinite curl projection $P=dGd^*$, $G$ the scalar Green kernel on edge components. In spatial frequency $\theta$ put $a_i=4\sin^2(\theta_i/2)$, $2\cosh\omega=2+\sum_{i=1}^3 a_i$. The covariance is
$$
 \int_{[-\pi,\pi]^3} |\widehat b_D(\theta)|^2
  (a_1+a_2)\frac{e^{-D\omega}}{2\sinh\omega}\,
                     \frac{d^3\theta}{(2\pi)^3}.                 \tag{6}
$$
Indeed $d^*$ on a 12-face supplies the two spatial differences. The temporal inverse of $2\cosh\omega-2\cos\theta_0$ is the decaying geometric sequence in (6), by the second-difference equation. Variance uses temporal distance zero. The Fourier bound $|\widehat b_D|\le C_{k,j}D^2(1+D|\theta|)^{-j}$ follows by discrete differences of the bump before multiplying by the bounded translation multiplier. Thus variance is bounded. For $D\to\infty$ substitute $\theta=p/D$ and use dominated convergence. The limiting integrand apart from the volume factor is
$$
 |\widehat\phi(p)(1-e^{ip_3})^k|^2 (p_1^2+p_2^2)e^{-|p|}/(2|p|),
$$
positive on an open set. Each finite $D$ gives a strictly positive integral by nonvanishing of the difference list.

The box fluctuation projection is onto a subspace of this infinite curl space by zero extension. For the face list $f$ of either packet, cut the potential $Gd^* f$ off in the central three quarters. At distance $r\gtrsim R$ from the center its size is $\le C_k D^2 r^{-3}$ and its first differences $\le C_k D^2 r^{-4}$. The cutoff with slope $C/R$ therefore loses at most $C_kD^2/R^2=o(1)$ in second norm of the curl. Its curl is an allowed zero-boundary variation. Orthogonal projection and Cauchy now pass the variance and covariance estimates to the box. The formula for $P$ follows by Fourier projection at nonzero frequency, or by $dGd^*d=d$ on finite edge lists and the same cutoff approximation.

Take the bounded read $f_i=\exp(-|Y_i|^2)$. When the means vanish, writing $v_0,v_D$ for scalar variances and $c$ for the scalar covariance,
$$
 \operatorname{Cov}(f_0,f_D)=
 [(1+2v_0)(1+2v_D)-4c^2]^{-3/2}
       -[(1+2v_0)(1+2v_D)]^{-3/2}\ge c_*>0 .
$$
This follows by integrating the Gaussian quadratic and using (6). The variances and covariance are the same for all fixed exteriors. By (5) and the bounded gradient the means of the reads differ across exteriors by $o(1)$.

In Wilson variables use the same read with each $\lambda\operatorname{Im}U_p$ transported to a common vertex by paths of length $O_k(D)$ **within its own spatial row**. The norm is gauge invariant. On the retained chart the error of the vector sum relative to additive curls, up to common rotation, is at most
$$
 C_k D^{1/2}\left(\|Z-F\|_2+
              D\,\max|X_e|\,W/\lambda\right)=o(1).
$$
Use the path triangle inequality for the rotation. This comparison is uniform in the exterior and uses no temporal links in the read.

## 4. Recovering the assignment

For the two copies in one cube use
$$
 T_i=(f_0^{(1)}-f_0^{(2)})(f_D^{(1)}-f_D^{(2)}).
$$
On two good exteriors its conditional mean is at least $c_*$ eventually after choosing $\epsilon$ sufficiently small. Indeed it is the sum of the two conditional covariances plus the product of the two differences of conditional means. The comparison errors are $O(\epsilon)+o(1)$, and $c_*$ is fixed before choosing $\epsilon,\eta,K$. Choose $\eta$ so small the arbitrary remaining terms of magnitude at most one leave a positive mean per site. Conditional independence over the disjoint interiors and the bounded-variable exponential inequality give $\Pr(\sum_i T_i\le0)\le C e^{-cN}$ including exceptional exteriors.

The sign of this sum changes under exchanging copies at just one of the two incident nodes. With a fair decision on ties it predicts their relative orientation from unordered pairs with error at most $Ce^{-cN}$. TP117's conditional Bayes error is $(1-|\tau_j|)/2$. This proves the first assertion. If the display meets the cubes, at zero precision the fixed forest is immaterial to this error bound by gauge invariance of every read. The last density comparison of TP117 §2 costs at most $e^{9hVw}$, absorbed for the indicated smaller range of $h$.

Finally $E(1-|z|)\le\sum_j E(1-|\tau_j|)\le CT e^{-cN}$. Thus except on exponentially small probability $1-|z|\le e^{-c'N}$. Since $R^3\le\beta^{3/16}\le m^{75/64}$ by [RL111 (1)](refine111.md), $N/n\to\infty$ for either cap. Substitution in (1) gives (4).

**Decision.** A junction needs to lose all of its readily matched short-distance readings on both arcs. For a test at zero precision, keep one synchronized paired separator near the two arc midpoints, with all gaps integrated. At positive precision retain all likelihoods in those integrations. A chain with a short readable bypass at each junction can spend the entire cap on the wrong information even when using only spatial gauge-invariant end readings. No upper of the required physical order follows for the true signed integral. The box asymptotics still require independent verification.

[Finite controls](tensor117plus.py) check the annihilated packet moments, the normalization of the temporal Green equation including its source, the covariance determinant and the slack in the final exponent. Python 3 output was `GP117 packet moments, temporal Green equation, quadratic covariance and cap slack pass`. The checks cover finite identities only.

## 5. A larger radius and a raw Wilson control

The same conclusions hold with $R=\lfloor\beta^{1/12}/\log(2\beta)\rfloor$. In §2 the uniform action error need no longer vanish. Instead use the following control on its **oscillation under the conditional Gaussian**, uniform in each good exterior.

On the additive ball $\|F\|_2\le C_*R^2$ the first derivative of $Z-F$ in any unit curl direction $\dot F$ has second norm at most $C R^4\log(2R)/\lambda$. To verify this use the step scales $h\ge k'$ of [HW114i (3)](window114i.md), unrelated to observation precision. In each face with scaled logs $x,y,-z,-v$ on the long, short, long and short edges respectively, write the remainder as a function of $(x,s)$, $s=(x-z,y,v)$. Either order allowed there works. It vanishes on $s=0$, and all first derivatives vanish at the origin. The second derivatives are $O(1/\lambda)$ on the ball by the scaled product formula. Now
$$
 |x|\le C\sqrt h R^2,\qquad |\dot x|\le C\sqrt h,\qquad
 |s|\le C(|F_p|+\sqrt{k'}R^2),\qquad
 |\dot s|\le C(|\dot F_p|+\sqrt{k'}).
$$
These follow from HW114i (2) applied also to the linear variation in the tree section. Thus the derivative of the remainder on this face is bounded by
$$
 C\lambda^{-1}\sqrt h\left(
   |F_p|+R^2|\dot F_p|+\sqrt{k'} R^2\right).
$$
Indeed the derivative with respect to $x$ costs $C|s|/\lambda$ and that in $s$ costs $C\sqrt h R^2/\lambda$. Sum the squares using $\sum_p h k'\le C R^4\log^2(2R)$ and $h\le CR$. Consequently the log density correction
$$
 g=(\|F\|_2^2-\|Z\|_2^2)/2+\log J
$$
is Lipschitz with constant $L\le C R^6\log(2R)/\lambda=o(1)$ on this convex ball. Pair $Z-F$ with $\dot F$ and $Z$ with $\dot Z-\dot F$. The Haar Jacobian contributes at most $C R^7/\lambda^2$ by summing $C|X_e||\dot X_e|/\lambda^2$.

The common set used in §2 still lies in such a ball after fixed enlargement. The witness, Gaussian tail and converse inclusions only require $R^6\log(2R)/\lambda=o(R^2)$ and $R^{5/2}=o(\lambda)$. Extend $g$ from the ball to the entire affine curl space preserving the Lipschitz constant by the infimum of $g(y)+L\|x-y\|_2$ over points $y$ in the ball. Under its translated standard Gaussian $\nu$, $E_\nu e^{2(g-E_\nu g)}\le e^{2L^2}$. Indeed convolve with an arbitrarily small Gaussian to smooth, realize the centered variable along unit Brownian time by the conditional expectation martingale, and use the exponential martingale inequality. The integrand is the gradient of a Gaussian average of $g$, bounded by $L$. Pass to the limit by Lipschitz growth. Jensen gives $E_\nu e^{g-E_\nu g}\ge1$, so the normalized density $e^g/E_\nu e^g$ differs from one in first norm by at most $\sqrt{e^{2L^2}-1}$. Restricting and renormalizing on the common set costs $o(1)$ on this side, and at most $O(\epsilon)$ on the true side. This replaces precisely the uniform action comparison in §2. The whole-cube packet estimate $R^{1/2}\|Z-F\|_2\le CR^{13/2}\log(2R)/\lambda$ no longer suffices. Use HW114i (3) and Cauchy on the support of the row packet instead. For its fixed spatial 12-orientation, each spatial dyadic scale pair $h,k'$ occurs on at most $C_k R^3/(hk')$ edges of that row, since the step scales depend only on spatial coordinate levels. Thus on this row alone
$$
 \|Z-F\|_{2,\mathrm{row}}\le
 C \lambda^{-1}\left(R^{5/2}\|F\|_2+
                       R^{11/2}\log(2R)\right),
$$
by the additive version of HW114i (3) and $\max_e |X_e|/\sqrt{h_e}\le CR^2$. Multiplication by $D^{1/2}$ now gives $o(1)$. The rotation error in §3 costs at most $C R^6/\lambda=o(1)$. Finally $R^3\le m^{25/16}$ still gives $N/n\to\infty$.

**Actual short pair.** For such a pair of rows at lag $D$ define $W_n^{\rm short}(h)$ by the same raw conditional formula, keeping the original displays and changing only the two target rows. Under the exterior condition in §1, for all $0\le h\le H$,
$$
       n-W_n^{\rm short}(h)\le C n e^{-cN/n}.                    \tag{8}
$$
For intersecting strips the same estimate holds on $0\le h\le c_0/(wR^3)$. To see this, center each packet read at its deterministic expectation under the **zero-mean** box Gaussian with the corresponding fluctuation variance. Take the mean over cubes of the products of the two centered reads. Under the actual pair this exceeds $c_*/2$ except with probability $Ce^{-cN}$ by §§2–4, choosing the bad fractions and comparison tolerance sufficiently small. Under the conditional product take the first row from one posterior copy and the second from the other, retaining the same display. The expected products given good exteriors are now $O((\epsilon+o(1))^2)$ by (5), so it exceeds $c_*/2$ with probability at most $Ce^{-cN}$ by the same argument. If the display intersects the cubes use gauge invariance and the density comparison of §4. Apply Hölder separately on this event and its complement under the two laws **including** the common display. The affinity is at most $(Ce^{-cN})^t+(Ce^{-cN})^{1-t}$, giving (8). In particular each signed difference on an allowed band for these short targets is $O(n e^{-cN/n})$ despite almost complete saturation at both ends. This is a genuine short-time control on the true Wilson law. It cannot be extrapolated to lag $d$ or $T/2$.

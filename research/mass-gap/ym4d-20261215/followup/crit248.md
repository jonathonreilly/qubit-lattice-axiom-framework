# CC248. Nonlinear measurements that miss the unselected Wilson vacuum sector

28 December 2026 UTC. Same-family working argument. Use the unselected law and reflection inputs of [AP233 §1](pins233.md) and [CC243](critic243.md). Probability Haar on SU(2), $H_p=\beta(1-\operatorname{Tr}U_p/2)$ once per positive square. Take stationary time on periodic spatial sides divisible by eight, with both spatial halves, time links integrated and the actual Perron divisor. Then take a local spatial limit at each fixed coupling. Use [ST227 (2)](tilt227.md), [DA33.1](divergence33.md) for the **periodic mean only**, and the compact-curl estimates in [CC247 §§2–3](critic247.md). No prior bound on the pressure curvature except where specified.

## 1. Claim

Take $k$ finite real coefficient rows $ww^t=I_k$ on elementary spacetime faces, with arbitrary support sizes, overlaps, signs and separations. Orthonormalize the combined span first. Put
$$
 k=o\big((\log\beta/\log\log\beta)^2\big),\qquad
 W=w(H-EH),\qquad W^0=w\big((|G_p|^2-3/2)/2\big)_p
$$
where $G$ has three independent Gaussian colors of covariance the infinite scalar curl projection $P$. Let $Y$ be all links at lattice distance at least $10\lfloor\beta^{1/10}\rfloor$ from the support. Either of the following suffices.

* At **every tuning**, each row polynomial $v$ satisfies $\mathbf1^* M^{-1}v=0$ near zero in the notation of CC243 §3. This includes arbitrary sums of traceless unit-cube marks.
* For **all arrays**, use [SD244 §5](scalar244.md)'s pressure curvature $\kappa(\beta)\le9/2+\beta^{-1/10}$. Under its additional inputs this holds on a subset of relative measure tending to one on $[B,2B]$ as $B\to\infty$. No inference to a prescribed exceptional coupling.

For either class, uniformly over every positive-probability joint translation-invariant event $D$, let $\nu$ be the law given $D$. Use the very same $W$ centered in the original law. Then
$$
 d_{\rm TV}(\mathcal L_\nu(W,Y),\mathcal L(W^0)\otimes\mathcal L_\nu(Y))=o(1),
 \qquad
 \sup_{Eg=0,\ E|g|^2=1,\ g=g(W)}\|\Pi g\|^2=o(1).                 \tag{1}
$$
Here $\Pi$ projects onto joint translation invariants of the **unselected** law in raw second norm. The second assertion includes standardized indicators of arbitrarily rare sets, with no lower bound on their probabilities. The reference in the first assertion is generally nonnormal. The array can include isolated single squares in the second class.

Indeed if the first error is $\epsilon$, the $W$ marginal given $D$ is within $2\epsilon$ of the unselected one. Factor the density difference or use Cauchy against its absolute value to get $|E_\nu g|^2\le4\epsilon(E_\nu|g|^2+E|g|^2)$. Average over each finite invariant partition, then take their supremum. At $\beta\asymp\log m$, for supports in fixed physical boxes, [MT200 (6a)](match200.md) and [SH229 §3](shell229.md) identify the resulting vanishing static part in the buffered limit as in [SM241](match241.md). For uniformly integrable squares and future supports even the full centered reflected norm after any fixed positive physical buffer vanishes. First clip, then pair with the reflected translate supported in $Y$ as in CC247 (2). There is no such conclusion here for rare **positive** energies or for normalization after a wait.

## 2. Uniform control of the total excess on invariant conditionings

The DLR rule and all fixed-order moment bounds hold in $\nu$ by exterior measurability of invariant events and ST227. The axial and swap reflections and cones pass by the invariant multiplier argument in AP233 §1. In particular orientation means agree within each law. Write $p(\beta)$ for the infinite-volume log partition per site. For any four-box of $L^4$ unit cells let $A$ sum their scalar marks, each the sum of the 24 face actions divided by four. For $|u|\le1/2$,
$$
 L^{-4}\log E_\nu e^{u A}\le p((1-u)\beta)-p(\beta).                \tag{2}
$$
Reflect and double repeatedly along each axis. By reflected Cauchy against one, the expectation squared is bounded by that on the double, with both shares on any common face retained. On the resulting large box of side $N$ compare its conditional integral with the periodic one. Integrate the links with starting sites in the box, identifying outgoing links with wraps. Replacing the boundary terms in both action and mark costs $O(\beta N^3)$ in log, uniformly in the exterior. Divide by $N^4$ and take $N\to\infty$ at fixed $\beta,L$. The periodic pressure limit uses ordinary bounded boundary costs as in SD244.

Jensen with both signs gives $6E_\nu H_p=9/2+O(\beta^{-0.55})$ by integrating DA33.1 on large periods and then taking one-sided pressure slopes. Finite $\kappa$ forces equal slopes by convexity, hence exact equality of all these means across conditionings in the second class. In the first class every coefficient row has zero total sum by evaluating at zero. Thus the two centerings agree in either case. In the second class, adding (2) at opposite signs, dividing by $u^2$ and taking the liminf gives $\operatorname{Var}_\nu A\le\kappa L^4$. The scalar atom vanishes and the off-zero scalar cube density $S$ is at most $\kappa$ by the Fejér and monotonicity argument of SD244 §5.

We detail why an unconditioned covariance comparison is not needed. Put $b=\lfloor\beta^{1/10}\rfloor$ and $e=b^4/\sqrt\beta$. In a single CC247 cube let $U$ be its orthonormal curl basis including colors, $F_p=\sqrt\beta\operatorname{Im}U_p$ in the tree frame, $X=U^tF$, and $S_B$ the corresponding score of CC247 (4). Keep all box faces, extending $U$ by zero rows as needed. With $d$ the number of columns,
$$
 E_\nu|X|^2=d+O(\sqrt d\,e),\qquad
 E_\nu|(I-UU^t)F|^2\le C b^3 .
$$
Indeed replace $X$ by $S_B$ in one factor, integrate by parts and use $\|J_X-I\|_{L^2({\rm HS})}\le Ce$ and $\||X|\|_2\le C\sqrt d$. Now $d=9b^4+O(b^3)$ and $|F_p|^2\le2H_p$, with $6b^4+O(b^3)$ faces. This proves the second bound.

Choose one face of each orientation where both the mean squared residual and the scalar diagonal deficit $1/2-(P_b)_{pp}$ are $O(1/b)$ by averaging their nonnegative sum, using the rank count again. For $V_p=(UX)_p$, the second and fourth moments of its norm differ from those of the centered three-color Gaussian of covariance $(P_b)_{pp}I$ by $O(e)$. For a row $a$ of $U$ at $p$ and a polynomial $f$ of degree at most three in the three coordinates, replace $aX$ by $a S_B$ in the product with $f(V_p)$, integrate, then replace $J_X$ by identity. Errors are $O(e)$ for each fixed monomial by CC247 (4) and its directional moments. This gives the Gaussian moment recursion. Replacing $V_p$ by $F_p$ costs $O(b^{-1/2})$ by Cauchy and bounded sixth moments. Use $H_p=|F_p|^2/2+H_p^2/(2\beta)$ and translation invariance. Hence for every orientation
$$
 \operatorname{Var}_\nu H_p=3/8+O(\beta^{-1/20}).
$$

Write $D_h,D^0$ for the face covariance densities in $\nu$ and the reference, $B=M^*D_hM$, $B^0=M^*D^0M$. By the nonnegative residual in CC247 (6) **before** taking a positive part, the measure difference plus $C\beta^{-1/10}I$ times normalized Haar is positive. Test one real coefficient row at a time and then complex rows by splitting real and imaginary parts. Its total trace is $O(\beta^{-1/20})$ by the last display. In particular the integral of $\|D_h-D^0\|_{\rm op}$ is of that order. Outside any fixed small cube around zero the supremum is $O(\beta^{-1/180})$ by the common $1/2$-Hölder bound in CC243 §2. A discrepancy $z$ persists with half its size on a ball of radius $c z^2$. The same bound holds globally for $Q(B-B^0)Q$, $Q$ the projection off $\mathbf1$, by CC243 §3 and bounded $M$. The reference has bounded derivatives as in CC247 §5. This handles the first class, since $M^{-1}$ is bounded on the small cube and the traceless atom is absent.

In the second class let $r=\beta^{-1/250}$. For $|q|_\infty\le r$, $S(q)-S^0(q)\le C(\beta^{-1/10}+r^2)$ by (2) and reference evenness. Between $r$ and the fixed small radius use a rectangle of side $h=r^2$ at $q$. Move each angle of magnitude at least $h$ toward zero and allow each smaller angle to range over $[0,h]$ in absolute value with the original sign. First insert the small angles with the maximal one fixed. Their loss is at most $C(h/r)^2$ relative to $S$ by the positive kernel of SD244 (2) and the tangent cone, and decreasing the remaining angles can only help. The reference varies by $O(h)$. Averaging gives
$$
 S(q)-S^0(q)\le C\big[(h/r)^2+h+\beta^{-1/20} h^{-4}\big].
$$
Here $S\le\kappa$ is uniformly bounded. Apply positive-form Cauchy to the matrix difference with the positive correction above, using the scalar and traceless bounds. There is no matrix atom since neither diagonal compression has one. Thus in either class, for the total excess,
$$
 \Delta=(E_\nu |W|^2-E|W^0|^2)_+\le C k\beta^{-1/200}.             \tag{3}
$$
All constants are independent of $D$. In particular we never divide an unconditioned moment error by $\Pr(D)$.

## 3. Compare quadratic measurements without any coefficient cap

Use the shifted compact blocks of CC247 (3)–(6), $b,e$ as above. Conditional on all other links $\mathcal C$ the active blocks are independent and $Y$ is fixed. Write $Z_B$ for their conditionally centered score vectors and $Z$ for the sum. On one block write $T_i=U^t\operatorname{diag}(w_i)U$ with colors repeated, $r_B^2$ for the squared sum of coefficients on its assigned faces over all rows, and
$$
 Q_i(x)=\tfrac12(x^t T_i x-\operatorname{Tr}T_i).
$$
The use of $Q$ here is local to this section. Then $\sum_i\|T_i\|_{\rm HS}^2\le3r_B^2$ and $\sum_B r_B^2\le k$. Let $N_B$ be independent standard normals of the respective curl dimensions, also independent of the field, $Z^0=\sum_B Q(N_B)$. By CC247 (5)–(6) and the Gaussian orthogonal splitting of [CC246 §2](critic246.md),
$$
 \begin{aligned}
 E_\nu |W-Z|^2&\le\Delta+Ck(b^{-1}+e),&
 E|W^0-Z^0|^2&\le Ck/b,\\
 \|Z_B-Q(X)\|_2&\le Ce r_B,&
 \|Z_B\|_2+\|Q(X)\|_2&\le C r_B.                                  \tag{4}
 \end{aligned}
$$
For the second comparison realize the compact projections of $G$ using $N_B$. The conditional expectation of $W^0$ given these projections equals $Z^0$.

Let $f(z,Y)$ be smooth in $z$ with gradient and Hessian bounded in operator norm by $L_1,L_2$, uniformly in $Y$. We claim
$$
 |E_\nu f(W,Y)-E f(W^0,Y)|
 \le C L_1\sqrt{\Delta+k(b^{-1}+e)}+C L_2 k e,                     \tag{5}
$$
where the second expectation uses the product law with the $\nu$ exterior. After (4), replace $Z_B$ by $Q(N_B)$ one block at a time. Given $\mathcal C$ and all other blocks and normals, denote their current sum by $z$. Subtract the common constant and linear terms to test
$$
 g(q)=f(z+q,Y)-f(z,Y)-\nabla f(z,Y)\cdot q .
$$
Both original block variables have conditional mean zero. Since $|\nabla g(q)|\le L_2|q|$, replacing $Z_B$ by $Q(X)$ in this remainder costs $C L_2 e r_B^2$ in expectation.

For $\Phi(x)=g(Q(x))$, interpolate at $V=sX+\sqrt{1-s^2}N_B$ for $0<s<1$. Gaussian integration by parts and the Wilson score identity CC247 (4) make the derivative of the expected test
$$
 E_\nu[(X-S_B)\cdot\nabla\Phi(V)]
       +s E_\nu[(J_X-I):\nabla^2\Phi(V)].
$$
All other data are fixed during these differentiations. Put $A(v)^2=\sum_i |T_i v|^2$. Then
$$
 |\nabla\Phi(v)|\le L_2 |Q(v)| A(v),\qquad
 \|\nabla^2\Phi(v)\|_{\rm HS}
 \le L_2\big(A(v)^2+\sqrt3 r_B|Q(v)|\big).
$$
The first Hessian term is the sandwich of a bounded matrix between the Jacobian and its transpose. By CC247's directional bounds $\|A(V)\|_4\le C r_B$. Also $\|Q(V)\|_2\le C r_B$ by (4), ordinary normal pairing and the mixed term $X^t T_i N_B$ in the expansion. Hölder with exponents $4,2,4$ in the first derivative contribution and Cauchy in the second bound the total by $C L_2 e r_B^2$. Integrate and sum. This proves (5) without a product of per-block total variation errors.

## 4. A quantitative least singular value for the actual gradient

Let $J$ have columns the gradients of $W_i$ under the scaled link derivatives of CC246 §3. For $W^0$ use the gradients in independent standard normal links $Z'$ writing $G=G'+dZ'/4$, possible since $dd^*\le16P$. Use only links of the support faces. Write $\mathcal J$ for the gradient map on arbitrary scalar face coefficients so that $Ja=\mathcal J w^t a$. In either case, with
$$
 L=\log\beta,\quad 1\le k\le L^2 ,
$$
there are absolute constants $C_0,C$ for which
$$
 \Pr\{\sigma_{\min}(J)<L^{-C_0\sqrt k}\}\le C/L                    \tag{6}
$$
at large $\beta$. This is the step permitting concentrated columns. We give the proof as a uniform finite-dimensional estimate. Constants below may increase by absolute factors.

**Local facts.** The three rows at a link see at most six individual face columns. In Wilson theory each column there consists of three orthogonal quaternion coordinates scaled by $\sqrt\beta$, up to an orthogonal transformation and sign. Varying the opposite link of that face affects no other column at the tested link. Its conditional law on the sphere has density proportional to $\exp(h n\cdot U)$, $0\le h\le6\beta$. The transverse scalar density is at most $C\sqrt{1+h}$ by [HF246 (5)](flight246.md). One direction of the tested three-plane is transverse to $n$. Thus for a fixed unit $v$ in face coordinates and $v_p\ne0$, the conditional probability of the tested three-vector of $\mathcal J v$ having length $\le u |v_p|$ is at most $Cu$. For the reference, varying the opposite standard normal link gives an independent normal term of coefficient magnitude $|v_p|/16$. Color faces into an absolute number $D_0$ of classes with bases separated by more than ten. Within one class these tests at one chosen link per face are independent given all links except the chosen opposites, conditioning also on $G'$ in the reference. All bounds hold under every $\nu$ used above.

For any deterministic set $H$ of $O(k^2)$ faces, outside an event of probability $O(1/L)$ all the following hold simultaneously.

* Each of their individual columns at every incident link has length at most $L^4$.
* Every local matrix of at most three of their columns incident at one link has least singular value at least $L^{-20}$.

The first follows from the moment bounds. For the second, if a unit combination is smaller than $L^{-20}$, one of the columns is within $\sqrt3 L^{-20}$ of the span of the others by using its largest coefficient. Conditional on its opposite link's complement, that span is fixed. On the event $\operatorname{Re} U_p\ge1/2$ in Wilson theory the scaled column has a subprobability density bounded by a constant in three dimensions. Indeed the spherical density is at most $C(1+h)^{3/2}$ by integrating on a cap at $n$, and the positive chart Jacobian costs $O(\beta^{-3/2})$. The excluded face probability is exponentially small by ST227. In the reference the conditional density is bounded directly. Inside the radius-$L^4$ ball the tube volume is $O(L^8 L^{-20})$. There are $O(k^2)$ local choices, by bounded incidence.

**Sparse inversion.** On that good event, for every $v$ supported on at most $h_0=4D_0 k$ faces of $H$,
$$
                   |v|\le L^{C_1\sqrt k}|\mathcal J v|.             \tag{7}
$$
A direct lexicographic inversion could cost $L^{Ck}$. Instead cut the vertex lattice into cubes of side $l=\lceil\sqrt{h_0}\rceil$ vertices by a shifted grid. Choose a shift for which at most $2h_0/l$ support squares cross a cut, by averaging over residues. First recover every crossing face. For a cut orthogonal to axis $i$ use just the $i$-links crossing that cut. Every face incident to such a link crosses it. Regard these links as vertices of the transverse three-dimensional lattice and these faces as its edges. At a lexicographically first remaining incident vertex there are at most three remaining edges, in positive transverse directions. Invert their three-vector system and subtract the recovered terms. Repeat until exhausted, independently on each cut. Faces crossing two cuts may be recovered twice.

In each remaining cube, process bases by increasing sum of the four coordinates relative to its corner. At each base, any outgoing link sees at most three faces based there and the other incident faces have already been removed. Thus the three-vector equations recover every coefficient at that base. All operations at one level can be done together. There are at most $4l$ levels. Tracking the maximum residual, each round costs at most $1+6 L^{24}$ in amplification, by the two local facts. The crossing stage takes at most $2h_0/l$ rounds, followed by one subtraction of its values and the interior levels. Passing from maximum to second norm costs at most $\sqrt{h_0}$ on the recovered array. This proves (7) on the **same** local event for all such supports. The grid may depend on the support.

**Nearly sparse directions.** Take $\eta=L^{-A\sqrt k}$ for an absolute $A$ sufficiently larger than $C_1$. Let $\mathcal V$ be the unit sphere in the range of $w^t$. Take its compact subset of vectors at distance at most $\eta$ from the union of the $h_0$-sparse spaces. In the span of this subset choose a basis from it of maximum Euclidean volume, skipping an empty subset. Each vector of the subset has all basis coefficients at most one in absolute value, by replacing one basis vector at a time. For $H$ take the union of the largest $h_0$ coordinates of these basis vectors, ties broken deterministically. Thus $|H|\le k h_0$. By $E|\mathcal J u|^2\le C|u|^2$ from bounded incidence and moments, each basis tail off $H$ has gradient norm $\le L^4\eta$ except with probability $O(k/L^8)$ for the whole list.

For any vector in the subset, its restriction to $H$ with only the largest $h_0$ coordinates retained differs from the original by at most $(k+1)\eta$ in norm. Its gradient error is at most $k L^4\eta+C L^4\eta$, using the basis tails outside $H$ and the bounded incidence norm on $H$ for the discarded part within. By (7), every such unit vector has gradient norm at least $L^{-C_1\sqrt k}/3$ for large $L$. A union bound over nearly sparse supports in the original, arbitrarily large, array would not give this estimate.

**All other directions.** Use $\delta=\eta L^{-6}$, $a_*=\delta^3$. With probability $1-O(k/L^8)$ the gradient on the entire coefficient span has norm at most $L^4$, by its mean squared Hilbert–Schmidt norm. Take a net with centers in the remaining unit set and mesh $a_*/L^4$, of size at most $(C L^4/a_*)^k$ by packing balls in dimension $k$. If a remaining direction has gradient norm below $a_*$, a net center has norm at most $2a_*$ under the gradient.

For each fixed center $v$ with at least $h_0$ coefficients of magnitude $\ge\delta$, one separated class provides $4k$ tests. The probability of the last event is at most $(C a_*/\delta)^{4k}$ by the local facts. Otherwise the coefficients after removing the largest $h_0$ have norm exceeding $\eta$ and magnitudes at most $\delta$. A separated class has squared mass $M\ge\eta^2/D_0$ there. With conditional probability at least $1/2$ each tested gradient length exceeds $c|v_p|$. The probability that the squared coefficient mass of successes is below $M/4$ is at most $\exp(-c'M/\delta^2)$. Indeed apply exponential Markov with parameter $1/\delta^2$ to the negative sum, using $1-e^{-x}\ge(1-e^{-1})x$ on $[0,1]$. Otherwise the norm exceeds $2a_*$ since the tested links are distinct. The second failure bound is at most $\exp(-c''L^{12})$, and the net log size is $O(k^{3/2}\log L)$ for fixed $A$. Multiplying the first bound by the net size gives at most $(CL^4\delta^5)^k$. This proves (6) with enlarged $C_0$.

## 5. Remove smoothing

Take $\rho=L^{-C_0\sqrt k}$. For either measured vector, translating it by $z$ while leaving $Y$ fixed costs at most
$$
                C/L+C k^2 \rho^{-4}|z|                             \tag{8}
$$
in total variation. Use the truncated right inverse of CC247 §4 with $\Gamma=J^tJ$ and the cutoff applied to $\Gamma/\rho^2$. Explicitly take a smooth scalar $\alpha$ equal to one below $1/2$, zero above $1$, valued in $[0,1]$. Use a smooth $[0,1]$ cutoff $\chi$ of $\operatorname{tr}\alpha(\Gamma/\rho^2)$ equal to one at zero and zero above $1/2$. For $g$ smooth bounded with bounded derivative and equal to $1/u$ for $u\ge1/2$, put $V=J\rho^{-2}g(\Gamma/\rho^2)\chi$. Then $J^t V=\chi I$. The product rule and the divided-difference estimate in CC247 §4 bound the first norm of the columnwise divergence by
$$
 C\rho^{-2}E|\partial^*J|
    +C\rho^{-4}\sqrt{k}\,E[\|J\|_{\rm HS}^2\|\partial J\|_{\rm HS}]
 \le C\rho^{-4} k^2
$$
using CC246 (6). Integrate by parts along the translation segment. Off $\chi=1$ use (6) once on the two endpoint tests. Approximation of bounded tests in the two laws gives (8).

Convolve in the measurement only with a standard $k$-normal multiplied by $\tau=\beta^{-1/1000}$. Equation (8) costs $O(1/L+k^{5/2}\rho^{-4}\tau)$ for each law. Gaussian differentiation in unit directions gives $L_1\le C/\tau$, $L_2\le C/\tau^2$ for any smoothed unit-bounded test, independently of dimension. Equations (3) and (5) cost $O(\sqrt{k}\,\beta^{-1/400}/\tau + k\beta^{-1/10}/\tau^2)$. Since $\rho^{-1}=\beta^{o(1)}$ in §1, these costs vanish. This proves (1).

## 6. What the estimate distinguishes

In a two-label comparison let an invariant bit have mass $p$ of one. Reveal it with independent probability $u$ and otherwise return a common erasure. The centered conditional mean of the bit, divided by its raw standard deviation as a reading, has squared invariant projection $u$. This tends to one at full disclosure even if $p\to0$. Merely estimating the unconditional law against the law at label zero gives error $pu$, allowing full disclosure. This is why (2)–(3) must hold on **every** invariant conditioning for the static conclusion.

The measured span can still miss the entire slow sector. For instance use independent fast measured data, refreshing every step, and an independent hidden product of fair signs with one-step eigenvalues $\exp(-g_j/m)$, $j\in\{1,\ldots,L\}^3$. At physical period $n\log2$ and $L=2^n$, the added log heat in [GA30.5](activation30.md#limits-and-discrimination) is $\sum_j\log(1+2^{-n g_j})$. For $g_j=4$ it is at most $1/L$. For the massless dispersion $g_j=4|j|_\infty/L$, the subcube of side $\lfloor L/(4n)\rfloor$ contributes at least $\log(3/2)$ per mode, violating every exponent below three. Rounding time up to a lattice step preserves these orders. A frozen independent sign contributes only $\log 2$ and creates another vacuum. A countable product of signs at rates $1/i$ has simple vacuum and zero edge by the finite sign-product basis. All these comparisons preserve the fast measurements. They test the inference from the measured subspace, without claiming Wilson locality. In particular GA30's spatial differences cannot detect an extra translation-invariant label.

**Decision.** Under the specified inputs exclude the growing spans of §1 as carriers of a second vacuum, even with arbitrary nonlinear processing and vanishing event masses. In the scalar case at exceptional couplings seek a common bound on both the mean differences and the low-frequency excess on invariant conditionings. Retain the full pin test of AP233 for directions outside the measured algebra. The unselected vacuum on the total space, a nontrivial interacting match and a physical edge are open.

**Method and checks.** Read Yi Han, [Simplicity of singular value spectrum of random matrices and two-point quantitative invertibility](https://arxiv.org/pdf/2502.13819#page=12), Definition 2.6 and Proposition 2.15 through (2.8), and [On the rank of a random symmetric matrix in the large deviation regime](https://arxiv.org/pdf/2506.01155#page=10), Definition 2.7, Proposition 3.1 and Lemma 3.2 proof (3.2)–(3.4). The first proof separates a nearly sparse half, conditions on two blocks and nets the retained coordinates. The second restores independence by using only one off-diagonal block and conditioning on its complement. Here the opposite links give conditional tests only in separated classes. The correlated gradient on the nearly sparse part instead needs the small deterministic union from maximum volume and the two-stage lattice inversion (7). Neither random matrix theorem is applied to Wilson links.

Compared CC246–247, SM241, AP233, SD244 and GA30. Main and open-PR searches for Wilson gradient Malliavin, Wilson sparse vacuum and Wilson compact curl returned no direct derivation. The [#10114 description](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10114) distinguishes a local chart from the full target. [Finite checks](crit248.py) use rational quaternion rotations and exact inversion of 320 coupled face columns, a four-column local obstruction, a nonunit score Jacobian, and the static and heat controls. An early test overextended the coarse asymptotic heat lower at $n=8$ where $\lfloor L/(4n)\rfloor^3/3<L$. The runner keeps this negative control. Run with python3 -E crit248.py. No independent or formal verification.


## 7. Scalar measurements at exceptional couplings

There is a third class for **both** conclusions of (1), still without a diffuseness condition. Allow all arrays at every tuning with at most $N\le\beta^{2a-\delta}$ faces in the union of their supports, for fixed $0<\delta<2a$. Take $a=5/8$ on DA33.1 alone for the periodic mean, or $a=21/20$ on the stronger periodic mean input [UT34H (10)](tensor34-high.md) with its stated margins. Use [AN34 (4)](scalar34.md)'s finite signed cell estimate in either case.

Indeed put $\epsilon=C\beta^{-a}\log^C(2\beta)$. The periodic mean per site has the form $9/2+d/\beta+O(\epsilon)$, using $d=0$ in the first case. By (2) and one-sided slopes the very same estimate holds in each $\nu$. Extend (2) to any finitely supported real cell weights $a_x$, $|a_x|\le1/2$. Double an enclosing box with the entire labeled pattern, compare to the periodic law as in (2), and **before** taking roots apply AN34 (4) on the resulting large torus, undoing its centering. Each original label occurs with the same doubling multiplicity. Thus the uncentered log moment costs at most $\sum_x[p((1-a_x)\beta)-p(\beta)]$. This uses no separate pressure-curvature assumption.

For the scalar cell mark $F_x$ centered in $\nu$, take weights $\pm t z_x$ with $\|z\|_2\le C$ and $\|z\|_1\le C\sqrt N$. Integration of the periodic mean at shifted couplings before taking the pressure limit gives
$$
 \log E_\nu e^{\pm t\sum_x z_x F_x}
 \le (9/4+C/\beta+Ct)t^2\|z\|_2^2+C\epsilon t\sqrt N
$$
for small positive $t$. Average the two bounds after exponentiating and use $\cosh y\ge1+y^2/2$ at $t=(\epsilon\sqrt N)^{1/2}$. The variance is at most $(9/2)\|z\|_2^2+C(\beta^{-1}+t)$. Infinite summable coefficients follow by finite truncation and boundedness at fixed coupling.

In §2 the rectangle estimate for $r\le |q|_\infty$ up to the fixed small radius still holds. Directly average $S(s)\ge(1-C(h/r)^2)S(q)$ over that rectangle and divide by the factor on the right, using bounded $S^0$, with no upper premise on $S$. Inside $|q|_\infty<r$ multiply $u=\mathbf1^*M^{-1}v/6$ by a smooth real even cutoff equal to one there, zero outside $2r$, dilated from one fixed function taking values in $[0,1]$. The resulting Fourier coefficients $z$ are real and satisfy the preceding bounds, since $\|v\|_2=1$, its coefficient first norm is at most $\sqrt N$, and the cutoff times each entry of $M^{-1}$ has coefficients bounded by $C r^4(1+r|x|)^{-6}$ by rescaling and six integrations by parts. Subtract the reference scalar variance, using $S^0=9/2+O(r^2)$ there. For the positive corrected difference measure of §2 this bounds its scalar integral weighted by $|u|^2$ over the inner cube, **including** any atom, by $C(\beta^{-1/10}+r^2+t)$. The outer part of the cutoff can be dropped by positivity. Positive-form Cauchy with the traceless bound finishes (3) with
$$
 \Delta\le Ck(\beta^{-1/200}+t)
$$
for the vector centered separately in $\nu$. Its mean shift from the prescribed centering is at most $C\sqrt k\,\epsilon\sqrt N$, by the one-sided slope estimate. This costs the shift times $L_1$ in (5). Take $\tau=\beta^{-\min(1/1000,\delta/32)}$ in §5. Then $t\le C\beta^{-\delta/4}\log^C(2\beta)$ and all errors still vanish. In particular standardized rare readings of these scalar sums cannot carry a second vacuum even at a pressure exception. For arrays on unrestricted supports with nonzero scalar component the exceptional case remains open.


## 8. A vacuum hidden even in the measured coordinates

Here is a stronger adversarial test of the inference from (1). A row has $d$ independent standard normals $X_i$ and a fair sign $B=\prod_i\operatorname{sgn}X_i$. Evolve the sign at any rate, including zero, redrawing each row independently given its sign. This is a reversible positive transfer. The full readings determine the sign exactly. Yet uniformly over **all** rank-$k$ orthogonal projections $P$ of the row, the laws of $PX$ conditioned on either sign are within
$$
                      C(d^{-1/8}+\sqrt k\,d^{-1/4})
$$
in total variation of the unconditional projection. Thus even an invariant sign in the generated row algebra can escape every such test for $k=o(\sqrt d)$.

Indeed take the set $I$ of at least $d/2$ indices with $P_{ii}\le2k/d$, assuming $2k/d\le1/4$. Put $v_i=(1-P)e_i/\sqrt{1-P_{ii}}$, $Z_i=v_i\cdot X$, $A_i=\{|Z_i|\le a\}$ for $a=d^{-1/4}$, $p=\Pr(A_i)\asymp a$. The average of $1_{A_i}/p$ over $I$ differs from one in first norm by at most $C((da)^{-1/2}+\sqrt{k/d}/a)$. Replace $Z_i$ by $X_i$ to get the independent variance bound. Their interval indicators disagree with probability at most $C\sqrt{k/d}$ by writing $X_i=\sqrt{1-P_{ii}}Z_i+N_i$ with independent residual of variance $P_{ii}$, and conditioning on $N_i$.

Reflection of $X$ across $v_i^\perp$ preserves $PX,A_i$ and the Gaussian law. The probability on $A_i$ that coordinate $i$ fails to flip sign is at most $C\sqrt{k/d}$ before dividing by $p$, by the same residual decomposition. For each other coordinate $j$, the analogous independent residual has variance at least $1/2$. On $A_i$ the joint probability that $j$ flips is at most $Cpa |(v_i)_j|$. Summing costs at most $Cpa\sqrt k$ by Cauchy. Pair reflected samples in $E[B f(PX)1_{A_i}]$ for $|f|\le1$. Unless one of these failures occurs the two terms cancel. Average over $I$, divide by $p$ and use the first-norm bound. This proves the assertion since conditioning on either sign multiplies the row law by $1\pm B$. A record from other times adds no information beyond the sign in this comparison. This example has no Wilson locality premise.

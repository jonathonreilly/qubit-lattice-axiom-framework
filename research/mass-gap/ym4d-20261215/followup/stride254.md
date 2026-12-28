# JS254. A uniform loss for growing lists of arbitrary observation times

28 December 2026 UTC. Same-family working proof on [SC254 §§2–7](slice254.md), including its LL247 inputs and the terminal correction at 6d5033ed, and the score, gauge and heat inputs of [JH253 §§1–4,7](joint253.md). This gives an actual upper for every split of a growing set of directions in [CW251](crit251.md). It is separate from the erasure necessity in [DM254](margin254.md).

## 1. Result

Use the true finite-side stationary temporal-gauge Wilson SU(2) chain of JH253 with $8\mid s$, both spatial half weights, Perron conjugation and division, $\beta\asymp\log m$, $s/m\to\infty$. Use any fixed connected finite spatial graph in $\mathbb Z^3$, translated into the torus. Fix $a,A>0$. Take every real gauge-invariant unit $f$ of form cost at most $a/m$. Tilt the stationary path by $f^2$ at one time in or just before the interval of readings, of length at most $A\beta$. All constants may depend on these fixed choices. Write $B=\lfloor\beta^{1/8}\rfloor$.

Break the selected times into consecutive groups with at least $\beta^{1/4}$ steps from the last time of one to the first of the next. Within each group keep **all** rows from the first through the last. Write $j$ for the number of groups and $T$ for the sum of these lengths in rows. For every fixed $\epsilon>0$ the tilted law of all the graph links read in these groups has variation distance $o(1)$ from its true equilibrium law uniformly for
$$
                 j\le \beta^{1/8-\epsilon},\qquad
                         T=o(\sqrt\beta).                            \tag{1}
$$
In particular **any** $\lfloor\beta^{1/8-\epsilon}\rfloor$ times at arbitrary spacings in the window suffice for this conclusion, by grouping across gaps shorter than $\beta^{1/4}$. The previous arbitrary-time exponent in JH253 §7 is $1/10000$.

On [FP251 §§1–4](forest251.md)'s assumptions for directions, including the specified prior and $k/(\beta N)\to\infty$, for **all** block tests whose residual after its deletions fits these readings on one fixed patch,
$$
               \min\{D_k(A_+),D_k(A_-)\}^{1/k}\le1/2+o(1),          \tag{2}
$$
where $A_-,A_+$ are complementary. Enlarge the fixed graph to include every incident face for the posterior. Indeed apply (1) to both moments in FP251 (5), shifting the tilt into the window at first-norm cost $O_a(\sqrt{\beta/m})$. After the common posterior and the common randomization of deleted entries the two equilibrium probabilities still sum to one. First take the joint limit at fixed band budget, then let the budget tend to infinity, so the empty legs cost zero in the limit. This gives (2) also for tests involving additional whole forests and long paths admitted by FP251.

We use the spatial tree transports $L_v$, nonroot vertices $\mathcal V$, spatial chords $C_e$ off the tree and increments $W_v(t,t')=L_v(t')L_v(t)^{-1}$ of JH253 §1. The initial transports are independent product Haar, independent of these chords and increments, by time-constant gauge changes at the nonroots. Inside a group keep all chords and successive increments. Between groups keep one increment vector per gap. These data with the initial transports recover every reading by multiplication. The equations below compare whole laws, without restricting the test to products of individual observables.

## 2. Correct the walk by exponentiating one curvature sum

For the matrix estimate use JH253 notation $R$ for the resistance Gram, $\pi$ for a product representation of dimensions $d_v$, $D^2=\sum_v(d_v^2-1)$ and $K$ for its heat generator. The original transition is $P$. Set $\lambda=\sqrt\beta$. For a gap of length $l\ge\beta^{1/4}$ put $k_l=\max(1,\sqrt{\beta/l})$, $H=(\log\beta)^2$. Uniformly when all $d_v\le H k_l$ we will prove
$$
 \|P^l(f\pi(L))- f e^{-lK/\beta}\pi(L)\|_2
                        \le C(\log\beta)^C\beta^{-1/8}.              \tag{3}
$$
The norm uses stationary expectation and normalized Hilbert–Schmidt squares. All powers of logs below are fixed. There is no dependence of their exponents on the matrix dimensions.

**Compact approximants.** Count positive spatial edges once. Use $G$ for the gradient in the tail-minus-head convention, $d_s$ for the spatial curl, and $\Delta$ for the positive scalar lattice Laplacian acting on each component in $\mathbb Z^3$. For a fixed unit tree walk $b_v$ from the root $o$ to $v$, write
$$
 \phi_v=\Delta^{-1}G^* b_v,\qquad
 \eta_v=\Delta^{-1}d_s b_v,\qquad b_v=G\phi_v+d_s^*\eta_v .
$$
The last identity holds by Fourier symbols since $GG^*+d_s^*d_s=\Delta$. Both potentials at distance $r$ have norm bounded by $C(1+r)^{-2}$ and their first differences by $C(1+r)^{-3}$. Indeed each symbol is a smooth multiplier away from zero and has derivatives of order $j$ bounded near zero by $C_j|p|^{d-1-j}$ with $d=0,1$ respectively. Split a smooth cutoff about zero into dyadic annuli of radii $u$. Rescaling and integrating four times in the largest coordinate gives $C u^{2+d}(1+ur)^{-4}$ on a shell. Sum and use four integrations on the remaining smooth part. This also shows the potentials are square summable.

Cut both off by the same real function $\chi$ equal to one through radius $n=\lfloor\beta^{1/12}\rfloor$, zero from $2n$ on, with differences bounded by $C/n$. Write $\widehat\phi,\widehat\eta$ for these products and $I_v=b_v-d_s^*\widehat\eta_v$. Then
$$
\begin{aligned}
 \|I_v\|_1&\le C\log(2n),\quad
 \|\widehat\eta_v\|_1\le C n,\quad
 \|\widehat\eta_v\|_2+\|\widehat\phi_v\|_2\le C,\\
 \langle I_v,I_w\rangle&=R_{vw}+O(n^{-3}),\qquad
 \langle G\widehat\phi_v,G\widehat\phi_w\rangle=R_{vw}+O(n^{-3}),\\
 \widehat\phi_v(o)-\widehat\phi_v(w)&=R_{vw}.
\end{aligned}                                                       \tag{4}
$$
For the first Gram the error is a pairing of coexact errors, orthogonal to gradients. Their squared norms cost $O(n^{-3})$ by the shell bounds. For the second all changes are outside radius $n-O(1)$ where both squared norms have this bound. For the last identity pair $G\phi_v$ with $b_w$ and use the gradient projection, unchanged at the two endpoints. These cancellations avoid a square root loss in the approximation of the Gram.

For each spatial face $p$ in the support, choose a coordinate path of length $O(n)$ from the root to its base and denote by $U_p^o$ its plaquette word transported back along this path. Use the same convention on successive rows. The new transports are
$$
 \Xi_v=-\sum_p \widehat\eta_v(p)\operatorname{Im}U_p^o,\qquad
                      L'_v=\exp(\Xi_v)L_v .                         \tag{5}
$$
Here and below the imaginary quaternion is a three-vector. This preserves the exact unit norm in every representation. A signed sum of high-dimensional matrix products need not do so.

## 3. The recovered crossing energy

Let $M$ be the spectral projection for one eigenvalue $\alpha D^2$ of $K$, divided by its normalized Hilbert–Schmidt norm, $D>0$. Then $c\le\alpha\le C$ by JH253 (1). Define
$$
 F=f M\pi(L),\qquad F'=f M\pi(L'),\qquad
                    A_D=\beta(1-P)/D^2 .
$$
We prove
$$
 \|F-F'\|_2\le C D/\lambda,\qquad
 \langle F',A_D F'\rangle\le\alpha+C\beta^{-1/4}(\log\beta)^2 .       \tag{6}
$$

First record a variance consequence of SC254. In its chart in a four-box of side $B$ about a single crossing, for any deterministic scalar linear curl combination $a\cdot dz$ supported on interior faces with fixed fractional margin,
$$
 E_{\rm good}E_\nu |a\cdot dz|^2\le
       (1+C B^2/\lambda)\|a\|_2^2+C B^{-4}\|a\|_1^2 .              \tag{7}
$$
Use the tilt outside the box, shifted by $O(B)$ if necessary. The formula is per color. The Riesz vector $v$ has curl norm at most $\|a\|_2$. At a given good exterior integrate the directional derivative of $v\cdot(z-u)$ times the density, in curl orthonormal coordinates, with the cutoff from SC254 (13). Thus its centered second moment equals
$|v|_d^2-E_\nu[(v\cdot(z-u))\partial_v R_{\rm rem}]$
up to $O(\beta^{-50})|v|_d^2$, where $R_{\rm rem}$ is the chart remainder there. The transition region has probability $O(\beta^{-140})$ and all polynomial factors are bounded as in that proof. The centered second moment is at most $2|v|_d^2$ by SC254 §3. After averaging, (13) there applied to the single deterministic direction and Cauchy give the $C B^2/\lambda$ correction. The squared conditional mean costs the last term by SC254 (12). This proves (7). In particular a worst-case Hessian bound is unnecessary.

Every path used in (5) stays deep inside this box for large $\beta$. In its common axial frame the fourth norm of a regular link chord is $O(\sqrt B/\lambda)$ by SC254 (11) and the fourth norm of a plaquette chord is $O(1/\lambda)$. Consequently the scaled imaginary part of a transported spatial plaquette, in the root frame of the box, differs from its linear curl by $O(n\sqrt B/\lambda+B/\lambda)$ in second norm. Indeed compare the conjugating path to identity by the chord sum, multiply by the plaquette chord and use fourth moments. The bare plaquette error uses products of two link chords. To express both rows in the **same** root frame, also transport the next root back by its one time link, which costs the same bound. The weighted sum of the errors costs at most $C(n^2\sqrt B+n B)/\lambda$ by (4). In particular
$$
              \|\Xi_v\|_2\le C/\lambda,\qquad
              \|\Xi_v\|_4\le C n/\lambda .                         \tag{8}
$$
Use (7) and (4) for the first and just the individual plaquette moments for the second. Rotations of the common root do not change these norms. All chart omissions are negligible by SC254 §2 and compactness with polynomial weights. Returning the shifted tilt for the original scaled observables also costs negligible moments, by boundedness at fixed cutoff and the exponentially small shift error.

With $X,Y$ the two rows in temporal gauge let $Z_v$ be $\lambda$ times the principal logarithm of $L'_v(Y)L'_v(X)^{-1}$. The cut locus has probability zero by absolute continuity in the tree transports, or one can use bounded logarithms and discard it at the quadratic error below. On restoring temporal links this word is a closed ribbon with the two corrections in (5), conjugated at the common starting root. In the box frame, up to orientation of all temporal curls, it satisfies
$$
      Z_v=\sum_e I_v(e)(d z)_{te}
               +O_{L^2}\big((n^2\sqrt B+nB+n^2)/\lambda\big).      \tag{9}
$$
In (9) express $Z_v$ after the common root rotation to that frame. The original fixed tree ribbon gives the flow $b_v$ with quadratic error $O(B/\lambda)$. The difference of the two spatial linear curls is the spatial curl of the temporal ribbons by $d^2=0$, with temporal orientation chosen as next minus current plus the two vertical terms. Hence (5) subtracts $d_s^*\widehat\eta_v$. For multiplying the two exponentials and the bare ribbon, the log error is at most a constant times the square of the sum of the two potential sizes and the ribbon chord. This follows by Taylor near zero and bounded principal angle elsewhere. By (8) the scaled error is $O(n^2/\lambda)$ in second norm. This establishes (9) with error $O(\beta^{-1/4})$ or smaller.

The true second moment matrix of the $Z_v$ under the one-end tilt is at most $(R\otimes I_3)+C\beta^{-1/4}(\log\beta)^2 I$ in form order. Indeed conjugation at the common root makes every color block scalar before gauge fixing. For any real combination take its squared three-vector norm, unchanged by the common rotation. Apply (7), (9) and (4), using $B^2/\lambda$, $B^{-4}$ and $n^{-3}$ all of order $\beta^{-1/4}$. For the log at $-1$ one can take zero when checking covariance, since tree-link right translations at nonroot endpoints leave the $\Xi_v$ fixed and give the asserted null sets.

For the skew-adjoint $J=\sum_{v,b}Z_v^b B_v^b/\lambda$ in the product representation, where $B_v^b$ are the three infinitesimal generators at $v$,
$$
              \|M(e^J-I)\|_{\rm HS}^2\le\|M J\|_{\rm HS}^2 .
$$
Use spectral calculus for $J$ before tracing against $M^*M$. Thus the one-end weighted energy bound follows from the second moment matrix with no large-dimension Taylor error. The main term divided by $2D^2$ is $\alpha$ by the definition of $K$ and cyclicity. The error uses $\sum_{v,b}\|M B_v^b\|_{\rm HS}^2=D^2$. Moving $f$ across the crossing costs at most $C\sqrt{\beta/m}/D$ in the square root of the energy. Finally (8) and the same exponential inequality give the first bound in (6).

## 4. The resolvent and a single gap against its entire past

Use the simultaneous gauge derivative in JH253 (4) with $\widehat\phi_v$ and the **original** tree, extended with root paths of length $O(n)$ on the support and its neighbors. Contract the fixed tree before a breadth-first extension. In the covariance of the score the replacement of $Y_j$ by $X_j$ costs $O(1/\lambda)$ after division by $\beta$ for unit coefficient lists. The transport back to a common frame costs $O(n^2/\lambda)$, using the filling of each length-$O(n)$ loop and the one-face bound. Indeed on each edge both errors carry a bound proportional to the sum of squares of the endpoint potentials and this sum over edges is bounded by (4). The mean errors concern individual links before summation. The score Gram differs from $R\otimes I_3$ by $O(n^{-3}+n^2/\lambda)$. The simultaneous derivative on the original tree has **exact** coefficient $R_{vw}$ by (4). Consequently, writing $e=\beta^{-1/4}(\log\beta)^2$, for any test matrix field $G_0$,
$$
 2\alpha |\langle F,P G_0\rangle|
       \le \sqrt{(4\alpha+C e)\langle G_0,A_D G_0\rangle}.
$$
For clarity, translate both rows at each site along the potential times a fixed color transported back by the initial tree. On the initial row this left translates the tree coordinates and jointly conjugates the rooted chords, preserving Haar. On the next row the translation at fixed first row has conditional score $\beta\sum X_j\cdot\partial Y_j$, whose covariance is the mean negative second derivative. The derivative on $M B_v^b\pi(L)$ gives the ordered pair of generators with coefficient $\widehat\phi_v(o)-\widehat\phi_v(w)$. Subtract the zero pairing with $G_0(X)$ against the score, then use Cauchy and the common right unitary as in JH253 §2. No variable frame from (5) enters this integration by parts.

Put $U=(1+A_D)^{-1}$ and take $G_0=U P F$. For $z=\langle F,P G_0\rangle$ we have $\|G_0\|\ge z$ and $\langle G_0,A_D G_0\rangle=z-\|G_0\|^2$. Hence $z\le(1+\alpha)^{-1}+C e$. Removing the two factors of $P$ costs at most $2D^2/\beta$ by scalar calculus. Put $u=(1+\alpha)^{-1}$ and
$$
             S=\left\langle F',\frac{(A_D-\alpha)^2}{1+A_D} F'\right\rangle .
$$
Since **both** vectors are units, the difference of their $U$ forms equals that of their $U-u$ forms. Also $\|(U-u)F'\|\le\sqrt S$. By (6) and the scalar identity $S=\langle F',A_D F'\rangle-1-2\alpha+(1+\alpha)^2\langle F',U F'\rangle$,
$$
          S\le C(e+D^2/\beta)+C(D/\lambda)\sqrt S,\qquad
                         S\le C'(e+D^2/\beta).                      \tag{10}
$$
Using just the norm difference in the resolvent change would lose a square root at the lower gap threshold.

On $0\le x\le\beta/D^2$ the power $(1-D^2x/\beta)^l$ differs from its value at $\alpha$ by at most $C H^2 |x-\alpha|/\sqrt{1+x}$, by differentiation on a fixed compact interval and boundedness beyond it. At $\alpha$ replacing that value by the exponential costs $O(H^2D^2/\beta)$. Use (10) and return to $F$ at cost $O(D/\lambda)$, with $D/\lambda\le C H\beta^{-1/8}$. Sum in squared norms with the normalized ranks of the orthogonal projections as weights. For $D=0$ use displacement of $f$. This proves (3).

As a consequence, the joint law of **all** temporal-gauge past data through the initial row $t$ of a gap and its increment vector $W$ is within
$$
                         O_\delta(\beta^{-1/8+\delta})             \tag{11}
$$
in variation of that same past times the JH253 (2) joint heat law for $l$, for any fixed $\delta>0$. Take the tilt on an earlier padding row. For a past test of modulus at most one, move the two factors of $f$ to $t,t+l$ at negligible cost. After conditioning at $t$ apply (3) to every normalized translated character, cancel the earlier unitary and return the tilt, as in JH253 §7. The estimate is thus in variation of the signed coefficient in the past. For the higher modes the conditional estimate of JH253 §4 after fixing the past frames gives $\exp[-c l\min(d_*^2/\beta,d_*)]$, $d_*=\max d_v$. Its input is the single-vertex Haar integral in field at most $6\beta$ on each independent time increment in the restored construction. The heat law has the required tail by $K\ge cD^2$. The absolute sum including squared dimensions outside the cutoff is at most $C k_l^{3|\mathcal V|}e^{-cH}$.

Fourier inversion now bounds the variation of the density difference in the past, pointwise on the increment group, by $k_l^{3|\mathcal V|}$ times $C(\log\beta)^C\beta^{-1/8}$. Equivalently test against each bounded function of the past first. Integrate over chord balls of radii $\beta^{\delta/(6|\mathcal V|)}/k_l$ at identity, cancelling $k_l^{3|\mathcal V|}$ with their volume. Outside, use only the missed **comparison** mass because the total variation equals the mass of the positive part of comparison minus actual. Its coordinate moments of order $2p$ are at most $C_p k_l^{-2p}$ by applying the one-coordinate heat generator to the chord power as in JH253 §7. Choose $p$ large in terms of $\delta$ and the fixed graph. This proves (11), with no increment to treat for a trivial tree.

## 5. Shortening without a smoothing radius

The group following this gap will need $B$ steps of padding. Replace the incoming $W=W(t,t+l)$ by $W'=W(t,t+l-B)$ while keeping the whole history through $t$ and all short data of the next group. The squared Hellinger cost, using the full squared distance of square roots, is at most
$$
                              C B/l .                              \tag{12}
$$

To see this, restore the independent frame increments of JH253 §4. At fixed original projected rows, the initial frames are Haar and $\eta_j=g_j^{-1}g_{j+1}$ are independent across bonds under their normalized weights proportional to the temporal interactions. This construction gives the true unprojected readings after rotating the rows, including the invariant tilt. Keep those original rows, the frame history through $t$, the whole root path and all increments from the last $B$ steps onward. These pins include the future group's short data, since all earlier nonroot frames cancel there. The first $l-B$ increments remain independent, now at fixed root increments. On the nonroot vertices of the graph use products in the direct product group. Writing $P_0$ for the ordered product of these first increments, we have
$$
               W'=a P_0^{-1} b,\qquad W=V W',\qquad
                       V=W(t+l-B,t+l),
$$
where $a,b,V$ are fixed by the pins. This follows by writing the transformed paths $g_{j,o}L_v(j)g_{j,v}^{-1}$. Thus a fixed right translation of $P_0$ suffices, by a conjugate of $V^{-1}$.

Here is the conditional translation bound. For $d$ independent full nonroot increment rows $x_1,\ldots,x_d$ and a fixed product translation $\exp Z$ supported on the chosen vertices, one must implement $P_0\mapsto P_0\exp Z$. Prescribing new prefixes $(x_1\cdots x_j)\exp(jZ/d)$ can charge an order-one conjugation on each bond. Use the **suffixes** $S_j=x_j\cdots x_d$, $S_{d+1}=1$, and prescribe the new suffix $S_j\exp((d+1-j)Z/d)$. Then
$$
                 x'_j=x_j S_{j+1}\exp(Z/d) S_{j+1}^{-1}.
$$
The transform is triangular from the end and preserves product Haar. Given the later original rows each right multiplier is fixed, has the original support and squared angle $|Z|^2/d^2$. The first derivative of its action change has mean zero by Haar integration at that one bond. The second derivative costs at most $C\beta |Z|^2/d^2$ by bounded incident edges, also at fixed root increment. Sum to bound relative entropy by $C\beta |Z|^2/d$. Only the needed coordinates of the product need be observed. For the translation above $|Z|^2\le C\sum_v|1-V_v|^2$ using shortest angles. By [CY252 (3)](cycle252.md) and the fixed tree the expectation of this sum is $O(B/\beta)$. Integrate before forgetting the pins, use $d=l-B$ and the bound of squared Hellinger by entropy. This proves (12).

## 6. Release a group, with the incoming root frame accounted for

Consider a group of length $T_i$ starting at $t'$. Keep the **whole** past through $t'-B$. There is a reference law of the group's short data, independent of the tilt and past, whose product with the actual past differs from the joint law in squared Hellinger by at most
$$
                       C(T_i+B)/B^4 .                              \tag{13}
$$

We give details because applying SC254 to the group marginal and forgetting the incoming orientation could yield a false conditional comparison. Use the SC254 axial box of side $B$ with time padding $B$ on both sides. Take a fixed spatial cube containing the graph with root $o$ at its low corner, enlarging the graph by fixed paths to such a root at the outset as needed. In SC254 §6 use this $o$ instead of the corner of the enlarged cube $J$, allowing negative runs in the same order $y,z,x$ to reach $J$. The lengths and strip counts stay bounded by $Cr$, and the axial edges still agree since $x$ is last. Shift the tilt before the earliest box. Restore time links starting at the cut, so the past stays in the exterior. In the chart include in the observed free list also the $B$ temporal edges at $o$ from the cut to the first observed row. The incoming root transport cannot be discarded. No other leading edges are required. Use the subspace in SC254 §5 enlarged by just these evaluation vectors, hence of dimension $O(T_i+B)$.

Use SC254 (16) with the ordinary fixed patch on the observed interval. There $\phi_o=0$ on every slice, $a_{o,t}=b_t=u_{o,t}$ on the root temporal edges and the local correction $k$ vanishes on those edges. Extend the increments $g_tg_{t+1}^{-1}=q(b_t)$ back to the cut, with $g_{\rm cut}=1$. On the extra leading edges use $a=b_t$ and zero endpoint potentials in (19), giving the exact link $g_t q(w_{o,t})g_{t+1}^{-1}$. This agrees at the join since $\phi_o=0$. The first leading edge has its lower endpoint on the cap and is free. These are all regular temporal edges. SC254 (7), (11) hold for those framed links too, by the auxiliary-box argument with a tilt shift for the unconditional moments. Its mean curl estimate (12) is used **only** for the localized $k$ near the ordinary observed group. For the extra edges (20) requires only the fourth moments of $b_t,w_{o,t}$. The minimum-energy rotation estimate (18) applies to arbitrary sets of the observed free coordinates by the same zero extension and includes the terminal variation on shifted edges. The cutoff for the reference Gaussian uses the same enlarged list. Thus (13)–(22) of SC254 give an averaged reverse entropy upper $C(T_i+B)/B^4$ on good exteriors for precisely this trial, with its polynomially small omitted terms.

In physical temporal gauge, internal $W$ and $C$ are words based at the root, transported back by the leading column. Intermediate nonroot columns before the group cancel. The $g$ factors cancel likewise back to the cut. The change from the axial boundary frame to the original cut frame is a single common conjugation determined by the exterior. The new Gaussian reference with radial cutoffs is invariant under that conjugation, so its induced short-data law is the same at every retained exterior. The actual short-data word at fixed exterior needs no new Haar randomization. Apply the entropy comparison before the word map as in SC254 §7. Use squared Hellinger at most two on discarded exteriors, and project the exterior to the past. This proves (13).

## 7. Sum conditional costs under the actual history

For each group after the first consider the pair of incoming increment and short data, together with the past through the end of the preceding group. Compare with the same past times independent heat and short reference. First shorten the increment by (12). It is now available at the cut in (13), so apply that bound while retaining the shortened increment. Return its marginal to the unshortened one by (12) again and apply (11), using that squared Hellinger is at most twice total variation. The squared triangle inequality costs an absolute factor. For the first group use (13) alone. Project each past to just the preceding pairs. Because the past marginal is unchanged, we have bounded the sum of one-step squared Hellinger distances to the proposed product kernels, **averaged under the actual histories**, by
$$
       E_*\le C_\delta\{j\beta^{-1/8+\delta}+j B/\beta^{1/4}
                                     +(T+j B)/B^4\}.               \tag{14}
$$

Here is the probability argument for this order of averaging. For a law $P_0$ with sequential conditionals and a proposed product law $Q_0$, stop both histories the first time the prefix likelihood $dQ_0/dP_0$ exceeds four, including a singular arrival, or at the end. Use a common absorbing continuation. In the affinity recursion each loss is half the conditional squared Hellinger times the square root of the pair of prefix densities. Before exit this weight is at most twice the $P_0$ prefix density. Thus the stopped squared Hellinger is at most $2 E_*$. This follows directly by factoring both densities in the integral of their geometric mean, using the sum of the two kernels as local dominating measure. On the threshold exit set the squared difference of stopped square roots is at least one quarter of the stopped $Q_0$ density and at least the stopped $P_0$ density. Both exit masses are therefore $O(E_*)$. Outside the exit the full measures equal their stopped versions. This proves squared Hellinger $O(E_*)$ on the full history, with no assumption of equivalence. An unstopped chain rule with the actual-history weights would not be an identity.

Use $0<\delta<\epsilon$ in (14). It tends to zero under (1), including the contribution of the incoming frame. Adjoin the independent initial tree transports. Equilibrium satisfies the identical comparison to the same references, by taking $f=1$. This proves (1) and hence (2).

**Boundary of the estimate.** The exponent in (1) is not a lower bound on how many readings must have a visible ordinary signal. It excludes all the stated tests as witnesses for *two* nearly persistent restrictions. At $T\asymp\beta$ the term $T/B^4$ in (14) grows like $\sqrt\beta$. Cutting into more groups creates incoming and intervening readings which cannot be dropped in an arbitrary event. The distant-pair example in DM254 §6 can hide its sign even from a full time list on a fixed spatial graph if the partners never occur together. It passes (1) while a global split has both rates tending to one. The conditional Wilson response of the remaining links is still needed.

**Checks and sources.** [Finite controls](stride254.py) check the compact correction in real cochains, the orientation of the suffix rotations, the resolvent cancellation and a sequential comparison including singular transitions. For (3) the two inputs from JH253 used beyond the local chart are its simultaneous score identity (4) and high-mode estimate of §4, with the chord displacement from CY252. For (13) the trial changes the leading root column before forming the short words, in contrast to applying a marginal estimate after conditioning. Main searches at de138ed5e845d9bce916d6c91d4e20b413fc55f6 for “Wilson joint increment”, “Wilson temporal resistance” and open PR searches “Wilson heat increments”, “Wilson temporal resistance” gave no matches. No outside spectral expansion for the interacting theory was used. Independent review and formal verification remain open.

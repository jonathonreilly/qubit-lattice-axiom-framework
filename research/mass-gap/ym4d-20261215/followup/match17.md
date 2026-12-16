# Exterior total-variation decoupling of tiny Wilson gauge-invariant cells

OpenAI Codex matching worker, 15 December 2026. Working estimate for pure four-dimensional isotropic Wilson SU(2). This closes a limited negative test of survival of local bounded words. Inputs are the elementary and rectangular moments in [ward10](ward10.md), the rooted dyadic variation in [signed11](signed11.md), the Stokes bound (S11.1) of [stokes11](stokes11.md), and their cylinder versions in [plaquette14](plaquette14.md). We do not require the recent high-order expansion at macroscopic packet radii or a passing seed for the estimate itself. It is a same-lineage argument, not an independent certification of those inputs.

## Uniform statement and geometry

Put $\lambda=\sqrt\beta\to\infty$ and let $R$ be the first dyadic integer at least $\sqrt\lambda$. Let $B$ be a dyadic cube of sites of side $b\ge2$, with $b\le R/4$. Choose a dyadic grid of outer side $64R$ containing $B$ as an aligned cell with distance at least $8R$ to the outer boundary. Use an even periodic cylinder with $T\ge L\ge1024R$ and $L\ge\log\beta$, then let $T\to\infty$ at fixed $L,\beta$. The following also holds on equal four-periods without taking the infinite-time limit. For $A$ measurable in the links outside the whole outer cell, $|A|\le1$, and $M$ any measurable **gauge-invariant** function of the internal links of $B$, $|M|\le1$, we claim a bound uniform over both marks, including cutoff-dependent and discontinuous marks. Set $d=3s$, where $s$ is the number of internal positive edges not belonging to the dyadic tree, so $d\le12b^4$. For $0<\sigma\le1$, $H\ge1$, and a fixed absolute $C$ (enlarge it between occurrences), the bound is

$$
 |\mathbb E[AM]-\mathbb E A\,\mathbb EM|
 \le C\frac{b^6}{\lambda^2}+C d\sigma+
 C\frac{b^6+d\sigma^2}{H^2}
 +C^d(2H)^d(1+d)\sigma^{-d-2}\,
       b^9\lambda^{-1/2}\log^C(2\lambda).                    \tag{T17.1}
$$

In particular for fixed $b$ the right side tends to zero at a power rate up to logs. The stronger Stein bound (T17.8) below also proves full joint variation convergence for $b\le\lambda^\alpha$ for every fixed $0<\alpha<1/21$. The convergence also holds for all dyadic $b$ with
$$
 b^4\le \frac{1}{1000}\frac{\log\lambda}{\log\log\lambda}
                                                               \tag{T17.2}
$$
when $\lambda$ is sufficiently large. The claim on the cylinder only needs exterior marks of finite support for Perron passage, which can have support increasing arbitrarily with the cutoff. Extension to the exterior sigma-algebra at fixed infinite time then follows by conditional expectations onto finite sets and martingale convergence.

## One localized Ward identity, arbitrary exterior multiplier

Use the exact normalized Wilson law $Z^{-1}\exp(-\beta H_W)\prod dU_e$, where $H_W$ is the sum of $1-\operatorname{Re}U_p$. Write $F_i$ for one color component of $\lambda\operatorname{Im}(G_xU_pG_x^{-1})$ for an internally supported plaquette of $B$; here $G_x$ is the common dyadic path from the lower outer corner. All local marks in this proof are expressed in this single common frame. Define $P=d_{\rm lat}d_{\rm lat}^*\Delta^{-1}$ on two-forms on $\mathbb Z^4$, tensored with the color identity; $d_{\rm lat}$ denotes the form differential, not the coordinate count $d$ in the statement.

For deterministic real $f=(f_i)$ supported on internal faces of $B$ let $X_f=\langle f,F\rangle$, $Y=Ae^{itX_f}$, $0\le t\le1$. The first singleton Ward step of [signed11](signed11.md), before any signed stopping iterations, gives
$$
 \left|\mathbb E[F_iY]-it\sum_j P_{ij}f_j\mathbb E Y\right|
 \le C\left[(R^{-1}+R/\lambda)\log^C(2R)
             +\frac{b}{\lambda}\|f\|_1\right].               \tag{T17.3}
$$
Here the norm of $A$ is absorbed in the constant. To specify the uniformity and the action normalization, for singleton $i$ decompose its unit test as $d_{\rm lat}h+d_{\rm lat}^*l+q$, cutting the Green potentials at radius $R$, with $|h(y)|+|l(y)|\le CK(y-z_i)$ and $K(y)=(1+|y|)^{-3}$. On $B$ the cutoff equals one so $d_{\rm lat}h$ on the marked faces is precisely the column of $P$. The residual $q$ is supported on the cutoff annulus and satisfies $|q|\le CR^{-4}$ and first differences $\le CR^{-5}$. Apply (S11.1) for the leftover $\langle q,F\rangle$ in second norm. Its cost is at most $C(R^{-1}+R/\lambda)\log^C(2R)$. The Ward equality is $\lambda\mathbb E[Y D_h H_W]=\lambda^{-1}\mathbb E[D_hY]$, using the divergence-free rooted vector field (W11.2). All varied edges are in the outer cell; $D_h A=0$. For measurable $A$ this is integration by parts on the internal Haar coordinates with exterior coordinates held fixed, followed by integration against their true joint density. No uniform conditional estimates or product law were used.

More explicitly, the action and cube discrepancies left by this step on a face at $y$ are bounded in first moment per unit coefficient by $C s_y/\lambda$, using the first-transport term $|1-V_e|\,\lambda|1-Q_p|$ and the cube product terms $\lambda|1-Q_p|\,|1-Q_{p'}|$ of (W11.4)–(W11.6). Cauchy–Schwarz and the rectangular bound (W10.6) suffice. The seam size $s_y$ is the maximum neighboring-edge common cell side with fixed margin. On a ball of radius $h_0$ the number of edges near seams of spacing $a$ is $O(h_0^4/a+h_0^3)$, uniformly in the grid offset. Multiply by $Ca$, sum over dyadic $a\le64R$, then by $K$ on dyadic shells. This gives $\sum_y K(y-z_i)s_y\le CR\log^2(2R)$ for arbitrary offsets. Thus there is no unfavorable seam choice or expected change of gauge frame in (T17.3).

For the differentiated phase, (W11.2) and the uniform $O(1)$ path sum of $K$ show $\|\lambda^{-1}D_hF_j-P_{ij}\|_1\le Cb/\lambda$. Only the actual four face edges are needed for their transport error and each is internal to the aligned $B$; their common-cell sides are at most $b$. The term from the outer path commutator is controlled by the elementary moment alone. This verifies the second term of (T17.3) for arbitrary deterministic frequencies. The proof uses only the first Ward step and the stated moments, with uniform constants on the cylinder geometries of plaquette14.

Let $\psi_A(t)=\mathbb E[Ae^{itX_f}]$. Multiplying (T17.3) by $if_i$ and summing gives
$$
 |\psi_A'(t)+t v\psi_A(t)|\le C[\|f\|_1(R^{-1}+R/\lambda)
             \log^C(2R)+(b/\lambda)\|f\|_1^2],
 \qquad v=\langle f,Pf\rangle\ge0 .
$$
Solve forward from $\psi_A(0)=\mathbb EA$. Since the integrating factor from $t$ to 1 after inversion is $e^{-v(1-t^2)/2}\le1$, there is no loss exponential in the frequency. At $t=1$,
$$
 |\mathbb E[Ae^{iX_f}]-\mathbb E A\,e^{-v/2}|
 \le C(\|f\|_1+ b\|f\|_1^2)\lambda^{-1/2}\log^C(2\lambda).
                                                               \tag{T17.4}
$$
The linear term and the quadratic term come from their actual separate sources, so for the quadratic term we retain $b/\lambda$ rather than its looser bound when useful.

## Coordinates of every gauge-invariant internal mark

In the outer dyadic gauge the tree links equal the identity. Every local gauge-invariant mark can be written as a measurable function of the $s$ non-tree internal link holonomies $V_e=G_xU_eG_y^{-1}$ (for tree edges the entry is identically one). Indeed restriction of the common gauge to $B$ is an allowed gauge transformation of the internal graph; the common prefix to the lower corner of $B$ can only conjugate all remaining coordinates together.

Let $X_e=\lambda\operatorname{Im}V_e\in\mathbb R^3$, and $X\in\mathbb R^d$ concatenate these. We use the rectangular estimate and an elementary linearization within this single cell:
$$
 \|1-V_e\|_2\le C b/\lambda,\qquad
 \left\|X_e-\sum_p a_{ep}F_p\right\|_1\le Cb^4/\lambda,
 \qquad \sum_p|a_{ep}|\le Cb^2.                               \tag{T17.5}
$$
Here $F_p$ denotes the three-vector and $a_{ep}$ is a deterministic signed face list with possible multiplicities, obtained by sorting the two monotone tails and the step with a fixed coordinate order. To verify the linearization, after canceling the common prefix to $B$ the two tails and one step have total length $O(b)$. Unit swaps sort the path to the same straight coordinate order, giving a list of at most $Cb^2$ elementary faces based at intermediate vertices of $B$, each transported by a monotone intermediate segment list of length $O(b)$. All intermediate vertices remain inside $B$ because the two complete forward paths have the same endpoint and nonnegative coordinate increments. Compare each transport to its own dyadic path by sorting two such monotone paths using at most $Cb^2$ unit swaps. Its relative holonomy has second norm of the deviation at most $Cb^2/\lambda$ by elementary moments. Replacing the face by the common-frame face costs $O(b^2/\lambda^2)$ in first norm before scaling, by Cauchy–Schwarz on the relative holonomy deviation and the face deviation. Meanwhile the imaginary part of a product of $N$ unit quaternions differs from the sum of their imaginary parts by at most $C\sum_{i<j}|1-W_i||1-W_j|$, by expanding one multiplicand about identity at each step and telescoping. Its expectation here is at most $Cb^4/\lambda^2$. Multiplying these costs by $\lambda$ proves the second inequality. The first follows from the geometric rectangle sorting (W10.6)–(W10.7), which replaces area by its square root.

For $\xi\in\mathbb R^d$, the linearized test for $\langle\xi,X\rangle$ has $\|f\|_1\le Cb^2\sqrt d |\xi|\le Cb^4|\xi|$. Apply (T17.4) and (T17.5), using $|e^{iv}-e^{iw}|\le |v-w|$ for real arguments, both with $A$ and with $A=1$. Gaussian terms cancel on subtracting. Thus
$$
 |\mathbb E[Ae^{i\langle\xi,X\rangle}]-
    \mathbb E A\,\mathbb E[e^{i\langle\xi,X\rangle}]|
 \le C b^9\lambda^{-1/2}\log^C(2\lambda)(1+|\xi|)^2 .        \tag{T17.6}
$$
The tails and the conversion cost are polynomial in $b$, also for growing $b$. Characteristic comparison alone is not total variation and cannot justify arbitrary measurable cutoff-dependent marks. The following density estimate is needed.

## Chart density and the cost of high dimension

Use the upper hemisphere coordinate chart $V_e=(\sqrt{1-|x_e|^2/\lambda^2},x_e/\lambda)$ with smooth cutoff $\chi(x_e/\lambda)$ between zero and one, equal to one on $|x_e|\le\lambda/4$ and zero on $|x_e|\ge\lambda/2$. Multiply the cutoffs over the non-tree links and denote the truncated pushforward density of the signed measure $A\,d\mathbb P$ by $p_A$. The removed mass in absolute variation is bounded by $Cb^6/\lambda^2$ by the first bound (T17.5) and the union bound over the $s$ edges. Also $\mathbb E|X|^2\le Cb^6$ by the same moment.

Condition all link coordinates other than the $s$ non-tree internal links. Their tree frames are fixed since they depend only on tree edges, and $A$ is fixed. The Haar chart Jacobian is proportional to $\lambda^{-3}(1-|x_e|^2/\lambda^2)^{-1/2}$ for each varied edge. On the stated support each component of its logarithmic derivative is $O(\lambda^{-1})$. A derivative in $x_e$ inserts a Lie generator of norm at most $C/\lambda$ in that link. Thus the logarithmic derivative of the Wilson weight in each such coordinate is at most $C\lambda\sum_{p\ni e}|\operatorname{Im}U_p|$. The unconditional moment bound from plaquette14 gives mean at most $C$. The derivative of the cutoff costs $C/\lambda$ per coordinate. Integrating against the original normalized law, using $|A|\le1$, yields
$$
 \|p_A\|_1\le1,\qquad \sum_{j=1}^d\|\partial_jp_A\|_1\le C d .
                                                               \tag{T17.7}
$$
This is a signed-density estimate by the triangle inequality under the integration over the fixed coordinates. No bound on the conditional partition function or conditional score was used. Compact support of each cutoff inside the chart eliminates boundary distributions; outside the chart we discarded a controlled mass.

Now set $p=p_A-\mathbb E A\,p_1$ and $\delta=Cb^9\lambda^{-1/2}\log^C(2\lambda)$. Equation (T17.6) and discarded mass give $|\widehat p(\xi)|\le\delta(1+|\xi|)^2$ after enlarging the constant. For the probability Gaussian kernel $\gamma_\sigma$ of covariance $\sigma^2 I_d$, translation and (T17.7) imply
$$
 \|p-p*\gamma_\sigma\|_1\le Cd\sigma .
$$
Inverting its Fourier transform and integrating the Gaussian gives
$$
 \|p*\gamma_\sigma\|_\infty
   \le (2\pi)^{-d}\int\delta(1+|\xi|)^2 e^{-\sigma^2|\xi|^2/2}d^d\xi
   \le C^d\delta(1+d)\sigma^{-d-2}.
$$
Integrate this bound on the cube $[-H,H]^d$ of volume $(2H)^d$. On its complement use $|p|\le2p_1$, the second moment $Cb^6$ and the Gaussian second moment $d\sigma^2$ to bound the mass by $C(b^6+d\sigma^2)/H^2$. Within the truncated chart every $M$ is a function of $X$ bounded by one; the discarded mass controls the rest. This proves (T17.1). It does not require inverting the covariance matrix of the linearized fields.

For fixed $b$, set $\sigma=\lambda^{-a}$, $H=\lambda^a$ with $a=1/[8(d+1)]$. The exponent of the last term excluding logs is $-1/2+(2d+2)a=-1/4$, and the other terms vanish at least as $\lambda^{-a}$. For (T17.2), choose $\sigma=(\log\lambda)^{-2}$ and $H=(\log\lambda)^2$. Then the middle terms vanish uniformly because $d\le12b^4$ and $b^6=O((\log\lambda)^{3/2})$. The log of the last term is bounded by $-\tfrac12\log\lambda+4d\log\log\lambda+O(d+\log\log\lambda)$, which tends to $-\infty$ since $4d\log\log\lambda\le .048\log\lambda$. Constants in this calculation are absolute, including their exponential dependence on dimension from the Fourier integral.

## Polynomial growth via a Gaussian Stein equation and full exterior joint variation

The exponential dependence on $d$ in the Fourier smoothing step can be avoided. Moreover, the entire joint law of the common-frame non-tree holonomies $V=(V_e)_e$ and exterior links $E$ can be compared with the product of their marginals. Let $\nu$ be the marginal law of $E$ and $\mu$ the marginal law of $V$. For a finite cylinder let $\rho$ be their joint law. We use total variation in the signed-measure norm convention $\|\tau\|_{\rm var}=\sup_{|g|\le1}|\int g\,d\tau|$, twice the probabilistic TV distance for two probability laws. A stronger uniform estimate, for the same geometry and every $0<\sigma\le1$, is
$$
 \|\rho-\nu\otimes\mu\|_{\rm var}
 \le C\left[\frac{b^6}{\lambda^2}+d\sigma+
 \frac{d b^2\lambda^{-1/2}\log^C(2\lambda)}{\sigma}
 +\frac{d^2 b^5}{\lambda\sigma^2}
 +\frac{d b^4}{\lambda\sigma}\right].                         \tag{T17.8}
$$
In particular **every fixed $0<\alpha<1/21$** admits $c_\alpha>0$ so that the left side is $O(\lambda^{-c_\alpha}\log^C(2\lambda))$ uniformly over all dyadic $b\le\lambda^\alpha$. This stronger bound includes (T17.1)'s product-test covariance, and implies the same bound for any measurable function of the local gauge-equivalence class. It is for the rooted non-tree tuple or its gauge-invariant functions, not a claim about the full raw internal link list. The Fourier argument above also upgrades to the signed-measure norm at finite cylinder: by testing (T17.6) with the bounded complex phase of the conditional characteristic difference given $E$, its integrated absolute value at each frequency is at most the same right side. Conditional truncated densities exist by the chart argument, whose derivative and second moment bounds integrate over $\nu$ with the same constants. Apply the smoothing step to their difference from $p_1$ and interchange the exterior integral and the Fourier integral by Tonelli. No supremum over all frequencies was moved inside the expectation.

Let $J$ denote the deterministic linear map from the internal face components to the non-tree coordinate list in (T17.5); put $Z=JF$ and $\Sigma=JPJ^{\mathsf T}$. Every row of $J$ has absolute sum $\le Cb^2$. The first Ward step used for (T17.3) also applies to $Y=A\varphi(Z)$ with $\varphi$ smooth and bounded and bounded first derivatives. Specifically, let $\delta_0=C\lambda^{-1/2}\log^C(2\lambda)$. For any internal face component $i$ that argument gives
$$
 \left|\mathbb E[A F_i\varphi(Z)]-
       \sum_j P_{ij}\mathbb E[A\,\partial_{F_j}(\varphi(JF))]\right|
 \le C\delta_0\|\varphi\|_\infty+
     \frac{Cb}{\lambda}\sum_j
             \|\partial_{F_j}(\varphi(JF))\|_\infty .
$$
Here the first term bounds the undifferentiated multiplier in the residual, action and cube estimates. In the second term the derivative is bounded by its supremum before multiplying the first moment of the insertion error, exactly the chain rule step in (T17.3). The exterior multiplier still has derivative zero, and the uniform constants do not depend on the number of local faces. Multiply by $J_{ki}$ and sum $i$. Using the row bound twice, for any coordinate $k$,
$$
 \left|\mathbb E[A Z_k\varphi(Z)]
          -\sum_l\Sigma_{kl}\mathbb E[A\partial_l\varphi(Z)]\right|
 \le C b^2\delta_0\|\varphi\|_\infty+
      \frac{C d b^5}{\lambda}\max_l\|\partial_l\varphi\|_\infty .
                                                               \tag{T17.9}
$$

Now take an arbitrary jointly measurable test $g(E,V)$ of modulus at most one. On the truncated chart write its representative as $g(E,x)$, extend by zero outside the chart and convolve in $x$ only to obtain $g_\sigma(E,x)$. Gaussian differentiation gives uniform componentwise bounds $\|\partial_i g_\sigma\|_\infty\le C/\sigma$ and $\|\partial_{ij}g_\sigma\|_\infty\le C/\sigma^2$, independent of dimension or $E$. Let $G$ be centered Gaussian of covariance $\Sigma$, possibly singular and independent of all Wilson coordinates. At each fixed exterior reading use the Ornstein–Uhlenbeck semigroup on $\mathbb R^d$,
$$
 U_tg_\sigma(E,z)=\mathbb E_G g_\sigma(E,e^{-t}z+
                               \sqrt{1-e^{-2t}}\,G).
$$
Set $u(E,z)=-\int_0^\infty(U_tg_\sigma(E,z)-\mathbb E_Gg_\sigma(E,G))dt$. The integral converges pointwise by the bounded gradient of $g_\sigma$ and coupling with the same $G$ in both terms; it is jointly measurable and smooth in $z$. Componentwise first and second derivatives have uniform suprema $C/\sigma$ and $C/\sigma^2$, using $e^{-t}$ and $e^{-2t}$ in the integral. Direct Gaussian semigroup differentiation gives
$$
 {\rm Tr}(\Sigma\nabla^2_z u(E,z))-z\cdot\nabla_z u(E,z)
             =g_\sigma(E,z)-\mathbb E_Gg_\sigma(E,G).
$$
No covariance inverse is needed.

The Ward bound (T17.9) was written for product multipliers $A\varphi(Z)$ but holds unchanged for a jointly measurable $\varphi(E,Z)$ with smooth dependence on $Z$ and the same uniform derivative bounds. Indeed fix all exterior coordinates in the Haar integration by parts; along every varied edge $E$ is constant, so only the derivative in $Z$ contributes. The signed remainder and all local moments are then integrated with the original unconditioned probability, bounding derivative factors by their uniform suprema. This can also be obtained by approximation on finite exterior partitions followed by bounded convergence in the frozen coordinates. No conditional score or conditional small-plaquette bound is asserted. Apply it to $\varphi(E,Z)=\partial_k u(E,Z)$ for $k=1,\ldots,d$ and sum:
$$
 \left|\mathbb E[g_\sigma(E,Z)]-
           \mathbb E_{E,G}[g_\sigma(E,G)]\right|
 \le C\left[\frac{d b^2\delta_0}{\sigma}
                   +\frac{d^2 b^5}{\lambda\sigma^2}\right].
$$
The second expectation uses the independent Gaussian comparison only; the exterior law is the true Wilson marginal. To compare instead with the *true* product law of the exterior and $Z$, apply the deterministic-test version with $A=1$ at each fixed exterior argument $E'$ drawn independently with law $\nu$, and integrate. The same independent Gaussian comparison appears, so the triangle inequality costs just a factor two. This does not bound the conditional Wilson laws separately; it bounds their jointly weighted signed difference.

By (T17.5) and the uniform gradient bound, replacing $Z$ with $X$ in the joint and product law costs at most $C d b^4/(\lambda\sigma)$. Finally the derivative estimate underlying (T17.7), applied before integrating over $E$, yields
$$
 \int\sum_j\|\partial_j p_{1|E}\|_1\,d\nu(E)\le Cd,
$$
where $p_{1|E}$ is the conditional truncated chart density of $X$ given exterior coordinates. To verify, condition all **other** links at fixed $E$, carry out the non-tree chart derivative and triangle inequality as in (T17.7), then integrate over $E$. Again only global unconditional Wilson moments bound the score. In the product law the density is $p_1$ for every $E$. Removing the Gaussian smoothing in both chart integrals costs $Cd\sigma$ in first norm by the integrated derivative bound. Removing the chart cutoffs costs $Cb^6/\lambda^2$ in both by their common $V$ marginal. This proves (T17.8) by taking the supremum over the arbitrary measurable joint tests. No exponential cardinality or partition approximation factor appears.

For the Perron cylinder, full variation of rooted $V$ against finite groups of exterior links passes to the limit $T\to\infty$ at fixed geometry and parameters by local total variation convergence (the normalized exterior transfer power converges in trace norm), or by testing continuous bounded functions on the finite compact coordinates and using regularity of Borel measures. The common root and internal paths are contained in a fixed patch. For the entire infinite exterior, conditional approximations of bounded joint tests on increasing finite coordinate sigma-algebras give the same bound by martingale convergence under both laws (use their sum as the dominating measure). Thus variation remains bounded at infinite time before taking any cutoff limit.

For $b\le\lambda^\alpha$ choose $\sigma=\lambda^{-\eta}$, $\eta=(1-5\alpha)/4$. The five exponents in (T17.8) are at most
$$
 6\alpha-2,\quad 4\alpha-\eta,\quad
 6\alpha+\eta-1/2,\quad 13\alpha+2\eta-1,\quad 8\alpha+\eta-1.
$$
Each is strictly negative for $0<\alpha<1/21$. In particular at $\alpha=1/25$, the simpler $\eta=1/5$ gives margins $44/25,1/25,3/50,2/25,12/25$ respectively. Constants are not required uniform as $\alpha$ tends to $1/21$. The Ward cutoff remains $R\asymp\sqrt\lambda$, much larger than $b$ in this regime.

## Matching implication, limits, and control

Under a divergent passing sequence (J9.1), the current conditional upper bound (N16.1) of [passing16](passing16.md) gives $\lambda\le C_\epsilon n^{8/7+\epsilon/2}$. Therefore $R/n\to0$ for any fixed sufficiently small positive slack. At spacing $1/n$, every bounded gauge-invariant mark supported in a cell with $b\le\lambda^\alpha$ for fixed $0<\alpha<1/21$, centered and translated by a strictly positive physical Euclidean time buffer, has reflected squared norm tending to zero. Its reflected mark is exterior to the entire Ward cell and has the same bound, so (T17.8) controls the connected covariance. This conclusion holds with arbitrary $L$ sufficiently large after choosing the passing data, and infinite time taken first. It also covers the weak-field packet length of band14 at the specific threshold scaling $\lambda\asymp a^{1.46}$, as the packet length $a$ grows faster than $\sqrt\lambda$ there; it makes no assertion if a new proposed length is smaller than the required exterior separation.

There is also an explicit spectral formulation before matching. For a unit-bounded real mark $M$ whose support lies in an aligned cell, place its time support in $[0,b]$, and let $f$ be the centered conditional mean at time zero. Reflect the mark in time and translate that reflected mark backward by $s=128R$ steps (so its support lies outside the full Ward cell). The connected correlation is exactly $\langle f,R_{\rm tr}^{s}f\rangle$ by time reversal and the Markov property, where $R_{\rm tr}$ is the normalized cylinder transfer, distinct from the Ward radius $R$. If $\delta$ is the right side of (T17.8), this nonnegative correlation is at most $\delta$. For the finite-mesh spectral measure $\rho_f$ of $-\log R_{\rm tr}$,
$$
     \rho_f([0,1/(128R)])\le e\delta .
$$
Thus the whole bounded family has uniformly vanishing overlap with every fixed finite physical energy window when $R/n\to0$. This is stronger than vanishing covariance for individually fixed probes, but it does not control normalized vectors obtained by dividing by their small norms or sums with diverging coefficients.

Let $h$ cells have the same geometry and each internal link support outside the other cells' entire Ward patches. Their gauge-invariant labels can be tested by an arbitrary jointly bounded function, not only a product. Repeatedly peel one cell off by (T17.8) and data processing, comparing the joint law of all the labels to the product of their true marginal laws. The signed variation norm is at most $\sum_{i=1}^h\delta_i$; an independent marginal is introduced only in the comparison measure, not in the actual Wilson observations. In particular for fixed $b$ choose $\sigma=\lambda^{-1/4}$, obtaining $\delta=O(\lambda^{-1/4}\log^C(2\lambda))$. This allows $h$ growing with the cutoff provided $h\delta\to0$. At $b\le\lambda^{1/25}$ and $\sigma=\lambda^{-1/5}$ the margin is at least $\lambda^{-1/25}$ up to logs. If comparing framed non-tree tuples rather than gauge-invariant labels, the other cells' root-frame paths must also be exterior to the one being peeled. The same comparison on the reflected pair of arrays shows that any centered bounded function of the selected labels has vanishing buffered reflected norm if the full collection satisfies the separation and summed-error conditions. Arbitrary dense smears, unbounded renormalization, overlapping Ward patches, and noncontractible supports remain outside this estimate.

The single-face moment estimate of [heat17](heat17.md) removes the restriction that the rectangular time period exceed $\log\beta$ for that input. We have kept here the stated geometric size constraints of the localized Ward argument, and do not infer that every geometric restriction in its prerequisites is removed.

The massless exact-form Gaussian control passes the same decoupling test. In that control the linear curvature field has covariance $P$, obeys $d_{\rm lat}F=0$, and a compactly supported exact shift $d_{\rm lat}h$ has Gaussian integration by parts $\mathbb E[F(d_{\rm lat}h)Y]=\mathbb E[\partial_{d_{\rm lat}h}Y]$ since $P d_{\rm lat}h=d_{\rm lat}h$. For a bounded exterior curvature reading the directional derivative of $A$ is zero, first for cylinder functions and then by approximation with bounded exterior functions. The leftover $q$ costs at most $\|q\|_2=O(R^{-2})$ because $P$ is a projection. The same characteristic cancellation and chart-free smoothing for fixed tiny cells gives vanishing dependence. In the Gaussian curvature control the vector of fundamental cycle integrals has a nondegenerate covariance: the cycle coefficients in edge space are linearly independent, since each contains its own single non-tree edge and no other. Their covariance is the Green inverse on the divergence-free edge span, bounded below by $1/16$ times the squared edge norm from the lattice Laplace symbol. Its ordinary Gaussian density is therefore differentiable with integrable gradient. This control has spectral weight arbitrarily near zero as shown in band14 and plaquette14; exterior total variation at a growing lattice distance detects no mass gap.

This estimate compares each local measurement against an arbitrary common exterior multiplier in the **same** Wilson integral. It is an adaptation of simultaneous comparison and the common-label constraint, not an import of a number-theory estimate. Every Wilson factor uses the actual normalized measure. Repetition of the result on $h$ independent full samples changes product-law variation by at most $h$ times the single-sample variation by telescoping; it cannot amplify the bound into a signal at zero cost. A product of $h$ measurements on one sample is an exterior multiplier only under the stated separation conditions, while repeated measurements in one cell can be treated as a single bounded mark. Neither can overcome the vanishing of centered Gram vectors in this bounded, separated microscopic class.

The next concrete obligation for the matched construction is therefore a quantitatively controlled **growing** physical-support observable outside the polynomial class in (T17.8) (or an increasing number of such cells) or a renormalized unbounded insertion with uniformly integrable reflected products, and a positive lower bound at a fixed physical buffer. The tiny-cell density argument does not deliver this. In particular no existence of passing data, nontrivial matched continuum, unique Yang–Mills vacuum, lower physical spectral edge, or extension from SU(2) to all compact simple groups is proved here.

[Finite checks](match17.py) probe the cycle-coordinate count, exact incidence rank on dyadic cubes of small sizes, the exponent choices, and the nonzero-cycle covariance control. They do not test the actual Wilson estimates or prove independent standing.

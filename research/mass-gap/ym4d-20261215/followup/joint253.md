# JH253. Joint heat increments and local cycles at all fixed multiplicities

28 December 2026 UTC. Same-family working argument. Assume [DP252](dipole252.md) and the inputs of [LL247 §§2–5](local247.md), including the sharp ordinary mean and reflection estimates. Use isotropic pure SU(2) Wilson theory, probability Haar, face cost $\beta(1-\operatorname{Tr} U_p/2)$ once. Use the **unprojected** true temporal-gauge Markov transfer $P$ with both spatial half weights, the actual top divisor and Perron conjugation. Stationary time first at fixed spatial side $8\mid s$, then $m\to\infty$, $s/m\to\infty$, $\beta\asymp\log m$. Use real invariant units $f$ with $\langle f,(1-P)f\rangle\le a/m$ for fixed $a$. Write $E_f$ for expectation weighted by $f^2$ at the first observation, movable by $O(\beta)$ rows at first-norm cost $O_a(\sqrt{\beta/m})$.

## 1. Statement

Fix a connected finite spatial graph of lattice bonds in $\mathbb Z^3$ and a rooted spanning tree. Read the entire graph at a fixed number of times of span at most $A\beta$, $A$ fixed. Uniformly over placements, times and eligible units, **the tilted law differs from the untilted law by $o(1)$ in total variation**. Arbitrary sublists in a fixed spatial box follow by restriction. This includes arbitrary normalized local posterior readings of [FP251 §2](forest251.md) by first enlarging the graph one spatial layer to include incident faces and applying their common kernel. Section 7 gives a quantitative extension for a growing number of times on one fixed graph. No estimate uniform in growing graph size is claimed.

At each time let $L_v$ be the tree product from the root $o$ to $v$, $L_o=1$. Write $V$ for the nonroot vertices. Use the coordinates
$$
 C_e=L_v X_e L_w^{-1}\quad(e=(v,w)\text{ off tree}),\qquad
 W_{i,v}=L_v(t_{i+1}) L_v(t_i)^{-1}\quad(v\in V).
$$
Together with the initial $L$, these determine all readings. The initial $L$ is independent product Haar, independent of all $C,W$, by time-constant gauge changes at nonroots. Take any subsequence on which each gap $l_i$ is fixed or tends to infinity. Call the latter gaps long. Group times connected by fixed gaps into clusters, singletons allowed. The full comparison law, to $o(1)$ in variation, is the product of

* that initial Haar law,
* each cluster's own equilibrium law of its $C$ and internal $W$, kept jointly,
* independent joint increments at the long gaps with matrix multipliers (2) below.

In particular one retains the shrinking chord fluctuations even for arbitrary measurable cycle tests.

For each $v$ let $J_v$ be the projection of the unit tree walk $o\to v$ onto the closed span of compact gradients on $\mathbb Z^3$ with edges counted once. Write $R_{vw}=\langle J_v,J_w\rangle$. As in [DP252 (2)](dipole252.md), one may simultaneously approximate the $J_v$ by fixed finite real flows $I^v$ of divergence $\delta_o-\delta_v$, or by gradients of compact potentials $\phi^v$ with gradient sign chosen tail minus head. In particular $\phi_o^v-\phi_w^v\to R_{vw}$. The Gram matrix $R$ is strictly positive since pairing against all compact gradients detects every nonzero linear combination of these divergences.

For $\pi=\bigotimes_{v\in V}\pi_{d_v}$ on the product group, let $B_v^b$ act by the differential of the unit imaginary quaternion $b$ on factor $v$. Sum over the three coordinate axes. Write $D^2=\sum_v(d_v^2-1)$ and
$$
 K=-\tfrac12\sum_{v,w,b}R_{vw} B_v^b B_w^b,\qquad
 cD^2 I\le K\le CD^2 I.                                           \tag{1}
$$
The bounds follow from the Gram bounds and the Casimirs in [HT252 §1](heat252.md). The long-gap comparison has
$$
                         E\pi(W_i)=e^{-l_i K/\beta}.               \tag{2}
$$
Existence follows below. On one nearest-neighbor edge $R=1/3$ gives the normalization of HT252. For two neighbors of the same root with $d_1=d_2=2$, the two eigenvalues are $1-3R_{12}$ and $1+R_{12}$ of multiplicities one and three. Indeed the common representation is the alternating singlet plus the symmetric dimension three, with total Casimirs zero and eight. The cross term cannot be discarded. In fact $R_{12}>0$ since the potential of one dipole is strictly below its source value at the other neighbor. To see this last assertion, the Fourier multiplier $(1-e^{\pm i k\cdot v})/\sum_j |1-e^{ik_j}|^2$ for the dipole potential, up to translation and Fourier sign, is integrable and gives a potential tending to zero. Its values at the two endpoints are opposite and differ by $1/3$ by reflection and the flow identity. A positive maximum away from the endpoints propagates along harmonic neighbors up to the negative endpoint along a path avoiding the source, impossible.

## 2. A uniform matrix estimate

For long $l$ and $D^2 l/\beta$ bounded, we claim
$$
 \|P^l(f\pi(L))- f e^{-lK/\beta}\pi(L)\|_2=o(1)                    \tag{3}
$$
in normalized Hilbert–Schmidt norm averaged over the stationary row. For $D=0$ this follows from ordinary displacement. Otherwise set $A_D=\beta(1-P)/D^2$. The following proof works along any $D=o(\sqrt\beta)$.

Use a spectral projection of $K$ for one eigenvalue $\lambda$ and divide it by its normalized Hilbert–Schmidt norm to obtain $M$. Put $F=f M\pi(L)$ and $\alpha=\lambda/D^2$. All matrix inner products are real parts in that normalization. In particular $\|F\|_2=1$. Pass along a subsequence where $\alpha\to\alpha_*>0$. We prove that the spectral measure of $A_D$ at $F$ tends to the unit mass at $\alpha_*$. Right multiplication by a unitary is isometric and $\|M T\|_{\rm HS}\le\|M\|_{\rm HS}\|T\|_{\rm op}$, so no bound on the operator norm of $M$ is needed.

### Upper by changing paths

Choose fixed flows $I^v$ as above. Decompose each into a signed walk average with weights summing to one by [DP252 §1](dipole252.md). In $F$ replace the paths in the different factors by those averages, using product weights. Call the result $\widetilde F$. Each fixed walk differs from its tree path by a loop of squared and fourth chord moments $O(\beta^{-1}),O(\beta^{-2})$ under the squared tilt by [HT252 §1](heat252.md). Thus $\|F-\widetilde F\|_2=O_I(D/\sqrt\beta)$.

For a stationary pair $(X,Y)$ in temporal gauge, put
$$
 Z_v=\sqrt\beta\sum_p w_{vp}\operatorname{Im}(Y_p X_p^{-1})
$$
using the walks and weights for $v$. In the difference of the path averages, holding $f$ at $X$, the matrix difference scaled by $\sqrt\beta/D$ is
$$
 D^{-1} M \sum_{v,b} Z_v^b B_v^b\,\pi(L(X))+o_{L^2(E_f)}(1).
$$
Indeed expand $\pi((Y_{p_v}X_{p_v}^{-1})_v)$ to first order along shortest arcs in the product group. The operator-norm remainder is bounded by $C D^2\sum_v|Y_{p_v}X_{p_v}^{-1}-1|^2$ including the sine replacement. Changing the common right factor from walks to tree paths in the linear term costs at most $C D^2$ times the product of the two Euclidean lists of chord lengths in norm. The fourth moments give scaled second-norm error $O_I(D/\sqrt\beta)$. Changing $f$ costs $O_I(\sqrt{\beta/m}/D)$ in the scaled difference.

The second moment matrix of $Z$ is bounded above in quadratic form by
$$
           (\langle I^v,I^w\rangle)_{vw}\otimes I_3+o_I(1) I .
$$
Indeed the common root frame rotates all $Z_v$ together, forcing each color block to be scalar. For every real scalar combination the expected squared norm is at most three times the squared norm of the corresponding combined flow plus $o_I(1)$. Restore time links and use [DP252 §2](dipole252.md) on the combined list. The common conjugation cancels in the norm, each first-order ribbon has its own vertical endpoints, and the linear term is the combined flow against temporal curls. The Gaussian curl covariance is bounded by identity and the squared mean vanishes. The same proof works for distinct endpoints since the ribbons are closed separately. Uniformity on the unit coefficient sphere follows by the fixed number of entries and their bounded second moments.

It follows that $\langle\widetilde F,A_D\widetilde F\rangle$ is at most
$$
 \frac1{2D^2}\sum_{v,w,b}\langle I^v,I^w\rangle
          \langle M B_v^b,M B_w^b\rangle +o_I(1).
$$
Replacing the flow Gram by $R$ gives $\alpha$ by cyclicity, at cost bounded by a constant times the Gram error by the Casimir bound. Truncate $A_D$ at fixed height before changing back to $F$, pass to the cutoff limit, then optimize over fixed flows. This gives tightness and mean at most $\alpha_*$ in every weak limit, without a uniform untruncated moment claim.

### Inverse by simultaneous gauge changes

Extend the tree to a spatial spanning tree of the torus, with fixed finite paths for the support of all chosen compact potentials and their neighbors. This is possible by first extending to a fixed connected finite box containing those supports. Denote the additional root transports by $L_z$ too.

For each potential $\phi^v$ and axis $b$, put $b_z=L_z(X)^{-1} b L_z(X)$. Use the gauge $g_z(t)=\exp(t\phi_z^v b_z)$ simultaneously on $X,Y$. This **depends on $X$**. It preserves the stationary pair law. Indeed disintegrate product Haar of $X$ into its tree transports and its rooted nontree chords, a product of Haar factors by triangular changes. The transports undergo left translations by $\exp(t(\phi_o^v-\phi_z^v)b)$ and every chord undergoes the same fixed conjugation by $\exp(t\phi_o^v b)$. For each original $X$ the change of $Y$ is a fixed Haar-preserving transformation. The spatial weights, Perron factors, temporal dot products and $f(X)$ are unchanged. This also justifies integration for measurable invariant $f$ by using an invariant version.

At fixed $X$ let $D_{vb}^Y$ differentiate this change on $Y$, with logarithmic derivative of its conditional density
$$
                   S_{vb}=\beta\sum_j X_j\cdot D_{vb}^Y Y_j .
$$
For $\Psi_{vb}(X)=M B_v^b\pi(L(X))$ the simultaneous derivative on $X$ gives
$$
 T_{vb}\Psi_{vb}=\sum_w(\phi_o^v-\phi_w^v) M B_v^b B_w^b\pi(L(X)).
$$
Differentiate the joint invariance against the scalar pairing of $f\Psi_{vb}(X)$ and $G(Y)$. Conditional Haar integration by parts in $Y$ then gives
$$
 \left\langle f\sum_{v,b}T_{vb}\Psi_{vb}, PG\right\rangle
   =E\left\langle f(X)\sum_{v,b}\Psi_{vb}(X) S_{vb},\,G(Y)-G(X)\right\rangle . \tag{4}
$$
Here $E[S_{vb}\mid X]=0$. Start with smooth $G$ and extend by second-norm density at the fixed cutoff. No transformation law for $G$ is required.

One has
$$
 \beta^{-1} E_f S_{vb} S_{wc}
       = \langle\nabla\phi^v,\nabla\phi^w\rangle 1_{b=c}+o_\phi(1).
$$
Indeed use the combined generator $a_z=L_z^{-1}u_z L_z$ for a fixed linear combination $u_z=\sum_{v,b} t_{vb}\phi_z^v b$. At fixed $X$ the conditional score has second moment equal to minus the conditional mean of its derivative. The contribution on $j=(z,z')$ after division by $\beta$ is the mean of
$$
 (|a_z|^2+|a_{z'}|^2) X_j\cdot Y_j+2 X_j\cdot a_z Y_j a_{z'} .
$$
Changing $Y_j$ to $X_j$ costs $O_\phi(\beta^{-1/2})$ for bounded coefficients by the temporal face bound. The result is $|a_z-X_j a_{z'}X_j^{-1}|^2$, differing in mean from $|u_z-u_{z'}|^2$ by the same order by the fixed loop on the two tree paths and $j$. Polarize and sum over the fixed support.

Write $\epsilon$ for the maximum discrepancy from $R$ of both the gradient Gram and the endpoint differences. On the left of (4) the summed derivative differs from $-2\lambda M\pi(L)$ in norm by at most $C\epsilon D^2$. On the right all matrices share the same unitary on the right, so the squared second norm of the score sum with $f$ is at most $\beta(2\lambda+C\epsilon D^2+o_\phi(D^2))$. By Cauchy,
$$
 2\alpha |\langle F,PG\rangle|\le C\epsilon\|G\|_2+
    \sqrt{2(2\alpha+C\epsilon+o_\phi(1))\langle G,A_D G\rangle}.
$$
Take $G=(A_D+z)^{-1}PF$ with $z>0$ fixed. Its norm is at most $1/z$ and its form is bounded by $Z=\langle F,PG\rangle$. Removing the numerator $(1-D^2 x/\beta)^2$ from the spectral integral for $Z$ costs at most $2D^2/\beta$. Pass to a weak limit, then let $\epsilon\to0$ by fixed approximations. This gives $\int(x+z)^{-1} d\nu\le1/\alpha_*$ for the limiting probability $\nu$. Let $z\downarrow0$. The opposite moment bounds force $\nu=\delta_{\alpha_*}$ by equality in Cauchy.

Thus $P^l F=e^{-l\lambda/\beta}F+o_{L^2}(1)$ by spectral calculus on compact intervals and tightness, uniformly for all choices of eigenprojection by subsequences. Recombine before taking traces. The errors for distinct original projections have pointwise orthogonal left ranges since $P$ acts entrywise. Their squared errors sum with weights rank divided by total dimension, proving (3).

For fixed $t>0$, take $l/\beta\to t$ in (3) using $f=1$ and multiply by $\pi(L(X_0))^{-1}$ on the right. Compactness of probabilities proves existence of the law with transforms $e^{-tK}$ in (2). Density of matrix coefficients gives uniqueness. The bounds (1) give absolute Fourier convergence at each $t>0$. No borrowed heat normalization enters.

## 3. Short data and long factors

A cluster of fixed span $j$ has data consisting of its chords and internal $W$. For any real test $U$ of these data bounded in modulus by one set $c=E U$, $G(X_0)=E[U f(X_j)\mid X_0]$. Then for $u\to\infty$, $u\le B=\lfloor\beta^{1/29}\rfloor$,
$$
                             \|P^u G-c f\|_2=o(1) .                 \tag{5}
$$
This uses the local argument of [HT252 §6](heat252.md) with the common root $o$. Here are the details of the orientation. In temporal gauge restore time links and use disjoint boxes of side $\lfloor u/3\rfloor$ about one cluster or two copies separated by $2u$, the first reflected. Move the squared tilt before these boxes. Choose the tree in [TU252 §2](tube252.md) through the root time column and all measured spatial trees at interior times. It may be extended as there since the prescribed patch is fixed. In this gauge the cluster coordinates are functions of a fixed list of nontree entries. Spatial chords already have the required orientation. For internal $W$ the terminal column at $v$ between the two readings remains, while the earlier part cancels. The common incoming root frame conjugates every item of the cluster, including its chords. All required entries have fixed fillings at depth comparable to $u$.

By [LL247 (3)–(5)](local247.md) these lists in their own boxes can be replaced by centered Gaussian chart lists in averaged variation to $o(1)$. Indeed the chart misses vanishing mass on average, the density error is $O(u^{10}(\log\beta)^{3/2}/\sqrt\beta)=o(1)$ and each squared conditional shift costs $O(u^{-4})$ using the fixed fillings and the inverse covariance bound. The original mean error $O(B^{-4})$ suffices at this smaller box size. The centered comparison commutes in law with simultaneous conjugation by color symmetry. Incoming root transport only uses preceding boxes, exterior and the entrance tree. Replace the later list first by conditional independence at fixed exterior, then the earlier list. This yields independence to $o(1)$ in variation with the corresponding equilibrium marginals identified by the same one-box comparison. Reflection preserves the expectation of the test read in reversed order. Reversibility expresses $\|P^uG\|_2^2$ by the two copies with $f$ at their far ends. Move the product of the two $f$'s to a square at the midpoint at first-norm cost $O_a(\sqrt{(j+u)/m})$. This gives $c^2+o(1)$. The one-copy version gives $\langle f,P^uG\rangle=c+o(1)$, proving (5).

For long gaps write $k_i=\max(1,\sqrt{\beta/l_i})$. Take products of arbitrary cluster tests as above and long-gap factors
$$
 \frac{\operatorname{tr}\big(\pi_i(w_i)^{-1}\pi_i(W_i)\big)}
      {\prod_v d_{iv}},
            \qquad d_{iv}\le H k_i,\qquad w_i\in SU(2)^V,          \tag{6}
$$
where $H$ is fixed. The tilted and product comparisons of §1 differ on these products by $o_H(1)$ uniformly.

To see this, move a single copy of $f$ to the last time by Cauchy and displacement. Work backwards from the last cluster. For its incoming gap $l$, choose $u\to\infty$, $u\le B$, $u=o(l)$. One has
$$
 \|P^u(\pi(L)G)-\pi(L)P^uG\|_2\le C D\sqrt{u/\beta}=o_H(1).
$$
Use conditional Jensen with the square tilt at the end of the cluster, and [CY252 (3)](cycle252.md) on each fixed path. The representation is $O(D)$-Lipschitz and for $D=0$ the difference vanishes. By (5), (3) and $D^2u/\beta=o(1)$,
$$
            P^l(\pi(L)G)=c f e^{-lK/\beta}\pi(L)+o_{L^2}(1).
$$
In (6) the right inverse of the earlier tree product cancels that last unitary. The normalized trace against unitaries has norm one. Thus this step gives the cluster mean times the expectation in (2) tested as in (6). Earlier factors are bounded by one and the outside $f$ has second norm one. Iterate over the fixed list and finish by the one-cluster comparison. This needs no dimension factor or commutation of $K$ with independent left translations.

## 4. Inversion with arbitrary cycle tests

Two points require care. Products of arbitrary tests on separate short clusters alone need not control joint variation. Also the joint heat in (2) generally lacks separate conjugation symmetry at the different vertices.

### Long factors with a product of cluster tests held fixed

With a product of bounded cluster tests as in §3, weight the long increment law by this product. The resulting signed measures for the two comparisons differ by $o(1)$ in variation uniformly in the tests.

For the tail bound, as in [GH250 §1](gauge250.md) or [HT252 §3](heat252.md), start with rows under the projected open-segment law and average over independent row gauge frames $g_t$ with density given by the product of true temporal interactions divided by projected ones. Haar changes on the rows recover the unprojected law, with invariant tilt and ends. Conditional on these original rows, the initial frames are Haar and the frame increments $\eta_t=g_t^{-1}g_{t+1}$ are independent over bonds of time with their respective normalized densities. There is no closure. Condition also on the whole root frame path. At each time only the root increment has then been fixed among the increments.

After transformation, the long $W_{i,v}$ are
$$
 g_{t_{i+1},o} L_v(t_{i+1})
       \left(\prod_{t=t_i}^{t_{i+1}-1}\eta_{t,v}\right)^{-1}
        L_v(t_i)^{-1} g_{t_i,o}^{-1}.
$$
The $C$'s use only the original rows and root frames. The internal $W$'s use disjoint time bonds from the long gaps. Consequently we can fix all short data as well while retaining conditional independence across long gaps and their individual time bonds. For one time bond, condition further on all except a nonroot vertex of maximum $d_v=d_*\ge2$. Its conditional increment is a quaternion exponential of field length at most $6\beta$, so the product representation's conditional Fourier matrix has norm at most $\exp[-c\min(d_*^2/\beta,d_*)]$ by [HT252 §4](heat252.md). Integrating over the other vertices preserves the bound. Hence the norm at this long gap is at most
$$
                    \exp[-c l_i\min(d_*^2/\beta,d_*)] .
$$
Inversion of the increment takes the adjoint before the fixed translations, which does not increase this bound. The product across long gaps survives multiplication by short tests of modulus at most one and averaging. The product law of §1 satisfies the needed bound directly by (1).

In Fourier inversion each normalized translated character in (6) has coefficient $(\prod_v d_{iv})^2$. The absolute sum per gap is at most $C k_i^{3|V|}$, and the part $d_*>H k_i$ is $o_{H\to\infty}(1) k_i^{3|V|}$ since $l_i\min(d_*^2/\beta,d_*)\ge d_*/k_i$ there for $H\ge1$. These estimates follow by summing over successive shells of width $k_i$. They give absolutely convergent densities by matrix coefficient uniqueness. Inside the rectangles use (6). Taking the cutoff limit then $H\to\infty$ gives a supremum difference $o(\prod_i k_i^{3|V|})$. Use a product of chord balls of radii $M_0/k_i$ around identity to cancel the powers by Haar volume. Its complement costs $O(M_0^{-2})$ for either unweighted probability by [CY252 (3)](cycle252.md) along fixed tree paths, or (2) in the individual fundamental representations. Let $M_0\to\infty$. This proves the weighted variation assertion. With no long gaps just use the one-cluster comparison.

### From product tests to all short data

Use the tilt one row before the readings and the two Perron ends strictly outside them. This changes the original comparison by $o(1)$. In either law, translating **one** component of the short data by $h$ with $|h-1|\le\delta/\sqrt\beta$, $0<\delta\le1$, while retaining every other coordinate, costs $O(\delta)$ in variation. Here and below the initial independent Haar factor may be dropped.

* To left translate $C_e$, multiply the single raw chord on the left by $L_v^{-1}h L_v$. The multiplier is determined by the other links, and no other recorded coordinate changes.
* To right translate an internal $W_{i,v}$, apply a common gauge at $v$ on **all** rows strictly after $t_i$. Choose its inverse to be $L_v(t_i)^{-1} h L_v(t_i)$. All future tree transports at $v$ gain this same right factor. These factors cancel in every subsequent $W$. Chords are unchanged because $v\ne o$.

Both transformations are triangular and preserve product Haar. In the first condition on every link but the changed one, in the second on the rows through $t_i$. Interpolate along a shortest arc for $h$. Only a bounded number of face terms change, in the second case just across the cut. Neither the tilt nor a Perron factor changes. The derivative of the total action change at zero has conditional mean zero by differentiating the normalizing integral of this Haar change. Its second derivative along the interpolation is bounded by $C\beta |h-1|^2$ by quaternion multiplication. Hence the expected action increase, the relative entropy of the changed law against the original, is at most $C\delta^2$. Pinsker and marginalization prove the assertion. For the product comparison use the same argument inside the one relevant equilibrium cluster with exterior ends. Marginalization does not require retaining any intermediate path.

Now convolve each short coordinate on its indicated side with the uniform chord ball of radius $\delta/\sqrt\beta$, independently. The total error is $O(\delta)$ for the fixed list by the triangle inequality and invariance of variation under translations. With probability $1-O(M_0^{-2})$, all original short coordinates are within $M_0/\sqrt\beta$ of identity by the fixed fillings, [CY252 (3)](cycle252.md) and the fixed gaps. Partition each such ball into at most $C(1+M_0/\eta)^3$ cells of chord diameter $\eta/\sqrt\beta$ with $0<\eta<\delta/2$, by the three-dimensional chart. Replace the center of each convolution by a representative of its cell. The cost is $O(\eta/\delta)$ by the volume of a shell of thickness $\eta/\sqrt\beta$ at radius $\delta/\sqrt\beta$ in Haar measure. The resulting laws inside this restriction are mixtures of common kernels with weights given by the long-gap measures tested against products of cell indicators, grouped by cluster. There are boundedly many cells for fixed $M_0,\delta,\eta$, independent of the cutoff. The preceding weighted variation estimate therefore applies jointly. First take the cutoff limit, then $\eta\downarrow0$, $M_0\to\infty$ and $\delta\downarrow0$. This proves §1 on each such subsequence, hence the asserted uniform comparison with equilibrium.

## 5. Consequence and falsification

In [FP251 (5)](forest251.md) on its full inputs, whenever the residual uses this fixed spatial patch at fixed multiplicity, write $p$ for the equilibrium probability including its randomization. As in [HT252 §5](heat252.md), first take the cutoff limit at each fixed band parameter, then send that parameter to infinity. The complementary pressure roots are at most $p+o(1)$ and $1-p+o(1)$, hence the smaller is at most $1/2+o(1)$. The estimate is additive.

For a control, tensor the true path with an independent stationary fair two-state chain of persistence $\exp(-1/m^2)$. For any eligible unit of the enlarged invariant space write its two components in the orthonormal constant and sign basis. Their squared norms sum to one and the sum of their original Wilson forms is at most $a/m$ by $0\le P\le1$. On the observed path the tilted law is a mixture of the two squared-component tilts. For any fixed $\epsilon>0$ retain components of squared norm at least $\epsilon$, apply §1 at budget $a/\epsilon$, and bound the omissions by $2\epsilon$. The same comparison holds while the sign's physical energy tends to zero. Persistence one supplies an extra invariant. More generally tensor with $m$ independent such signs of persistences $e^{-1/(jm)}$, $1\le j\le m$ for integer $m$. Expand in the orthogonal sign products. Components whose normalized Wilson form exceeds $b/m$ have total weight at most $a/b$, uniformly in their number. First take the cutoff limit then $b\to\infty$. All local comparisons still hold. At physical waits the sign sector tends on any fixed finite list to the independent product with energies $1/j$. Its Walsh basis gives a unique constant invariant and no edge. A superposition with squared weights proportional to $4^{-j}$ retains a fraction tending to one over any further fixed positive wait after the wait tends to infinity, since the contribution from each fixed initial segment then vanishes in relative size. These controls modify the dynamics.

**Decision.** Retire fixed local graphs with a bounded list of times as a source of differing preferences. The common increment law sees the joint charge coupling and leaves open growing spatial supports and the full record. Both physical extent and temporal span here vanish. No conclusion on the all-split loss, unselected vacuum, interacting total match or physical gap.

Main and open PR searches for “Wilson joint heat” found no corresponding statement. For a comparison outside gauge theory see Martin Grothaus and Simon Wittmann, [Mosco convergence of gradient forms with non-convex interaction potential](https://arxiv.org/pdf/2105.05140), Theorem 3.4 and proof around (3.9)–(3.13), on testing energies through resolvents on varying spaces. Here the score gives the needed resolvent bound directly for each normalized spectral projection. No abstract convergence result or empirical input is used. See [finite controls](joint253.py). Same-family derivation. No independent audit.

## 6. Arbitrary spatial placements

The comparison with equilibrium in §1 and the pressure consequence in §5 extend to **any fixed number of link and time pairs**, still in a window of span $A\beta$, with no restriction on spatial separations. The same holds for their joint posterior readings by fixed enlargement. The following subsequence argument specifies the comparison law when the relative positions vary.

Include both endpoints of every selected edge. On a subsequence every pair of endpoints has either a fixed signed displacement modulo the torus periods or a lattice distance tending to infinity. Bounded displacement gives an equivalence relation by the triangle inequality. In each resulting patch the endpoint set lifts to a fixed finite configuration in $\mathbb Z^3$ up to translation, since all bounded relative displacements are consistent for large periods. Each selected bond belongs to one patch. Enlarge each to a fixed finite connected graph and read all of them at the common list of times. Use a separate root in every patch. Along a further subsequence each time gap is fixed or tends to infinity.

Use the block diagonal matrix $R$ of the separate graphs on the union of their nonroot vertices. Thus (2) factors across patches at each long gap. Here are the checks on the joint argument.

* The initial tree transports are again independent Haar by the independent gauge changes at nonroots. In §2 approximate the spatial flows and potentials separately at fixed accuracy. Their finite supports and connecting paths are eventually disjoint across patches. For the upper estimate, the second moment blocks of $Z$ between distinct patches vanish exactly by time-constant gauge conjugation at one root, fixing all other roots. Apply the one-patch upper to each diagonal block. For the inverse, extend the trees to disjoint fixed boxes containing the supports and their neighbors. Use the simultaneous change supported in the corresponding box for each derivative. The transport and chord disintegration inside that box is unchanged. The other links of $X$ with at least one outside endpoint undergo at most fixed translations conditional on the box links, preserving their product Haar factor. At each such edge the potentials vanish at both ends. Thus all other patch transports are unchanged and the mixed score formula has zero cross terms between boxes. The matrix argument applies to the entire tensor product before any traces.
* In §3 use a joint cluster test over all patches. In the two-copy proof of (5) choose box sides tending to infinity, bounded by $B$, $u/3$ and one fifth of the minimum spatial separation in maximum norm between distinct patches, omitting the last bound if there is only one patch. These disjoint interiors have the same comparison estimates with the chosen side. The common tilt moves before all boxes and all comparisons condition on one exterior. For each copy, the root columns through the other patches are outside its individual patch box. Each incoming conjugation only uses the exterior, the earlier boxes and the entrance tree of its own patch. Replace the later lists first as in §3. The resulting equilibrium cluster comparison is a product across patches to $o(1)$ in variation. This proves (5) with the joint mean and justifies the product comparison of the separate patch laws as well.
* In §4 condition on **all** root frame paths. The largest-dimensional nonroot vertex still has the same conditional bound. The short translations leave all other patches' data fixed. All products, displacement costs and cell counts involve a bounded number of factors on the subsequence.

Thus the tilted and untilted probabilities both approach the same comparison in variation on this subsequence. Any sequence violating the uniform assertion would contain such a subsequence. Restrict to the prescribed readings. This proof gives no uniform rate in the separations and no control of an increasing number of patches.


## 7. A growing number of arbitrary times on one fixed patch

Still under §1's assumptions, on **one fixed graph** the comparison with equilibrium and the pressure consequence hold even for
$$
                         h\le \beta^{1/10000}
$$
distinct times at arbitrary spacings in the $A\beta$ window. This count concerns repeated observations of the whole graph. Enlarge a fixed patch once for local posteriors. The small exponent is for bookkeeping. This extension does not increase the number of independent spatial patches in §6.

Put $n=\lfloor\beta^{1/2400}\rfloor$, $L=n^{40}$ and $u=n^{16}$. Define long gaps by $l\ge L$. Use the same comparison as §1, now with the whole equilibrium short lists for the resulting clusters. Here $L$ without an argument denotes the scalar gap threshold, distinct from the tree transports $L_v$. Their spans are at most $hL=o(B)$. The variation error is $O(h n^{-1/4})=o(1)$. Two changes make this summable. Compare one long gap against **all previous data** at a time, and release a whole short list directly from a slightly earlier cut.

### A rate in (3)

Fix $N=|V|>0$ and let $H=(\log\beta)^2$. For $l\ge L$, $k=\max(1,\sqrt{\beta/l})$, use dimensions $d_v\le H k$. Then $D/\sqrt\beta\le C H n^{-20}$ and $D^2 l/\beta\le C H^2$. For $D>0$ we prove
$$
          \|P^l(f\pi(L(X)))-f e^{-lK/\beta}\pi(L(X))\|_2
                         \le C H^2 n^{-3/8}.                        \tag{7}
$$
In this formula $L(X)$ denotes tree transports as in §1. All constants can depend on the fixed patch and the fixed window and tilt budgets.

Here are finite approximants for both sides of §2. Let $b_v$ be the unit tree walk as a signed flow, $\nabla^*$ the divergence, $Q=1-\nabla^*\nabla/12$ the lazy simple walk on $\mathbb Z^3$, acting componentwise on edges by translation. Set
$$
 \phi^v=\tfrac1{12}\sum_{j=0}^{n-1} Q^j\nabla^* b_v,\qquad
 I^v=\nabla\phi^v+Q^n b_v .
$$
The gradient is $(1-Q^n)J_v$ by Fourier projection. The flow has the correct divergence. Both approximate $J_v$ in second norm to $O(n^{-3/4})$ by integrating the square of the lazy multiplier against the bounded Fourier transform of $b_v$ and a projection of norm one. Indeed on the principal torus the multiplier is nonnegative and bounded above by $e^{-c|q|^2}$. Both objects have support within $O(n)$ of the root, the flow has first norm $O(n)$ and $\|\phi^v\|_\infty=O(n)$ by the displayed formulas and first-norm contraction. Thus the Gram and endpoint errors in §2 are $O(n^{-3/4})$. The cycle decomposition there gives walks of length $O(n^3)$ in this box with sum of absolute weights $O(n)$, since each subtraction removes at least the cycle weight in first norm, cycles can be simple, and access paths have length $O(n)$.

In the recovery vector use the original matrix plus the **sum** over vertices of the change from replacing just that path by its signed average. Each individual replacement leaves all other factors on their original paths. Thus the sum of absolute coefficients is $O(n)$ and the first-order term for each factor is unchanged from the product prescription. Each loop uses at most $C n^6$ squares by sorting, so its fourth-moment chord norm is $O(n^6/\sqrt\beta)$ by Minkowski and the single-face bound of §2. This gives
$$
  \|\widetilde F-F\|_2\le C D n^7/\sqrt\beta,\qquad
  \langle\widetilde F,A_D\widetilde F\rangle\le\alpha+C n^{-3/4}.
$$
For the latter inequality the scaled representation expansion costs at most $C D n^{13}/\sqrt\beta$ in second norm, including the absolute weights. The tilt displacement in that expansion costs $O(n\sqrt{\beta/m}/D)$. The temporal ribbons are all in the central portion of one LL247 box. With $M_0=C_0 B^2\sqrt{\log\beta}$ the quaternion expansion of their products costs $C n^7 M_0^2/\sqrt\beta$ there, since a product of length $O(n^3)$ costs $O(n^6 M_0^2/\beta)$ before scaling. This follows by telescoping unitary factors and bounding each preceding product's difference from identity by the sum of the individual differences. The scaled squared norm discarded on bad data costs $O(\beta n^2\beta^{-24})$, with an additional $O(\beta n^2\sqrt{B/m})$ to move the tilt. The Gaussian mean term costs $O(n^2 B^{-4})$ by the first norm of the flow, and its second-moment comparison uses the same density ratio $e^{\pm o(B^{-4})}$ as in §2. Each error is $O(n^{-3/4})$ or smaller. The leading term stays bounded by the flow Gram.

For the score use a coordinate tree on a box of diameter $O(n)$ extended to contain the fixed patch tree, for instance by contracting it before breadth first search. Every required root path then has length $O(n)$, with loop fillings $O(n^2)$. The covariance error in the score calculation divided by $\beta$ is $O(n^7/\sqrt\beta)$ by $O(n^3)$ edges, squared potential bound $O(n^2)$ and mean chord error $O(n^2/\sqrt\beta)$ per edge. Write $e=n^{-3/4}$. In (4) take $G=(A_D+1)^{-1}PF$. For $Z=\langle F,PG\rangle$ one has $\|G\|_2\ge Z$ and $\langle G,A_DG\rangle\le Z-Z^2$. Thus
$$
         2\alpha Z\le Ce+\sqrt{(4\alpha+Ce)(Z-Z^2)},\qquad
                      Z\le (1+\alpha)^{-1}+Ce .
$$
For the second inequality it suffices to square when $Z>(1+\alpha)^{-1}$, bounded away from zero by (1). Removing both $P$ factors costs $2D^2/\beta$. Change the vector in the bounded resolvent to $\widetilde F$ and use the recovery bounds to get
$$
 \left\langle\widetilde F,\frac{(A_D-\alpha)^2}{1+A_D}\widetilde F\right\rangle
        \le Ce ,
$$
by writing the scalar fraction as $x-(1+2\alpha)+(1+\alpha)^2/(1+x)$. On $0\le x\le\beta/D^2$ the difference of $(1-D^2 x/\beta)^l$ from its value at $\alpha$ is bounded by $C H^2 |x-\alpha|/\sqrt{1+x}$. Use the derivative on a fixed compact interval and the bound one beyond it. At $\alpha$ replacing this power by $e^{-\alpha lD^2/\beta}$ costs $O(H^2D^2/\beta)$. Returning to $F$ and summing by the orthogonal ranges as in §2 proves (7). For $D=0$ use ordinary displacement.

### One long gap against the past

Let $\mathcal P$ be the full temporal-gauge history through the left row $t$ of a long gap, on a finite segment starting $O(B)$ steps before the readings with the tilt at its first row. Keep its actual marginal. The joint law of $(\mathcal P,W)$ for this gap differs in variation by $O(n^{-1/4})$ from the product of that marginal and (2).

Indeed for a test of $\mathcal P$ bounded by one and any translated character as in (6), move one copy each of the initial $f$ to the two ends of the gap at first-norm cost $O(\sqrt{\beta/m})$ in their product. Condition at $t$, use (7) and cancel the earlier unitary. The low-frequency error is at most $C H^2 n^{-3/8}$ per normalized translated character, including returning the tilt to the first row. This is a bound on the variation of the coefficient as a signed measure in the past. The high-frequency bound of §4 applies with arbitrary such past tests too. In the frame construction fix the original rows, root frames and the frame history through $t$. Future nonroot increments obey exactly the same bond estimates. For a single gap the absolute sum outside $d_v\le H k$ for all $v$ is at most $C k^{3N}e^{-cH}$ by the shell estimate there, reducing $c$ if necessary.

By inversion the difference of joint densities in $W$ with values in signed measures on the past has variation norm pointwise at most
$$
              C k^{3N}(H^{3N+2} n^{-3/8}+e^{-cH}).
$$
Equivalently invert against each bounded past test and take the supremum. The common past marginal gives conditional densities by the absolutely summable conditional tail. Integrate on the product of chord balls about identity of radii $n^{1/(48N)}/k$, at cost $O(n^{-5/16} H^{3N+2})$. For the complement only the **comparison** tail is needed, since variation equals the mass of the positive part of comparison minus actual. Each comparison marginal has chord moment of order $2q$ at most $C_q k^{-2q}$ for any fixed integer $q$. In fact the one-vertex character law (2) evolves under $R_{vv}\Delta_{S^3}/2$ for time $l/\beta$. The polynomial $|x-1|^{2q}$ has a finite character expansion and all Laplacian powers of orders below $q$ vanish there at identity by the order of the zero. Taylor in time at zero gives the bound, with diameter sufficient for $k=1$. Take $q=8N$ to get complement cost $O(n^{-1/3})$. This proves the assertion.

### Release a whole cluster

For a cluster starting at $t'$ cut at $t'-u$. Its short data consist of all its spatial chords and internal increments. They are within $O(u^{-3/2}+B^{-2})$ in joint variation of equilibrium short data independent of the entire history through the cut. Use a box of side $B$ with lower time boundary at that cut. Keep the tilt earlier than all such boxes, by stationary padding for the first cluster. After restoring time links the history through the cut is exterior. The chart and tree argument of §3 applies even if **all** intermediate rows of the cluster are retained. There are boundedly many spatial chords and vertical ribbons per step in the fixed graph with fixed-size fillings. The root time column and the spatial trees on each interior row are in the box tree. Each other required entry is a nontree link. At temporal depth $d$ the squared conditional shift costs $O(d^{-4})$ per entry by LL247 (5), since the top and spatial boundaries are distant. The inverse covariance is bounded independently of the number of entries by zero extension as in LL247 §5. Sum from depth $u$ through the end of the cluster, at most $O(u^{-3})$ in mean square. The chart density error is $o(B^{-4})$ and the missing masses are negligible. Pass to variation by Gaussian affinity. The incoming root frame cancels in law by conjugation invariance of the centered list as in §3. Compare equilibrium by the same argument. This proves the joint assertion without binning a growing list.

For the cluster following a long gap starting at $t$, the actual incoming $W$ reaches $t'$ and can share the short data. Shorten it to $W'=L(t'-u)L(t)^{-1}$ componentwise. With the full history through $t$ and the short data retained, this replacement costs $O(n^{-4})$ in variation. Here is the smoothing detail. In either increment independently right translate each vertex by a uniform ball of radius $\rho=n^{-4}/k$. For one fixed translation use §4's gauge at that vertex, now interpolating along the shortest arc from the identity over the relevant $l$ or $l-u$ bonds and holding the result constant afterwards. No short data, nor any history through $t$, changes. Conditional on that history the transformation is fixed and preserves product Haar. Each changed temporal dot product only involves the relative rotation on its bond. The second derivative of the action in the interpolation parameter is bounded in total by $C\beta\rho^2/(l-u)$, and the first derivative has zero conditional expectation by normalization. As in §4 the variation price is $O(\rho\sqrt{\beta/(l-u)})=O(n^{-4})$. Average independently across the fixed number of vertices. Between the two smoothed lists use the original coupling and the ball shell estimate of §4. The cost is at most
$$
                  C\sqrt{u/\beta}/\rho\le C n^4\sqrt{u/l}=O(n^{-8})
$$
by CY252 (3) along the tree paths. The constant here may use $l\le A\beta$.

Now $(\mathcal P,W')$ is available at the cut through $t'-u$. Release the cluster independently by the preceding box comparison, return to the original marginal $(\mathcal P,W)$ by the same variation estimate, and apply the one-gap comparison. This replaces the last long increment and the whole subsequent cluster by independent comparison data at cost $O(n^{-1/4})$ with every earlier reading retained. Iterate backwards on the original shorter marginals. For the first cluster use the box argument alone, and adjoin the independent initial Haar factors. This proves the stated $O(h n^{-1/4})$ estimate. No product of errors depending on the length of a short list is used. The hidden signs of §5 still apply. The result does not reach the $O(\beta)$ consecutive rows of the full pressure window.

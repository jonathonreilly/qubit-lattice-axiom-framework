# EX254. A rare exterior test for a full temporal Wilson record

28 December 2026 UTC. Working argument on [SC254 §§2–7](slice254.md) at 014495ef (with the terminal-edge correction to the proof of (18) in this revision) and the single-cell marked operator [LL247 (2)](local247.md), including its ordinary mean and reflection inputs. We obtain an exceptional event **in the exterior itself**, with an exponentially small marked operator norm. This addresses the conditioning issue of SC254 §8 for a predictor using a tube together with arbitrary data outside its buffer.

## 1. A bound on the conditional law

Use SC254's stationary Wilson setting and its restored time links, with one spatial cube of side $1\le r\le L/100$ observed for $c_1\beta\le T\le C_1\beta$ consecutive rows, $c_1>0$. Set
$$
 L_0\le L\le\beta^{1/11},\qquad b=\beta/L^8,\qquad n=(T+r)r^3 .
$$
Here $L_0$ is a sufficiently large **constant**. Use the outer spatial box of side $L$ and the $L$ rows of padding at each end. Let $\xi$ be its full exterior including the tangential boundary. At fixed $\xi$ take the ordinary Wilson specification, followed by the SC254 §2 output kernel on the patch. Call the result $p_\xi$. For any longer stationary segment enclosing the padded box strictly in time let
$$
       M_{g,h}(A)=E[g(X_{\rm first})h(X_{\rm last})\,1_A]
$$
with nonnegative gauge-invariant endpoint units in stationary second norm. The measure has mass at most one. The true Perron divisors and the two outside factors are retained. There is a probability $\sigma$ independent of $\xi,g,h$ such that for some constant $C$
$$
 \boxed{\quad
 \sup_{g,h} M_{g,h}\{\,D(\sigma\Vert p_\xi)> C n/L^4\,\}
                         \le e^{-b}. \quad}                        \tag{1}
$$
This is a norm estimate for the marked transfer on the invariant space, by kernel positivity. It is not a probability estimate relative to a possibly tiny endpoint pairing. In particular conditioning further on exterior events of mass at least $e^{-b/2}$ under this measure leaves failure probability at most $e^{-b/2}$. For smaller time windows one may pad to the stated length and use the longer buffer and cost.

## 2. Charge just one exterior selection

Take **any** exterior event $E$ of $M_{g,h}$ mass $p\ge e^{-b}$. Write $Q=M_{g,h}(\cdot\mid E)$. Its interior specification stays unchanged. The proof will bound $E_Q D(\sigma\Vert p_\xi)$ by $C n/L^4$. Taking $E$ to be the failure event at twice this bound proves (1). No independence or union over possible choices of $E$ is used.

For a list of $j$ unit four-cells with **one per distinct time bond**, LL247 (2) at $0<\theta\le1/2$ gives
$$
 \log \int\exp(\theta\textstyle\sum F_c)\,dM_{g,h}
 \le j[-\tfrac92\log(1-\theta)+C\theta\beta^{-0.55}],\qquad
 F_c=\tfrac14\sum_{p\subset c}H_p .
$$
Multiply the one-bond norms between the two units with unmarked contractions elsewhere. The cells are allowed to have different spatial positions. Jensen under $Q$ adds just $b$ on the right. For every fixed spatial location across the observed and needed padded times, use a list of length $j\asymp T$, taking $\theta=L^{-4}$. Thus
$$
               E_Q\sum F_c\le \tfrac92 j+C T L^{-4}.               \tag{2}
$$
This also bounds by $C T$ the expected sum of actions in each time translate list of a single face, by incidence. One may extend lists by a bounded multiple of $L$ for end effects, using the exact leading term for the actual list length.

For a whole spatial layer or a time bond, with $O(L^3)$ faces inside the padded cylinder, we need the tail
$$
       Q\{\text{some layer has total action}>C_2 b\}\le e^{-200b}. \tag{3}
$$
One proof uses [ST227 (2)](tilt227.md) and the single-layer marks of [CT254b §4](ct_gain254.md). To give the details, on a temporal list mark the symmetric crossing by $\exp(\sum H_p/2)$, on a spatial list by the exponential of one quarter the sum at **both** ends. In the trace of a power divisible by eight every face involved has total coefficient $1/2$. ST227 (2) gives the norm upper $e^{C L^3}$ by trace roots at fixed cutoff. The unmarked trace has root tending to one. The marks cost at least a quarter of the listed action in the exponent. After division by $p$, a union bound proves (3) since $b\ge L^3$, $b\ge\beta^{3/11}$ and $C_2$ can be fixed large. Thus (1) uses also this ordinary face estimate, or the same chessboard proof from the uniform ordinary mean as in LL247. This passage does not apply exponential Markov to the single slow square tilt.

## 3. A larger chart for exceptional exteriors

Call a pin good when (3)'s layer bounds hold with conditional probability at least $1-e^{-90b}$. Bad pins cost at most $e^{-110b}$ under $Q$. With $\lambda=\sqrt\beta$, in the axial gauge of SC254 use the convex chart
$$
 |z_{\rm reg}|\le K\sqrt{Lb},\qquad |z_\tau|\le K L\sqrt b,\qquad
            \|dz\|_{\text{each layer}}\le K\sqrt b.                 \tag{4}
$$
The last constraints are counting second norms on a spatial layer or temporal bond. With $K$ large the bounds from (3) imply (4) even with radii divided by ten. Indeed the regular and terminal fillings use respectively $O(L)$ and $O(L^2)$ faces of bounded multiplicity on a single layer, so Cauchy gives the chord bounds. Each link is in the positive-real chart since $L\sqrt b/\lambda=L^{-3}$. On a face the crude error in the linear approximation of the scaled word is at most $C L^2 b/\lambda=C L^{-2}\sqrt b$. Even its counting norm over $O(L^3)$ faces is $O(L^{-1/2}\sqrt b)$. These estimates hold with fixed larger constants on enlargements of (4) where the layer bounds for $dz$ are imposed directly.

Use the notation $\nu,u,V,R,X,\gamma$ of SC254. Condition only on good pins when averaging $\nu$ or $u$. For (5) of that note we have here
$$
              \|\nabla^2R\|_{\rm op}\le C L^2\sqrt b/\lambda
                                           = C L^{-2}.             \tag{5}
$$
Specifically, in the imaginary derivative error the three first-order products from SC254 (4) are at most
$C(\sqrt{Lb}\,L+L\sqrt b\sqrt L+\sqrt{Lb}\,L^{3/2})/\lambda$.
The remaining derivative coefficients cost $C L^2 b/\lambda^2$ times the variation norm at most $CL^{3/2}$. The scalar derivative has norm at most $C(L+L^{3/2})\sqrt b/\lambda$ since each scaled chord is bounded by $C\sqrt b$. The leading mixed second derivative costs $C L^2\sqrt b/\lambda$ using the separate terminal and adjacent-layer norms. The other second derivatives paired with the chord cost at most $C L^4 b/\lambda^2$ by the scalar cancellation in SC254 §3, and Haar costs $C L^3/\lambda^2$. Take $L_0$ large after fixing the chart constants, so the required convexity and small Taylor bound in SC254 (15) hold even on the fixed enlargements used below.

We next show for every required spatial face position and its time translates inside the patch enlarged by $3r$ in space and $r+2$ in time, also for temporal faces,
$$
                     \sum_t E_{\rm good}|(du)_{p_t}|^2
                                     \le C T L^{-4}.               \tag{6}
$$
Work on a list of $j\asymp T$ cells containing those faces as in (2). Given $\xi$, all interior Haar integrations by parts are valid for the original unrestricted conditional. For each face of these cells take the lift SC254 (8) in a four-box with the **same spatial section** and $L$ time bonds about the cell. Extend by zero. It vanishes on the long tree and the squared curl norm and evaluation are unchanged, since the tangential values at the two new caps vanish. Thus the variance lower of SC254 §4 applies directly in the long conditional. In its (9) use $b_0=C L b,\ b_1=C L^2 b$ plus negligible errors after averaging under $Q$, by (3), the chord bounds and compactness. The cost per component is $C L^3 b/\beta=O(L^{-5})$. Together with the projection deficit this gives a summed fluctuation lower divided by eight of $9j/2-C T L^{-4}$. Subtract from (2) to control the sum of squared conditional means of the true framed curvatures. Restrict to good pins and pass to $\nu$, changing those means by at most $2\lambda e^{-90b}$ on each such pin.

For each regular edge position, (2) and its strip give
$\sum_t E_{\rm good} E_\nu |z_{e_t}|^2\le C T L^2$
by Cauchy on the $O(L)$-face filling. The same holds for scaled chords. The summed squared linearization error at each interior face position is therefore at most $C T L^3 b/\beta$ using (4) for the other factor. This proves (6). In particular we never needed the cell upper pointwise under $Q$.

## 4. Transferring the comparison without a logarithmic price per time

Here are the changes to SC254 §§5–7. For Taylor expansion outside (4) it suffices to impose only the **maximum** curl bound $|(dz)_p|\le C\sqrt b$ instead of the layer norm and to increase the two link constants by fixed factors. This enlarged domain is convex, and (5) uses only these maxima. Retain the layer norm in the original chart for the conditional mean.

* In (13) of SC254 sum the squared bound (5) over the deterministic $d_X=O(n)$ directions and use the same gradient cutoff argument. Smooth cutoffs for squared layer norms also have polynomially bounded gradients. The small-chart failure is at most $2e^{-90b}$ in $\nu$. Hence the gradient price is $C n/L^4$ even at each good pin. Restrict $y$ and $Aw$ to the enlarged variation bounds with the maximum curl constraint. Their discarded probabilities are $O(e^{-c b})$ by the linear concentration of SC254 §3 and the evaluation norms in (4) of that note. The terminal evaluation norm $O(L^{3/2})$ from that display alone would give $e^{-c b/L}$, which would also suffice for integration errors here. In fact it is $O(L)$ by the $O(L^2)$-face filling of bounded multiplicity, since tree and tangential variations vanish. These restrictions permit the conditional-entropy subtraction (14)–(15) there, with exponentially small additive errors.
* Use exactly the same localized $k$ and potentials $\phi$. For $V_i^0$ use Cauchy on the $O(r)$-face strip or time ribbon of bounded multiplicity, so $|V_i^0|\le C\sqrt{rb}$ and $|dk|\le C\sqrt b$ by the cutoff rule. Summing (6) for each position gives $E_{\rm good}|k|_d^2\le C n/L^4$. In detail each strip sum costs $C T r^2/L^4$ in summed square, with $r^{-2}$ from the cutoff gradients. The paths and strips can be chosen identical on each slice. Moreover $|\phi_v|\le C L\sqrt b$. Close its spatial path by the zero tree paths and sort the boundedly many runs into a filling with $O(L^2)$ faces of bounded multiplicity, then use (4). The temporal $b_t$ in SC254 (distinct from the scalar $b$ here) and the $a_i$ are bounded by $C\sqrt{Lb}$. The rotation commutator in SC254 (18) has norm at most $C\sqrt{Lb}\, L^{3/2}/\lambda=C L^{-2}$ by SC254 (4), including the terminal spatial edges. Apply the same upper to the inverse rotations. The squared Hilbert–Schmidt charge in (18) is thus at most $C d_X/L^4$.
* Cut off (19) of SC254 at $K'\sqrt{Lb}$ per observed free edge instead of $K'\sqrt L\sqrt{\log\beta}$. The cutoff and the resulting $A_0$ are independent of the pin. In (20) there, $P_i\le C L\sqrt b$ and $M_i\le C\sqrt{Lb}$ on the cutoff support. Hence $|h_i|\le C L^{3/2}b/\lambda=o_L(1)\sqrt b$, and the derivative with cutoff is at most $C L\sqrt b/\lambda$ per edge. Zero extension after restriction to regular edges gives operator norm at most $C L^2\sqrt b/\lambda$ and squared Hilbert–Schmidt norm at most $C d_X/L^4$. For the value term we use
$$
     \sum_{\rm obs} E_{\rm good}E_\gamma M_i^2\le C n L^2 .
$$
Indeed use the regular strip second moments after (6), the Gaussian evaluation norms, and $a_i=u_i-V_i^0$ with the summed strip cost just proved. The same corner time value repeated across one slice costs its list estimate times $O(r^3)$. Thus $E_{\rm good}E_\gamma |h|_d^2\le C n L^4 b/\beta=C n/L^4$.
* The images in (19) lie inside the specified enlargement on the retained sets by the bounds on $u,k,h$ and their curls. The trace subtraction and change of Gaussian density in SC254 §7 now give the averaged charge $C n/L^4$. The exterior-dependent restriction of $A_0$ costs a polynomial times $e^{-c b}$ as in that section. On **bad pins** use that same crude Haar comparison directly with $A_0$ and the unrestricted conditional in axial coordinates. The gauge fixing still works, with no chart requirement on the pins. This costs at most $C[\beta(T+L)L^3+d_X\log(C\lambda)]$ times their $Q$ probability. These errors are absorbed since $b\ge\beta^{3/11}$.

This proves the asserted average under $Q$ and hence (1). It gives no uniform bound at an arbitrarily chosen pin.

## 5. Delete a tube in the presence of other observations

Use at most $k\le\beta^2$ deterministic tubes with the same $T,r,L$ and disjoint outer spatial boxes including their boundaries. Let $Z$ be **any** exterior transcript from the joint exterior. The tube inputs are read through their independent output kernels given this exterior. One example is the temporal-gauge record of spatial links whose endpoints all lie outside the padded spatial boxes, at any times in the segment. Indeed gauges at distinct spatial vertices can be started independently. The time columns of the exterior vertices are exterior data. Include any exterior random seeds independently of the tube randomizations. Randomized predictions from $Z$ and all tube records are allowed. A posterior that also needs links crossing a buffer is not covered.

For a binary test, let $e_\pm$ be its wrong masses under two measures $M_{g_\pm,h_\pm}$. Form an exterior-only test by majority under the product of the reference laws, at the same $Z$, breaking ties arbitrarily. Its wrong masses $\tilde e_\pm$ satisfy
$$
           \tilde e_\pm\le k e^{-b}
                    +4\exp(C k n/L^4)\, e_\pm .                     \tag{7}
$$
In fact outside the union of the exceptional events the true conditionals factor, and the relative entropy from the common product is at most $C k n/L^4$. If majority errs, the reference error there is at least $1/2$. Binary data processing gives actual error at least $\tfrac14\exp(-2C k n/L^4)$ on that same exterior. Integrate and enlarge $C$. No union over tests, possible values of $Z$ or levels of an eigenvalue is needed.

For SC254 §8's slow nodal parts, take the same unit on both ends for each sign, with the ends just outside the padded interval. At a central row, replacing the two-end weight by the square of this unit costs $O_a(\sqrt{(T+L)/m})$ in first norm by two applications of Cauchy and spectral displacement. Thus if both central errors are $m^{-c}$ or smaller, $c>0$, (7) gives the following.

* For any **fixed** $k,r$, take $L$ sufficiently large but fixed. Both exterior-only errors are $O(m^{-c'})$ for some $c'>0$, since $C k n/L^4$ can be made smaller than $\tfrac12\min(c,1/3)\log m$, and $b$ remains a positive multiple of $\log m$.
* At $L=\lfloor\beta^{1/11}\rfloor$, even $k=o(L)$ maximal cubes of side $\lfloor L/100\rfloor$ leave exterior-only errors at most $\exp(-c'\beta^{3/11})$.

In particular a parity requiring the other observations **and** any of these separated records for exponentially accurate discrimination is excluded. The sheet of links between the tube and the transcript matters. In the parity comparison of SC254 §8, conditional on the other bits, the last bit distinguishes the two central parities perfectly whereas the other bits alone have identical laws. This would violate (7) with a small exceptional mass. For the actual CW251 classifier there are also readings throughout the buffer. Treating them as exterior would change the conditional specification, and iterating (7) across touching tubes is unjustified. The full physical loss after arbitrary waits, GA30.5, unselected vacuum and nontrivial interacting total match are still open.

**Sources and controls.** Compare [OR247 §3](orbit247.md) on the second charge for squared prediction, [RP248](row248.md) on a uniformly sampled position and [XS56](swap56.md) on an entire color given the complementary history. Equation (7) concerns classification under two endpoint weights. It does not assert a second-norm projection estimate with no success flag. The parallel [CT254b](ct_gain254.md) bounds the marginal price with a second term for thin tubes. At main de138ed5e845d9bce916d6c91d4e20b413fc55f6 the targeted searches “Wilson rare exterior”, “Wilson conditional cylinder” and open PR searches “Wilson exceptional exterior”, “Wilson cylinder classifier” returned no matches. The boundary-condition search led to Sourav Chatterjee [Definition 2.3 and Theorem 2.4](https://arxiv.org/pdf/2006.16229#page=7), which use decay for every boundary condition. No such decay is assumed or obtained here. See [finite controls](exception254.py). Same-family work, independent review open.

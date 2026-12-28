# HT252. A heat law for repeated observations of one spatial Wilson link

28 December 2026 UTC. Use the lattice, joint limit, true unprojected stationary transfer $P$, real invariant units $f$ of cost at most $a/m$ and inputs of [DP252](dipole252.md), in particular [LL247 §§2–5](local247.md). Fix $a,C>0$. Read one oriented spatial link $x_t=X_{t,e}$ at times $0=t_1<\dots<t_h\le C\beta$ under the squared tilt $f(X_0)^2$. Moving the tilt anywhere within $O(\beta)$ times costs $o(1)$ in total variation by LL247 §2. Write $l_i=t_{i+1}-t_i$. For $s>0$ use the central heat density against probability Haar on the unit quaternion sphere
$$
 H_s(g)=\sum_{d\ge1}d\,e^{-(d^2-1)s/6}\chi_d(g),\qquad
 \chi_d(\theta)=\sin(d\theta)/\sin\theta.
$$
This convention gives normalized first nonconstant character $\tfrac12\chi_2(g)=\operatorname{Re}g$ and generator $\Delta_{S^3}/6$.

**Claim.** For every fixed $h$ and $\delta>0$, uniformly when $l_i\ge\delta\beta$, the joint density of the observations relative to product Haar is
$$
                  \prod_{i=1}^{h-1}H_{l_i/\beta}(x_i^{-1}x_{i+1})
                       +o(1)                                      \tag{1}
$$
in supremum, where $x_i$ in this formula labels the ordered readings. The comparison starts Haar and uses independent increments. For **two** observations alone, (1) holds in total variation whenever $l_1\to\infty$, even if $l_1/\beta\to0$. For bounded gaps we give only a common comparison independent of $f$. All conclusions also hold on observing the normalized posterior directions of [FP251 §2](forest251.md), using the fixed-$K$ hypotheses of [RE251](repeat251.md). No gauge charge is inserted in the original Wilson vacuum. These statements concern the law of a path in temporal gauge.

## 1. Character estimate

Let $\pi_d$ denote the irreducible unitary representation of dimension $d\ge2$, $c_d=d^2-1$. Use the real inner product $\operatorname{Re}\operatorname{tr}(U^*V)/d$. Put $F=f\pi_d(X_e)$, a unit, and $A_d=\beta(1-P)/c_d$. We prove that **along any sequence $d=o(\sqrt\beta)$**, including fixed dimensions, the spectral law of $A_d$ at $F$ tends weakly to $\delta_{1/6}$.

For the three imaginary unit generators $b$ write $B_b=d\pi_d(b)$, where $d\pi_d$ denotes the Lie differential. Then
$$
 \sum_b B_b^*B_b=c_d I,\qquad
 \operatorname{Re}\operatorname{tr}(B_b^*B_{b'})/d
                       =(c_d/3)\,1_{b=b'} .
$$
Indeed on the symmetric power of degree $d-1$ a single generator has imaginary eigenvalues $i(d-1-2j)$, $0\le j<d$. Their mean squared modulus is $c_d/3$. Conjugation rotates the three axes, forcing the second formula and making the sum commute with the representation. Irreducibility and the trace give the first formula. The sum of squares of these orthonormal invariant vector fields on the group gives the round Laplacian, since their integral curves are unit-speed great circles. Thus the displayed heat series has these Fourier multipliers. Its positivity also follows from the limiting probabilities below, and its integral is one.

Use the test flow of DP252 §2, with the walk average $H=\sum_p w_p\pi_d(U_p)$ in place of the quaternion average. The representation is $O(d)$-Lipschitz in chord distance by the generator bound. Each fixed loop has squared and fourth chord moments about identity bounded by $O(\beta^{-1})$ and $O(\beta^{-2})$. Indeed the exponential tail in LL247 §2 before the logarithmic threshold, integrated up to the action maximum, costs a bounded second action moment plus $O_a(\beta^2/m)$ for a face at the tilt row. Shifting by a bounded number of rows adds $O_a(\beta^2/\sqrt m)$. Use a fixed filling and Minkowski. Thus $\|fH-F\|_2=O_I(d/\sqrt\beta)=o(1)$.

To control the linearization uniformly, after transporting the endpoints as in DP252 let $X_p,Y_p$ be the two walk products, $D_p=Y_p X_p^{-1}$. In normalized matrix norm,
$$
 \pi_d(Y_p)-\pi_d(X_p)=
 d\pi_d(\operatorname{Im}D_p)\,\pi_d(X_e)+E_p,
 \qquad
 |E_p|\le C d^2\big(|D_p-1|^2+|D_p-1|\,|X_p-X_e|\big).
$$
Write $D_p=\exp(\theta b)$ along a shortest arc. The exponential remainder after the linear term is at most $d^2\theta^2/2$ by integrating the second derivative, and $|\theta-\sin\theta|\le C\theta^2$. Replacing $\pi_d(X_p)$ in that term costs the second error. Both distances come from fixed loops. Hence $\sqrt{\beta/c_d}\|E_p\|_{L^2(E_f)}=O_I(d/\sqrt\beta)=o(1)$. This bound uses fourth moments before making any large-chart approximation.

For the leading terms the common unitary on the right drops out and $|d\pi_d(z)|^2/c_d=|z|^2/3$. The quaternion sum $\sqrt\beta\sum_p w_p\operatorname{Im}D_p$ has exactly the signed temporal curl expansion of DP252 §2, with the same enlarged-chart error and the same variance bound $3\|I\|^2+o(1)$ for the second moment. The cost of changing $f$ across the pair is $O_I(\sqrt{\beta/(m c_d)})$ in the square root of the form. Consequently
$$
       \limsup\langle fH,A_d fH\rangle\le\|I\|^2/2.
$$
Truncating the generator before changing vectors, then using DP252 (2), gives tightness and mean at most $1/6$ in every weak limit.

For the inverse moment repeat the two integrations by parts of DP252 §3 with the **same scalar score** $S_b$. For $G$ transforming as $\pi_d(X_e)$ the derivative is $\phi_u B_b G-\phi_v G B_{b_v}$ with $B_{b_v}=\pi_d(X_e)^{-1}B_b\pi_d(X_e)$. Thus $F B_{b_v}=B_b F$. Pairing with $B_b F$ and summing gives $c_d(\phi_u-\phi_v)\langle F,PG\rangle$ after expectation, by skew adjointness and the sum of squares. Moreover $|\sum_b B_b F S_b|^2=(c_d/3)f^2\sum_b S_b^2$. Cauchy and the scalar score bound therefore give, after division by $c_d^2$,
$$
 (\phi_u-\phi_v)^2|\langle F,PG\rangle|^2
       \le 2\langle G,A_d G\rangle(\|\nabla\phi\|^2+o_\phi(1)).
$$
Use $G=(A_d+z)^{-1}PF$ at fixed $z>0$. Removing the numerator $(1-c_d\lambda/\beta)^2$ from its spectral integral costs at most $2c_d/\beta=o(1)$. As in DP252, optimize over fixed $\phi$ and let $z\downarrow0$. Each weak limit has inverse moment at most six. This proves concentration.

## 2. Joint moments at fixed rank

For fixed $d$, concentration and bounded spectral calculus yield
$$
 \|P^l(f\pi_d(X_e))-e^{-c_d l/(6\beta)} f\pi_d(X_e)\|_2=o(1)
                        \quad(0\le l\le C\beta).                 \tag{2}
$$
For $d=1$ use ordinary spectral displacement. For fixed matrix entries the normalized matrix second norm suffices. For any product of fixed matrix entries at the observation times, replace the final copy of $f(X_0)$ by $f(X_{t_h})$ at cost $O(\sqrt{\beta/m})$ by Cauchy. Starting at the right end, apply (2) and multiply by the next observation. Each product of fixed coefficients belongs to a fixed finite linear span of coefficients by tensor decomposition, with uniformly bounded coefficients at every stage. Errors stay $o(1)$ through the fixed number of bounded multiplications and contractions. Finally the initial $x$ is Haar even under $f^2$ by vertex gauge invariance. This proves exactly the joint moment comparison with (1). For directions, bounded derivatives at fixed dimension and [RE251 (2)](repeat251.md) give the same moments. Its displacement proof uses only invariance and the small form cost, or one may restrict to the spectral band there.

This argument requires no a priori positivity for the heat series. For any fixed positive $s$, take $l/\beta\to s$ for two observations. The Fourier coefficients of the relative increment converge to the stated scalar multipliers by the preceding comparison. Compactness and polynomial density identify the absolutely convergent central series with a probability law. Convolution multiplies these coefficients, justifying the independent-increment comparison.

## 3. From moments to uniform densities

On an open stationary segment average over all row-dependent gauge frames, transforming any posterior directions as well. As in [GH250 §1](gauge250.md), the factors left after dividing by the projected temporal interactions are normalized densities on successive frame increments, using only the original rows. Here there is no closure constraint. The initial frames are independent Haar, and conditional on the original rows the increments are independent across time. The squared tilt and both Perron factors are invariant. Condition also on original directions and the other vertices' frames. At the source of $e$ the conditional increments are independent quaternion exponentials with field length at most $6\beta$, as in [TP251 §2](temporal251.md). Each observed link now has form $g_t Z_t$ with the source frame $g_t$ and fixed $Z_t$.

For a gap $l$ the conditional transition density of $g_t$ has Fourier matrix norm at most $e^{-c(d-1)l/\beta}$ in dimension $d$, by GH250 (2) at one vertex. When $l\ge\delta\beta$ this gives a uniform summable tail $\sum_d d^2 e^{-c(d-1)\delta}$. Fixed truncations are uniformly equicontinuous, also after translations. Products for the fixed number of gaps and mixtures over all conditioning data are uniformly bounded and equicontinuous. The same is true of the heat comparison. Thus the moment comparison forces uniform convergence of the density difference to zero by compactness and density of matrix coefficients on the product. This proves (1).

## 4. Two readings with a smaller diverging gap

Put $l=l_1\to\infty$, $k=\max(1,\sqrt{\beta/l})$. Under common left and right frame changes the pair is invariant, so the first reading is Haar independent of the relative increment, whose law is central. For every fixed $L$, uniformly for $2\le d\le Lk$, the increment multiplier differs from $e^{-c_d l/(6\beta)}$ by $o_L(1)$. Indeed $d=o(\sqrt\beta)$ and $c_d l/\beta$ is bounded. Apply §1 to $(1-c_d\lambda/\beta)^l$ on compact spectral intervals, then use tightness. The multiplier is the normalized character expectation, differing from $\langle F,P^l F\rangle$ by $O(\sqrt{l/m})$. For directions there is the additional $O(d/\sqrt\beta)=o_L(1)$ Lipschitz cost. Uniformity follows by taking arbitrary sequences in the stated range.

Here the linear exponent from §3 is insufficient. For a single quaternion exponential of field length $J>0$, the successive ratio $v=I_{j+1}(J)/I_j(J)$ is the mean of $u$ with weight $e^{Ju}(1-u^2)^{j-1/2}$ on $[-1,1]$, as derived in GH250 §1. Integration of the derivative with exponent $j+1/2$ gives
$$
        1-v^2\ge E(1-u^2)=(2j+1)v/J .
$$
If $v\le1/2$ use that bound directly, otherwise $1-v\ge (2j+1)/(4J)$. Multiply these estimates from $j=1$ through $d-1$ using $J\le6\beta$ and include zero field by continuity. The conditional gap multiplier norm is at most
$$
                 \exp[-c l\min(d^2/\beta,d)],\qquad d\ge2 .
$$
Translations and mixtures preserve the bound. The absolute Fourier tail above $Lk$ is therefore at most $k^3 o_{L\to\infty}(1)$ uniformly, since $l\min(d^2/\beta,d)\ge d/k$ for $d\ge k$. The same holds for the heat law. The low dimensions cost $o_L(1)k^3$ at fixed $L$. Hence the supremum of the increment density difference is $o(k^3)$.

Integrate first on the chord ball of radius $M/k$ about identity, of Haar mass at most $CM^3/k^3$. The remaining mass of either law is $O(M^{-2})$ by RE251 (2) and the heat first character, using the diameter bound for $k=1$. Let $M\to\infty$. This proves the stated total variation comparison.

## 5. Bounded pair gaps and the pressure consequence

If $l$ remains bounded, restore time links and average one common independent Haar vertex frame at each spatial vertex. Conditional on the full link configuration this reconstructs the temporal-gauge readings by parallel transport along the two time columns followed by these frames. For directions first use their normalized local posterior, including all incident spatial faces. The resulting kernel depends only on the gauge orbit of a fixed four-dimensional box. The LL247 §§3–5 proof applies to this fixed orbit: include a fixed observation tree, use the finitely many remaining loop coordinates, each with bounded filling at depth comparable to $B$, and apply its Gaussian comparison and (5) there. The orbit law is within $o(1)$ in total variation of the untilted one, uniformly in the squared tilt. No heat law is asserted at a fixed integer gap.

In the full joint pressure setting of FP251 §§4–5, let the residual after its deletions be a fixed number of such separated readings of one edge, or a pair at any separation. Let $p$ be the equilibrium expectation of the residual test $\phi$, including the same normalized posterior and all binning. The comparisons above and the subsequence alternative for the pair give $E_f\phi=p+o(1)$ uniformly on each fixed band. In [FP251 (5)](forest251.md) first take the cutoff limit, then the band parameter to infinity. Thus $D_k(A)^{1/k}\le p+o(1)$ and $D_k(A^c)^{1/k}\le1-p+o(1)$, with $k$ now the circle repetition count there. The smaller root is at most $1/2+o(1)$, an additive estimate even for rare tests.

Compare A. M. Brzoska, F. Lenz, J. W. Negele and M. Thies, [Diffusion of Wilson Loops](https://arxiv.org/pdf/hep-th/0412003), §§III–IV on a phenomenological diffusion time and the relation to character scaling. The present derivation fixes the lattice width at one and the times explicitly, conditional on DP252's local fluctuation inputs. No empirical loop law enters. Main searches for “Wilson heat increments” and “Wilson high characters” and an open PR search for “Wilson heat increments” returned no matching statement.

**Decision.** This handles fixed many separated readings, and two at arbitrary gaps. It does not control a growing number of increments or several different links jointly. A separate invariant sign can be tensored into the dynamics without affecting any link law. The unrestricted pressure loss, interacting total matching and unselected vacuum remain open. Same-family argument and [finite controls](heat252.py).

## 6. Fixed multiplicity at all spacings on a single edge

For **every fixed $h$**, under the same hypotheses, the full law of the readings is within $o(1)$ in variation of the corresponding untilted law uniformly over placements. Apply §5 to get the smaller pressure root at most $1/2+o(1)$ for this residual. When all gaps diverge, (1) holds in variation even at different diverging scales.

Indeed pass to a subsequence with each gap fixed or diverging. Call diverging gaps long. Group readings connected by fixed gaps into clusters, allowing singletons. Write $y_i$ for readings and $z_i=y_i^{-1}y_{i+1}$. The first reading is Haar independent of all increments by constant source gauge symmetry. The comparison consists of **independent** equilibrium increment lists of the separate clusters and independent $H_{l_i/\beta}$ increments at long gaps. We compare both tilted and untilted laws to it.

### Short lists after an empty interval

For any real test $U$ of the joint increments in a cluster of span $j=O(1)$ with $\|U\|_\infty\le1$, put $c=E U$ in equilibrium and $G(X_0)=E[U f(X_j)\mid X_0]$. For $u\to\infty$, $u\le B=\lfloor\beta^{1/29}\rfloor$,
$$
                           \|P^u G-c f\|_2=o(1).                  \tag{3}
$$
Here is the local comparison required for this claim. For a single cluster or two copies separated by $2u$ steps, one reflected in time, the joint laws of the within-cluster increments under a slow square tilt are within $o(1)$ in variation of the product of their corresponding equilibrium marginals. Move the tilt to before the boxes below at cost $O(\sqrt{\beta/m})$ in first norm for distances $O(\beta)$. Restore time links. Center disjoint four-boxes of side $b'=\lfloor u/3\rfloor$ at the clusters. LL247 §§3–5 still apply. Its mean error $O(B^{-4})$ is at most $O((b')^{-4})$, and $C(b')^{10}(\log\beta)^{3/2}/\sqrt\beta=o((b')^{-4})$ with the same tail cutoff constants.

Inside each box use [TU252 §§2–3](tube252.md)'s tree for a fixed patch containing $e$ and its incident spatial faces, rooted at the **target** of $e$ with entrance at the lower time boundary. A fixed patch permits any root. The required finite local list has bounded loop fillings at depth comparable to $b'$. Its original conditional law in tree coordinates is within $o(1)$ in averaged variation of the centered Gaussian chart comparison. Indeed the missing chart mass tends to zero on average, the density comparison costs $o(1)$ and TU252 (3) for the fixed list costs $O((b')^{-4})$ in mean by LL247 (5). Use Gaussian shift affinity for the last step. No seam replacement is needed. Map to quaternions and apply the local equivariant posterior if requested.

Cancel the temporal columns within a cluster. In $y_i^{-1}y_{i+1}$ the common source frame cancels, leaving conjugation by the incoming target frame. This uses preceding root transport and the entrance tree. The centered list is invariant under this conjugation by color symmetry and posterior equivariance. Replace the last list first in bounded tests since its conjugating frame can depend on the preceding exit. This gives independent comparison lists to error $o(1)$. The same proof at $f=1$ identifies their equilibrium marginals up to $o(1)$.

By reversibility, $\|P^uG\|^2$ is the expectation of a reflected and a forward copy of $U$ separated by $2u$ with factors $f$ at the two far ends. Replace their product by $f^2$ at the midpoint at cost $O(\sqrt{(u+j)/m})$. The comparison gives $c^2+o(1)$ since reflection preserves the mean of the reversed test. Likewise $\langle f,P^u G\rangle=c+o(1)$ with one copy. This proves (3).

### Collapse long increments without a dimension factor

For each gap put $k_i=\max(1,\sqrt{\beta/l_i})$. For fixed $L$ test products of
$$
          d_i^{-1}\chi_{d_i}(w_i^{-1}z_i),\qquad
                  d_i\le L k_i,\quad w_i\in SU(2) .
$$
Their expectations differ from those of the independent comparison by $o_L(1)$ uniformly. Indeed on long gaps first replace posterior directions in those factors alone by raw links, at total cost $O(\sum_{\rm long}d_i/\sqrt\beta)=o_L(1)$ by the displacement bound. This avoids sharing posterior randomness with a neighboring cluster test. Replace one copy of $f$ by its value at the final row as in §2.

Work backwards. For a terminal cluster take $U$ to be its product of short factors. For its incoming long gap $l$ of dimension $d$, choose $u\to\infty$, $u\le B$, $u=o(l)$. With $\pi=\pi_d(X_e)$ in normalized matrix norm,
$$
 \|P^u(\pi G)-\pi P^uG\|_2
       \le C d\sqrt{u/\beta}=o_L(1).
$$
Use conditional Jensen with $|U|\le1$, weighting the squared difference of the two link matrices by $f^2$ at the cluster end. Apply (3) of CY252 with this shifted tilt and the representation Lipschitz bound. By (3) here, contractivity, and §1's spectral concentration for $d=o(\sqrt\beta)$,
$$
 P^l(\pi G)=c P^{l-u}(\pi f)+o_{L^2}(1)
       = c e^{-c_d l/(6\beta)}\pi f+o_{L^2}(1).
$$
Indeed $c_d l/\beta=O_L(1)$ and $c_d u/\beta=o(1)$, so the compact spectral calculation of §4 applies also to the squared error. For $d=1$ use ordinary displacement. The normalized trace against the left endpoint unitary and $w_i^{-1}$ has norm one, so the long factor collapses to $e^{-c_d l/(6\beta)}\chi_d(w_i^{-1})/d$ times the cluster mean. Earlier factors are bounded by one and the outside $f$ has second norm one. Iterate, finishing by the one-cluster comparison at the first cluster. No growing character dimension multiplies the error.

### Inversion

Given the conditioning of §3, $z_i=Z_{t_i}^{-1}(g_{t_i}^{-1}g_{t_{i+1}})Z_{t_{i+1}}$ are independent translated gap increments. Thus absolute Fourier tails on the product are bounded by the products of the bounds in §4. The same holds for the separate equilibrium clusters and long heat increments. Each normalized translated character is multiplied by $d_i^2$ in density inversion. Outside the rectangle $d_i\le L k_i$ the total supremum cost is at most $o_{L\to\infty}(1)\prod_i k_i^3$ by a union bound. Inside, the last calculation costs $o_L(1)\prod_i k_i^3$ for fixed $L$. On the product of chord balls of radii $M/k_i$ the Haar volumes cancel these powers, with factor at most $(CM^3)^{h-1}$. Outside, either probability costs $O_h(M^{-2})$ by the displacement estimates. Take the cutoff limit first, then $L$ and $M$ to infinity. This proves the comparison on every such subsequence, hence the uniform result.

**Decision after the mixed-gap test.** Retire fixed multiplicity on one edge even as a source of different limiting preferences. A bounded-gap cluster retains its own joint distribution and cannot be counted as fresh independent draws. Error summation and Fourier volume here are not uniform for growing multiplicity. Use TU252 for the weaker logarithmic-window obstruction. Test simultaneous nearby spatial links next, where charged functions on a graph can mix and one Casimir need not suffice. The lead supplied §6 with a fresh same-family review of the high-character and cluster arguments. No independent audit.

# FH140. Fourth moments at finite sides and a square-root coupling power for the same projected information

21 December 2026 UTC. Same-family working argument. Independent verification open. Continue [HG140](tensor140t.md), using precisely its finite isotropic Wilson law, normalization, cuts, notation and local inputs. We additionally use the elementary Green difference estimate in [W10](ward10.md) and the two-arc argument of [VA67 §1](variance67.md), with the needed moment argument below. There is no volume-first or phase premise.

## 1. Statement

Retain $65536h\le\min(s,M)$, $h$ sufficiently large and dyadic, $L=\log(2h)$. For $\beta\ge h^6$ one has
$$
 \boxed{\quad
       I_P(X;Y)\ \le\ C_*\left[V\left(h^{-3}L^3+
                        h^3 L^4/\beta\right)+\log(2+\beta)\right] .
       \quad}                                                        \tag{1}
$$
The ordinary assertion holds too. As in HG140 (1), log heat and the expected complete sum of signed forecast costs are bounded by the same right side. Choosing $h$ dyadically just below a sufficiently small constant times $\min(s,M,(\beta/\log(2\beta))^{1/6})$ gives a coupling-limited cost per site of
$$
 C_* \beta^{-1/2}\log^{7/2}(2\beta)+C_* V^{-1}\log(2+\beta).
$$
In particular on comparable sides and periods of order $m$, whenever $c m^6\le\beta\le C m^6\log^2(2m)$ the **total** is $O(\log^{7/2}(2m))$. At $\beta\ge c m^6\log(2m)$ this improves to $O(\log^3(2m)+\log(2+\beta))$. The lower condition on $\beta$ is not known at the AP138 crossing. The physical cost $\log(5/4)$ on the specified boxes is open.

## 2. A finite fourth moment for deterministic sums of faces

In the ordinary four-dimensional torus take a lifted patch with axes of length at most $1024h$ and choose an origin in it. Use a common frame for the scaled imaginary faces $F$ by going out in coordinate order from that origin, including all four axes. For any deterministic real or color-valued array $w$ supported in the patch,
$$
        \|\langle w,F\rangle\|_{L^4(Q_{\rm full})}
              \le C_*(\|w\|_{\ell^2}+h^{-1}\|w\|_{\ell^1}).           \tag{2}
$$
Here $Q_{\rm full}$ denotes the ordinary law before integrating the interiors. One can also use other paths of length $O(h)$ in a common lift inside this patch. Indeed changing the path per term costs $O(h^2/\sqrt\beta)\|w\|_1$ by filling the comparison loop with $O(h^2)$ elementary faces and using Hölder with the face moments. This is at most the second allowance in (2). All patches used below, including the collars in HG140, fit with a margin. Only subgaussian elementary face tails are needed in this proof.

Use the positive scalar four-dimensional Laplacian and $g$ equal to its Green kernel times a smooth cutoff one through radius $h$ and zero beyond $2h$. Put $\psi=\delta_0-\Delta g$. As in [SH67 (3)](shell67.md), by the product rule using Green differences up to order two,
$$
  \|\nabla g\|_1\le C_*h,\qquad
  \|\psi\|_\infty\le C_*h^{-4},\quad
  \|\psi\|_1\le C_*,\quad
  \|\nabla\psi\|_1\le C_*/h .
$$
For the last estimate the derivative is on the annulus, where a third cutoff difference, a second cutoff difference times a first Green difference or a first cutoff difference times a second Green difference each contributes $O(h^{-5})$ with the appropriate undifferentiated factors. With $d$ the full cubical coboundary use
$$
 w=d v+d^* b+\psi*w,\qquad
 v=d^*(g*w),\qquad b=d(g*w).
$$
One has $\|v\|_1+\|b\|_1\le C_*h\|w\|_1$ and $\|d v\|_2\le C_*\|w\|_2$ since $dd^*$ has symbol bounded by that of $\Delta$ and $\widehat{\Delta g}=1-\widehat\psi$. The first differences of $g$ decay as $C_*(1+|x|)^{-3}$ by W10. Thus $\|v\|_2\le C_*\|w\|_1$, and the sum of $|v|$ on any one coordinate path in this frame is at most $C_*\|w\|_1$ as well. Indeed the kernel is square summable in four dimensions and absolutely summable on every straight line uniformly in its offset. A direct score variance bound proportional to $\|v\|_2^2$ would **not** prove (2).

### Cancellation in the four-dimensional score

For each edge let $S_e$ denote the scaled left derivative of the full log density, expressed in the original tail frame. Extend the fixed-coordinate frame over the entire convolution collar, still with path lengths $O(h)$, before applying either difference operator. Let $V_e=G_x Y_e G_y^{-1}$ for the coordinate-order product $G$ and the full link (here $Y_e$ denotes a link anywhere in the patch). These paths give $\|1-V_e\|_p\le C_p h/\sqrt\beta$ for fixed $p$, since the final single step sorts past $O(h)$ links. Moving a variation to the face base and comparing the two orders of three swaps around a cube as in [W10.3](ward10.md) gives, in fourth norm cell by cell,
$$
 \|(d^* F)_e+\operatorname{Ad}_{G_x} S_e\|_4
       +\|(d F)_c\|_4\le C_*h/\sqrt\beta .
$$
In detail, transport changes cost a product of $O(1)$ link chords in the frame, summed, with one scaled face component. Linearizing the equality of products of three face ratios on the two sides of a cube leaves bounded multiples of $\sqrt\beta$ times products of two face chords. Hölder and the marginal eighth moments suffice. Thus the error against $v,b$ costs $C_*h^2\|w\|_1/\sqrt\beta$.

To bound $\sum_e\langle v_e,\operatorname{Ad}_{G_x}S_e\rangle$, take the scaled vector field on the product of links
$$
 \mathcal V_e=\beta^{-1/2}\operatorname{Ad}_{G_x}^{-1}v_e
$$
in left frames. Write $\ell$ for the full log density, $Y_*=\mathcal V\ell$. Its fourth norm satisfies
$$
              \|Y_*\|_4\le C_*(\|w\|_2+h^{-1}\|w\|_1).        \tag{3}
$$
Here one must retain the curl in the action Hessian. We supply the details, including the derivative of the frames.

The ordinary Haar divergence of $\mathcal V$ has absolute value at most $C_*\|v\|_1/\sqrt\beta$ since a coordinate path uses any one edge at most once. The frame derivative along $\mathcal V$ in the unscaled coefficients of the test has sum of norms bounded by $C_*\|v\|_1\|w\|_1/\sqrt\beta$, since for each edge the bound is $C_*|v_e|\sum_{b\in G_x}|v_b|/\sqrt\beta$ and the path sum is bounded above as just shown. Its pairing with the scaled full scores has second norm at most this bound times a constant, since each score has bounded second norm and the previous derivative estimate uses deterministic absolute coefficients.

Freeze the velocities at the given field and multiply each link on the left by its corresponding one-parameter rotation. Along this path the second derivative of the action is the sum over faces of the squared norm of the first derivative of the scaled face product plus the pairing of the scaled chord with its second derivative. For one face the latter costs $C_*(\sum_{e\in p}|v_e|)^2/\sqrt\beta$ in second norm. For the first derivative, transport the inserted colors to the base in the common frame and remove the final unit face by right translation. Its difference from the signed curl $(dv)_p$ is bounded in fourth norm by $C_* h\sum_{e\in p}|v_e|/\sqrt\beta$, using the incident $V_e$ and the inverse occurrence at backward edges. Therefore
$$
 \|\mathcal V Y_*\|_2
 \le C_*\left(\|dv\|_2^2+
             h^2\|v\|_2^2/\beta+\|v\|_2^2/\sqrt\beta
                              +\|v\|_1\|w\|_1/\sqrt\beta\right).
                                                                    \tag{4}
$$
The right side is bounded by $C_*(\|w\|_2+h^{-1}\|w\|_1)^2$ since $\sqrt\beta\ge h^3$. Integrating the divergence of $e^\ell Y_*^3\mathcal V$ gives
$$
 E Y_*^4=-3E Y_*^2\mathcal V Y_* - E Y_*^3\operatorname{div}\mathcal V .
$$
Hölder and the divergence bound give (3). Estimating each path sum by $\|v\|_1$ would lose a power of $h$ in (4).

### The part left on the shell

Take one orientation $ij$ of $\psi*w=:\sigma$, and compare the paths to those going first along $i$, at cost $C_*h^2\|w\|_1/\sqrt\beta$ as above. Use this axis as time. At each time $t$ the fields in the common root frame have an additional common transport from the axis through the row origin, which can be removed when taking the norm of a vector sum at that time. For separate color weights use the three scalar arrays, bound their vector sums, then add. Write $E_t(x)$ for the effective electric face, as in [SH67 §1](shell67.md), $g_{t-1}(x)$ for the preceding time link and $P_{t,x}$ for the within-row paths. For any scalar $c(x)$ supported in this row of the enlarged patch one has
$$
 \left\|\sum_x c(x)\operatorname{Ad}_{P_{t,x}}
     (E_t(x)+\operatorname{Ad}_{g_{t-1}(x)^{-1}}E_{t-1}(x))\right\|_4
 \le C_*(\|c\|_2+h\|c\|_1/\sqrt\beta).                              \tag{5}
$$
Here $E_t$ is in its original vertex frame. To verify (5), split active $j$ links by parity in another spatial direction of this cut. Bypass each occurrence of an active link in any path by the opposite-parity three-step detour of SH67. This costs $O(h\|c\|_1/\sqrt\beta)$ by Hölder with the eighth moments of the scaled faces. Each component of the remaining vector is a difference of the two scaled outgoing half-scores tested against coefficients of second norm at most $\|c\|_2$, independent of those active links given the other links of this row. The spatial halves cancel. To see its fourth moment bound, pin the opposite row and those other starting-row links. Translate the active links by the indicated left rotations times $t'/\sqrt\beta$ in one arc and $-t'/\sqrt\beta$ in the other. Taylor's bound on each log costs $C_* (t')^2\|c\|_2^2$ from bounded incidence. The product of the two translated arc kernels integrates over the active links to at most the original square integral by Cauchy and Haar invariance. This is the two-arc argument of VA67 §1, giving exponential moment at most $\exp(C_* (t')^2\|c\|_2^2)$ for all real $t'$. In particular the fourth norm is at most $C_*\|c\|_2$. Every period used for this rotation is even.

Returning to the full frame, the second term of (5) can use the original path to the preceding face at cost $O(h\|c\|_1/\sqrt\beta)$, by moving its last temporal step past the row path. Thus summing (5) with $c=\sigma_t$, dividing by two, recovers the desired sum up to a coefficient difference with first norm $O(h^{-1}\|w\|_1)$ from $\|\nabla\psi\|_1$. The integral of the error against scaled faces obeys the same fourth norm bound. Finally
$$
          \sum_t\|\sigma_t\|_{\ell^2}
             \le \|w\|_1 \sum_t\|\psi_t\|_{\ell^2}
             \le C_* h^{-3/2}\|w\|_1
$$
by Minkowski and the shell bounds in four dimensions. This finishes (2) without a fourth-moment summation theorem in time.

### Consequence for rectangles

A rectangle of sides $l_1,l_2$ in the patch, with $n=l_1 l_2$, has
$$
              \|1-Y_{\rm rect}\|_4\le C_*\sqrt{n/\beta}.           \tag{6}
$$
Write the product by sorting its two sides past each other, giving one conjugated face per unit square, with prefixes of length $O(h)$ from a common root. Replacing the product by one plus the sum of its imaginary linear terms costs $C_* n^2/\beta$ in fourth norm by telescoping, using unit norms for the remaining products, and $1-\operatorname{Re}U_p=|1-U_p|^2/2$. Apply (2) to the linear terms, whose deterministic scalar coefficients are signs on $n$ distinct faces. Since $n\le C_*h^2$ and $\sqrt\beta\ge h^3$, both $n/h$ and $n^2/\sqrt\beta$ are $O(\sqrt n)$. This proves (6). The proof works on the actual finite torus where the additive error of [BR65 (1)](bridge65.md) would not be controlled. By sorting as in HG140 (2), all three bounds there with second moments now hold also with fourth moments. In particular $\|q_e\|_4\le C_*a_e$ and $\|1-H_e^j\|_4\le C_*a_e/\sqrt\beta$.

## 3. Which random directions can be summed

Keep HG140's rectangles, velocity $v$, $E_j,E$, transverse fields and potential means on the section. We use deterministic coefficient arrays **in a single patch frame**. For precision, let $\mathcal H_j$ be the real space of edge arrays on $Q_j$ zero on its known edges, with inner product of their curls. This is positive definite by the connected graph. It depends on the fixed geometry only. Let $v^\alpha$ be an orthonormal basis in that norm, and $\phi^\alpha$ their Hodge potentials with the additional operation of subtracting the mean **within each tile**. This operation leaves the potentials of $O_jv$ unchanged on our section. The line estimates of HG140 §4 by duality give
$$
      \sum_\alpha|\phi^\alpha(y)|^2\le C_*hL,\qquad
      \sum_\alpha|v^\alpha_e|^2\le C_* a_e L .                       \tag{7}
$$
Indeed the component evaluation norm squared is the sum of its squared values on the basis, and there are three components. This basis is deterministic even though the actual coefficient vector representing $O_jv$ depends on the field. For linear functionals $\ell_j$ of those arrays with random coefficients,
$$
 \sup_{E=1}\left|\sum_j\ell_j(O_jv)\right|^2
     \le C_*\sum_{j,\alpha}|\ell_j(v^\alpha)|^2                      \tag{8}
$$
by Cauchy and $\sum E_j\le C_*E$. Apply this only to the terms from the indicated potential pairing or chart correction. For the unprojected basis arrays do not assume compatibility between patches or use (6) of HG140 on them.

### The two score terms

For a free edge, at the target row, consider either

* the difference $\Delta_e$ of chart and Haar scores in HG140 §6, rotated to frame $j$, or
* the difference in the incoming Haar score in the divergence of $O_j\mathcal S$ between its ordinary and its covariant transport, namely $(O_j(x)-O_j(y)\operatorname{Ad}_{Y_e^{-1}})\mathcal S_e$ for $e=(x,y)$, up to an overall sign.

Each is the conditional expectation given $X,Y$ of the corresponding **microscopic** difference using the full scaled score on the torus. This follows by differentiating the finite density under the integral. Conditional normalizers depending only on $W,X$ disappear for a free derivative. The chart Jacobian is included before conditioning. Each microscopic difference has squared norm in expectation at most $C_*a_e^2/\beta+O(h^{-30})$ by (6), Cauchy against the fourth moments of the full scores, and the cotangent bound of HG140 §6, still valid at $\beta\ge h^6$.

Color the free links with a fixed bounded number of colors so that no face contains two in a class, possible by bounded degree. Given **all links off a class**, its links are independent and all the patch frames and centers are fixed. Both microscopic differences are centered in this conditional product. For the incoming score this uses the zero Haar integral of both the left derivative and the right derivative of the conditional density. For the chart term the derivative of the Lebesgue density integrates to zero because that density vanishes at the chart boundary. Consequently the expected square of a deterministic weighted sum in the patch frame is at most a constant times the sum of squared coefficient lengths times these individual costs. First project the whole microscopic sum to $X,Y$, then use conditional centering on each class of the microscopic sum. Centering the already marginalized scores in a product law would be unjustified.

On the known tree edges $U_e^j=1$, so the incoming error vanishes identically. Only $O(1)$ known corner crossings remain per patch for that error, and ordinary Cauchy suffices for them by (6). Use (7)–(8) for the divergence paired with $\eta_j(y)\phi_j(y)$ and for the chart term paired on the tile of its tail. The squared dual costs per patch in expectation are bounded respectively by
$$
 C_* hL\sum_{e\subset Q_j} a_e^2/\beta+O(h^{-18}),
 \qquad C_* L\sum_{e\subset Q_j} a_e^3/\beta+O(h^{-18}).
$$
Both are $O(h^5 L/\beta+h^{-18})$ because there are $O(h^3/a)$ edges per scale.

### The divergence of the comparison stencil

Write $G_*$ of HG140 §3 as the sum over frames $l$ of $O_l^* g_l$, where $g_l=T_l(O_l F)$ with a deterministic scalar coefficient operator $T_l$. The absolute row and column sums of $T_l$ are $O(L)$. For the nonlocal part this follows by summing the differentiated bump stencils as in WG139 §3, even over just the subcollection with centers in $B_l$. Its divergence in frame $l$ vanishes. There are a bounded number of $l$ meeting any one $Q_j$ since $R=64h$.

In the divergence in frame $j$ the incoming errors are supported on tile seams. For one oriented interface of two tiles in $Q_j$ and one such $l$, their coefficient is the same matrix
$$
             O_j(x)O_l(x)^* - O_j(y)O_l(y)^*
$$
on the entire interface, since the relative frames are constant on each tile. Its fourth norm is $O(h/\sqrt\beta)$ by (6) applied to the two center holonomies as in HG140 §3. Use the common extensions of the frames wherever a stencil touches the patch. For any deterministic scalar weights $c$ on this seam, containing $O(h^2)$ edges,
$$
    \left\|\sum_e c_e (g_l)_e\right\|_4
       \le C_*\big(\|T_l^* c\|_2+h^{-1}\|T_l^* c\|_1\big)
       \le C_* L\|c\|_2 .                                           \tag{9}
$$
The first inequality uses (2) with the actual $O_l$ paths. The second uses the row and column bounds, and $\|c\|_1\le C_*h\|c\|_2$. Scalar components suffice after moving each matrix entry outside the sum. Now pair with $\eta_j(y)\phi^\alpha(y)$ in each component. Hölder against the common matrix costs $C_* h^2/\beta$ in the squared estimate. Summing (9) squared over $\alpha$ by (7) costs $O(L^2 h^2 hL)$ on one interface. There are boundedly many interfaces and frames for this patch, so the total expected squared cost per patch is at most $C_* h^5 L^3/\beta$. No independence of the matrix and the faces was used. Taking absolute values inside the interface sum would lose this saving.

## 4. Assemble the bound

Keep the transverse, cut and overlap terms in the proof of HG140 (6), whose combined squared bound at $E=1$ is $C_* hL\|u\|^2$. Use §3 in place of the absolute divergence and chart estimates. With $O(V/h^3)$ patches, their combined expected squared cost is $O(V(h^2 L^3/\beta+h^{-18}))$.

For the affine faces, (6) improves HG140 (9) to $C_* a b/\sqrt\beta+O(h^{-18})$. In the unequal case the short factors in its difference estimate now have fourth norm $O(b)$, the long factors $O(a)$, and the center deviation $O(a/\sqrt\beta)$. In the equal case use fourth moments directly. The excluded angles still have exponential tails from the elementary filling. Thus the last sum in HG140 §6 is bounded by
$$
 C_*V\left(\frac{L^2}{\beta}\sum_{a,b\ {\rm dyadic},\ b\le a\le h}
                     (L+R/a)ab+h^{-15}\right)
 \le C_*V(h^2 L^3/\beta+h^{-15}).
$$
All the other estimates of HG140 through the entropy computation apply with $\beta\ge h^6$. In particular the unweighted first bound of HG140 (4) reads $E_Q\|u\|^2\le C_*V(L^2/h^4+h^2 L^3/\beta)$. Multiplying by $hL$ and adding the preceding smaller errors gives (1) after the projection and entropy steps. The projection is still on the same full amplitude. No conditional product or moment estimate has been transferred separately to a projected posterior.

## 5. Limits and tests

The asymptotics in HG140 §8 for the gapped, Bose and hidden binary controls still apply. The first allowance in (1) alone admits the massless gas at GA30.5, even on the coupling range of the result. No sample count is divided out by (8). It is a deterministic sum over directions, and all conditioning in §3 is within the same history before taking conditional means. The score estimate (4) and the later second moments of the divergence in (9) use different integrations. Dropping the Hessian curl, summing over all scalar absolute values on a seam, or conditioning the microscopic product on a shared omitted variable can lose the gain.

The primary method contacts and searches are recorded in HG140 §9. [Finite controls](tensor-extra140t.py) test divergence, the frozen plaquette Hessian in one subgroup, loss of conditional independence and the powers in the estimates. They do not certify an analytic inequality, a uniform spectral lower edge, or the physical heat input. Keep the total projected smallness at the crossing as the objective. Even a strictly better algebraic range would leave the needed attenuation of the information in the last period-scale cells open.

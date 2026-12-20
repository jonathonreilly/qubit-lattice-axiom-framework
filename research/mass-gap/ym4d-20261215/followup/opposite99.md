# OC99. The contribution above a growing precision at the true crossing

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof, independent review open. Input 9cdad9bb1. Pure Wilson estimates, no framework premises.

Use the ordinary isotropic four-dimensional SU(2) Wilson theory at full coupling $t=\beta$ in [CG98 (1)](comparison98.md). Let $s$ be the even spatial side, $V_s=s^3$, $B=2d\ge6$, $D_B=2\log Z_{s,B}-\log Z_{s,2B}$ and
$$
 I_u=\int_0^u E_{q_w}C_w\,dw,\quad 0\le u\le\beta .
$$
In particular $I_\beta=D_B$. The field law $q_w$ has the square root of the **two**-corridor partition in its density. Write $J=\log(2\beta)$ and $\eta=J^{5/2}/\sqrt\beta$. Then for $\beta,B\to\infty$ with $B^4\eta\to0$, taking space first, for any $u\le\beta$ with $\beta/u=o(B)$,
$$
 \boxed{\quad
 \lim_s\frac{B^3}{V_s}(D_B-I_u)=o(1),\qquad
 \lim_s\frac{B^3}{V_s}I_u=\pi^2/8+o(1).
 \quad}                                                            \tag{1}
$$
Thus the integral on **every fixed interior fraction** of $[0,\beta]$, and even from $\beta/\sqrt B$ all the way to $\beta$, is lower order there. The whole leading cost already occurs at precisions $o(\beta)$ in this window. [EH98 (1)](entropy98.md) alone gives subextensive cost up to such precisions, which is compatible with this result. No extrapolation in $B$ at fixed $\beta$ is used.

## 1. A finite inequality without any Gaussian field approximation

Work on **one ordinary period-$B$ circle**. At the seam between rows zero and one retain its temporal links to view both rows in the frame of row zero. Denote the resulting sum of spatial links in ambient quaternions by $A$. Let $G_w=wA+W_w$ with independent standard Brownian noise in $12V_s$ dimensions. Write $G=G_\beta$, $U=G_u$, and take $R$ to be both raw spatial rows at $d,d+1$. Let $Z$ be the analogous terminal Gaussian reading of the seam between these two rows, with separate noise. Write $\mathsf I$ for Shannon information. We have at every such finite geometry
$$
          0\le D_B-I_u\le 2\mathsf I(G;Z\mid U)
                        \le 2\mathsf I(\mathcal L;R\mid U),           \tag{2}
$$
where $\mathcal L$ contains the two starting rows and their joining temporal links. For the last inequality first use $\mathsf I(G;Z\mid U)\le\mathsf I(G;R\mid U)$ since the opposite time links can be resampled from their adjacent rows. Then use independence of the starting Brownian noise from the whole history. In particular a further enlargement after these two steps is allowed.

Here is the square-root step. Use $b$ for the spatial half weight, $T=T_\beta$, $K=T^{B-1}$ and $\gamma_w$ for the centered normal of covariance $wI$. In the notation of CG98 write
$$
  L_g(x)=b(x)e^{-\beta(3V_s)} E_{\rm gauge}\exp(g\cdot X),\qquad
  S_{\beta,g}=|L_g\rangle\langle L_g|,\qquad
  T=\int S_{\beta,g}\,d\gamma_\beta(g).
$$
The gauge average on each end acts on the row by Haar vertex gauges. Equivalently the relative gauge is the seam time transport, with one independent common gauge. The latter is absorbed by invariance at the initial row when taking the joint law of the two readings. Indeed the two seams have disjoint end rows and the other kernels are separately invariant at their ends. Completing the Gaussian square gives $S_{u,h}=\int S_{\beta,g}\,\gamma_{\beta-u}(dg-h)$, with $S_{u,h}$ as in CG98 at $t=\beta$.

Set $v_z=T^{d-1}L_z$. Then $K=\int |v_z\rangle\langle v_z|\,d\gamma_\beta(z)$. Put $k_g(z)=\langle v_z,L_g\rangle>0$. The ordinary joint density of $G,Z$ against the product of terminal Gaussian references is $k_g(z)^2/Z_{s,B}$ by the two half circles. This is also seen by inserting the two Gaussian likelihoods at the seams, which cancel their original temporal interactions at terminal precision. Given $G$, $U$ follows the ordinary Brownian bridge from zero to $G$, independently of $Z$.

Let $f_g=k_g/\|k_g\|_2$ on $L^2(\gamma_\beta)$ and $\rho_h=E[|f_G\rangle\langle f_G|\mid U=h]$ under this **one-circle** law. Write $Y_u$ for the integral of $\|K^{1/2}S_{u,h}K^{1/2}\|_{HS}$ against $\gamma_u$. Replacing $K^{1/2}$ by the above integral factorization preserves both trace and squared Hilbert–Schmidt norm by cyclicity. The resulting kernel on $z,z'$ is $\int k_g(z)k_g(z')\,\gamma_{\beta-u}(dg-h)$. Its trace divided by $Z_{s,B}$ is the density of $U$ against $\gamma_u$, and division by its trace gives $\rho_h$. Therefore
$$
     e^{-(D_B-I_u)/2}=\frac{Y_u}{Z_{s,B}}
                         =E_U\sqrt{\operatorname{Tr}\rho_U^2}.       \tag{3}
$$
This uses $I_u=2\log(Y_u/Y_0)$ and $Y_\beta=Z_{s,B}$ exactly. Ordinary sampling on the right is accompanied by the purity factor.

Given $U=h$ let $p_h=E[f_G^2\mid h]$ be the conditional density of $Z$. For two conditionally independent draws $G,G'$,
$$
 \sqrt{\operatorname{Tr}\rho_h^2}
 \ \ge\ E[\langle f_G,f_{G'}\rangle\mid h]
 =\|E[f_G\mid h]\|_2^2
 \ \ge\ (E[\langle f_G,\sqrt{p_h}\rangle\mid h])^2
 \ \ge\ \exp\{-\mathsf I(G;Z\mid U=h)\}.
$$
The first inequality is root mean square, the next Cauchy and the last Jensen on the log likelihood under $f_G^2$, then on the labels. Jensen in (3) proves (2). There is no reverse comparison for arbitrary label experiments in this argument.

For use of a subsequence below, $I_u/V_s$ has a spatial limit at fixed inputs. Indeed $Y_u$ is the integral of the square root of a positive $2B$-circle partition with two seam factors as in CG98, including their independent vertex gauges and the common field $h$. Remove spatial faces across tiles of side $l$, all mixed faces on crossing spatial links, and the corresponding seam factors on just those links. Include also all links and incident faces of the incomplete fringe as deletions. At fixed $B,\beta$ the pointwise ratio lies between $\exp[\pm C_{B,\beta}\sum_{e\ {\rm deleted}}(1+|h_e|)]$ with the sum on deleted spatial links after increasing the constant for incident faces. The fields of deleted links are then absent and integrate independently against $\gamma_u$, with finite log cost of either sign per link. The rest factors over tiles, also after the square root. The cost per site is $O_{B,\beta}(1/l+l/s)$. This proves the limit as in TP65 §1. The same applies at zero and full precision.

## 2. Conditional propagation across the unobserved arc

Use [BS99](bisection99.md) at $4L\mid s$, writing $V=L^3$ for tile volume, $N=L-1$, $\lambda=\sqrt\beta$. Add the unweighted row frame variables back to the spatial section. Rooted frame changes are product Haar under the unweighted measure by the conditional half-product construction of BS99. Equivalently use invariance under arbitrary independent rooted vertex gauges and equivariance of that section. The action expressed in the section does not depend on the removed frames when all other links are translated. Thus restoring these same independent variables under both $P,Q$ costs zero divergence. In particular $R$ has an invertible representation under $P$ by its two sets of frames, transverse coordinates $q$ and crossing links. Use that representation, with unconstrained Euclidean coordinates under $Q$.

Let $H$ be the whole list of temporal root links. Take $\mathcal L$ to consist of rows zero and one in section coordinates including the frames and crossing links, together with $v_0$ and $H$. These recover the joining temporal links at every vertex. As for $R$, under $Q$ condition on the Euclidean variables themselves before mapping any of them to the group. Under $Q$ given these inputs the remote frames and crossing spatial links are independent Haar, and each transverse mode of $R$ has the Gaussian bridge law on the arc from row one through row $B=0$ of length $n=B-1$. Indeed integrating each other $v_t$ leaves the mode energy of WP99 §1, and keeping $v_0$ fixed affects only the other edge with both ends given. Rotate this arc by $H$ to make its steps ordinary. The means at positions $d-1,d$ on the arc with rotated endpoints $x,y$ are
$$
     m_i=\frac{\sinh((n-i)\omega)x+\sinh(i\omega)y}{\sinh(n\omega)}
                   \qquad (i=d-1,d).
$$
For their joint covariance $\Sigma$ and endpoint errors $\delta x,\delta y$ one has
$$
  \|\delta m\|_{\Sigma^{-1}}^2
       \le w(\omega)(|\delta x|^2+|\delta y|^2),\qquad
       w(\omega)=C B^{-1}e^{-cB\omega}.                            \tag{4}
$$
Here and below positive $c,C$ can change. To prove (4), the two coefficients are $O(e^{-cB\omega})$ by the sinh formula. Their successive differences are $O((B^{-1}+\omega)e^{-cB\omega})$, by the mean value theorem, splitting at $B\omega=1$. The precision cost is the minimum of the Dirichlet quadratic form $\sum |\Delta f|^2+\mu\sum|f|^2$ with these two prescribed values and zero boundaries, by Gaussian elimination. Extend linearly to zero on each side, leaving the central edge unchanged. Since $\mu=4\sinh^2(\omega/2)\le C\omega^2$ on the bounded lattice band, this costs $C(B^{-1}+B\omega^2)e^{-cB\omega}$ times the input squares. Decrease $c$. This proof keeps the stiff difference between the two central rows. By the transverse mode count of TP65 §2, including all tiles and colours,
$$
                  \sum_j w_j\le C V_s/B^4,\qquad \max_j w_j\le C/B, \tag{5}
$$
where $w_j=w(\omega_j)$. Indeed the number with $B\omega_j\le l$ in a tile is at most $C (Ll/B)^3$ by counting lattice points off zero, including the empty range.

For the conditional prediction we may supply $H$ at a cost
$$
              \mathsf I(R;H\mid U)\le C V_s B J/L^3 .               \tag{6}
$$
To see this, first take the information of $H$ with **all other section variables**, which include the representation of $R$. The density given those variables has log oscillation at most a constant on a product of balls of radius $c/(\beta V)$ about a maximizing point **per root variable varied**, since each affects at most $CV$ faces with bounded derivative of the half trace. Consequently the maximum log density against product Haar is at most $C J$ times the number of roots by the ball mass. Then add $U$ given these other variables. Quantize each root to that same radius with $O(J)$ nats per root by a covering of the unit sphere. At fixed other data each affected link of $A$ changes by $O(1/(\beta V))$, including links joining different tiles. Comparing Gaussian means at that accuracy costs at most $C u V/(\beta V)^2$ per changed root by bounded incidence, with $u\le\beta$. The chain rule proves (6).

## 3. Estimating the endpoints from the actual noisy sum

Take $0<u\le\beta$, $\tau=\beta/u$, $K_0=J+\sqrt\tau$. Partition each tile into cells of side at most $m$ with at most $C V/m^3$ cells, $1\le m\le L$. Give a finite message $M$ of at most $C V_s J/m^3$ nats consisting of the row-zero vertex frame at one corner of each cell rounded to chord $\lambda^{-1}$. No other fine frames are supplied. From $(U,M)$ we construct a transverse estimate $\widehat q$ of both $q_0$ and $O_0 q_1$ in the same tile frames. It satisfies
$$
 \widehat q=(q_0+O_0 q_1)/2+\Pi\zeta+\Pi E,\qquad
 E_P\|E\|^2\le C V_s\frac{J^4+NJ^2+m^4K_0^4}{\beta}.               \tag{7}
$$
Here $\zeta$ is a spatial list of independent normal triples of covariance $(\tau/4)I$, independent of the history. The expectation includes the measurement noise. The error may depend on both.

Use the raw noisy field $D_e=U_e/(2u)$, of mean $A_e/2$. In the true starting frames an internal mean at $e=xy$ is
$$
         \tfrac12[g(a)+g(v_x)g(b)g(-v_y)],
 \quad a=a_{0,e},\quad b=O_0 a_{1,e},\quad v=v_0 ,
$$
where $g(z)=\exp(z/\lambda)$. Indeed the temporal link takes the form $g(v_x)h_0$. The rotated ambient noise remains independent isotropic. Write $D_e^0$ for $D_e$ in these frames. By BS99 (1) and telescoping,
$$
 \|D_e^0-1\|_4\le C K_0/\lambda,\qquad
 \lambda\operatorname{Im}D_e^0=(a+b+v_x-v_y)/2+\zeta_e+E'_e,
 \qquad E|E'_e|^2\le C(J^4+NJ^2)/\beta .
$$
For the last bound the second product equals one at $b=v_y-v_x=0$. Its error from linearization before scaling is at most $C T(T+|v_x|)/\beta$ with $T=|b|+|v_y-v_x|$, by the derivative argument of WP99 (5), using the Lipschitz bound above the Taylor range. The noise is added in ambient space before any normalization.

Starting at the rounded corner frame in each cell, transport the frame to each site by inverse normalized readings $D_e/|D_e|$ on a fixed coordinate path from the corner, using the appropriate inverses according to orientation. A zero reading has probability zero. Write the estimated frame as $f_x k_x$ with $f_x$ the true one. Since normalization costs at most twice the distance from a unit vector, product telescoping gives $\|k_x-1\|_4\le C m K_0/\lambda$. This bound requires no independence along paths. Use **unnormalized** readings to compute the scaled imaginary parts in these estimated frames and project by $\Pi$. Indeed
$$
 k_x^{-1}D_e^0 k_y
   = D_e^0+(k_x^{-1}-1)+(k_y-1)+\text{remainder}.
$$
The remainder is bounded by $|k_x-1||k_y-1|+|D_e^0-1|(|k_x-1|+|k_y-1|)$ by grouping the term with $D_e^0-1$ first. The added imaginary linear part is an exact gradient even between cells. Projection also kills $v_x-v_y$. Cauchy on fourth moments proves (7). The calculation only uses the unknown frames to analyze the estimator.

## 4. Cost with the true posterior and the conclusion

Augment $P,Q$ by the same Gaussian measurement kernel and the frame message, using exponentiation also outside the chart under $Q$. Their divergence stays $D=D(P\Vert Q)$ of WP99. Let $Q_*$ be the reference law of $R$ given $\mathcal L$ and $U,M$. It is exactly the bridge of §2 since only starting data enter the new observations. Use as trial prediction given $H,U,M$ the same law replacing $q_0,O_0q_1$ by $\widehat q$ and rotating the endpoints appropriately. The error in its means is denoted $\Delta m$. By the information chain rule, (6), and comparison to this trial law,
$$
 \mathsf I(\mathcal L;R\mid U)
 \le C V_s(BJ/L^3+J/m^3)+2D+E_P\|\Delta m\|_{\Sigma^{-1}}^2.       \tag{8}
$$
In detail, first disclose $H,M$, then bound the remaining information by the mean conditional divergence to the trial. Given the inputs, the divergence to $Q_*$ averages at most $D$. The log ratio between $Q_*$ and the trial adds half the squared mean error and a centered linear Gaussian test of that variance under $Q_*$. Its changed mean costs at most the conditional divergence plus half that variance by testing its exponential. This gives (8) with the full pair covariance.

In (4) the errors are bounded by the half difference of the starting transverse rows, the normal term and the error of (7). The rotated arc endpoints can use different rotations but these do not affect the squared costs. The normal term costs $C\tau V_s/B^4$ by (5). Under $Q$ given roots the difference $q_0-O_0q_1$ has covariance at most identity since it is the transverse projection of the linear mixed faces. Therefore under $P$
$$
            E_P\sum_j w_j |(q_0-O_0q_1)_j|^2
                        \le C(V_s/B^4+D/B).
$$
Indeed test the quadratic exponential at parameter $cB$ using (5). The conditional Gaussian log moment is bounded by $CB\sum_j w_j$ by diagonalizing its weighted covariance with operator norm $\le C/B$, uniformly in roots. Use (7) and the maximum in (5) for the last term. Combining (2), (8) and [WP99 (3)](winding99.md) yields, for $B\le\beta^3$ and large $\beta$,
$$
 \boxed{\quad
 \lim_s\frac{D_B-I_u}{V_s}\le C\left[
 B\eta+\frac{BJ}{L^3}+\frac{J}{m^3}+\frac{1+\tau}{B^4}
       +\frac{J^4+NJ^2+m^4(J+\sqrt\tau)^4}{\beta B}\right].
 \quad}                                                            \tag{9}
$$
The left is independent of the tiling. In the window of (1) take $m=\lceil BJ\rceil\le L$. Multiplying (9) by $B^3$, the message costs $O(J^{-2})$, the normal and clean differences cost $O((1+\tau)/B)$, and the last message-dependent error is at most $C(B^6 J^8+B^8 J^4)/\beta=o(1)$ since $B^4 J^{5/2}/\sqrt\beta\to0$. All other terms vanish directly. Now use WP99 (2). This proves (1).

**What the bounds leave.** The square-root tilt and all representation sectors are retained. At fixed positive $\beta$ the finite inequality (2) still applies, but the term $B\eta$ in (9) prevents using this proof to obtain long-time decay. Even in (1) the price accumulated up to $u$ has the full massless coefficient. A small integral on interior fractions alone cannot establish the requested physical rate. No continuum construction or vacuum conclusion is asserted.

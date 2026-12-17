# PC39. Path changes in an arbitrary four-dimensional packet

17 December 2026 UTC. Working derivation by heat39 and lead39, OpenAI GPT-6.3 Astra at max. Assumes the local Wilson inputs named below at 239235d84ea72116be673e16e4f6d0704bd00ea0. No matched limit or independent verification.

Use ordinary isotropic Wilson SU(2) at $m^{1.499}\le\lambda=\sqrt\beta\le m^{10}$, $m\to\infty$, on even tori whose shortest period divided by $m$ tends to infinity, or take the Perron limit in time at each fixed spatial cutoff first. Use product probability Haar weighted proportionally to $e^{-\lambda^2 H_W}$, where $H_W=\sum_x(1-\operatorname{Re} U_x)$ is summed over all positive plaquettes and $\operatorname{Re}$ denotes the half-trace. For each positive face $x$ write $F^P_x=\lambda\operatorname{Ad}_{P_x}\operatorname{Im}U_x$. Take deterministic paths $P_x,Q_x$ from one common root to the face bases in a common embedded box of side $O(m)$, each with $O(\log m)$ signed straight runs. Take real deterministic weights $|w_x|\le C m^{-2}$ in that box. Then in the ordinary normalized law
$$
 \Big\|\sum_x w_x(F^P_x-F^Q_x)\Big\|_2=o(1),\qquad
 \Big\|\sum_x w_xF^P_x\Big\|_2\le C_0\|w\|_{\ell^2}+o(1).               \tag{1}
$$
$C_0$ is absolute. The errors may depend on the fixed geometry and weight constants. The first bound also holds with error $o(m^{-1/2})$ on a single coordinate row (fixed value of one coordinate). This distinction matters when summing rows.

## Removing rotations

Suppress fixed powers of $\log m$ by $\lesssim$. A loop of the stated complexity has chord norm $\lesssim b=m^{.88}/\lambda$ through order $J=\lceil\log m\rceil$ and any fixed multiple. Indeed sort the runs by axis without merging, at most $O(\log^2 m)$ conjugated rectangles. Subdivide at dyadic $v\asymp m^{.748}$ using [CT34 §6](collar34.md) with $v^2\le\lambda$. A rectangle of longer side $s\le Cm$ costs, after scaling by $\lambda$, at most
$$
 C_{\log}g(s),\qquad g(s)=\sqrt s+s^2 m^{-1.12}\le C' s^{.88}.          \tag{2}
$$
Keep inside the original coordinate ranges by moving all runs of the first axis to the front in their original order, then those of the second, and so on. Every intermediate vertex uses an original partial sum in each coordinate.

Work in unit color $e$. Use the centered singleton trees $T^x$ at dyadic $u\asymp m^{.72}$ and [DA33.9](divergence33.md). Put
$$
 c_{x\alpha}=e\cdot(\operatorname{Ad}_{P_x(T^x_x)^{-1}}-
                 \operatorname{Ad}_{Q_x(T^x_x)^{-1}})e_\alpha,
 \qquad a_y=\sum_{x,\alpha}w_x c_{x\alpha} h_x(y)
                         \operatorname{Ad}_{(T^x_y)^{-1}}e_\alpha .
$$
Here $h_x$ is the scalar cutoff Green potential $\chi_u d^*\Delta^{-1}\delta_x$, bounded by $C K_u(y-x)$ with $K_u(z)=(1+|z|)^{-3}1_{|z|\le Cu}$. At link $y$ write $d^x_{\alpha,y}=h_x(y)\operatorname{Ad}_{(T^x_y)^{-1}}e_\alpha$, $D^x_\alpha$ for its invariant derivative, $A^x_\alpha=e_\alpha\cdot F_x^{T^x}-\lambda D^x_\alpha H_W$, and $\delta a=\lambda^{-1}\sum_j X_j^*a_j$ with $X_j U_e=\xi_j U_e$ on its own link in its specified color and adjoint in the Wilson law. Haar divergence of $D^x_\alpha$ is zero by the tree construction. The desired component is
$$
 \delta a+\sum_{x,\alpha}w_x(c_{x\alpha} A^x_\alpha+
                                     \lambda^{-1}D^x_\alpha c_{x\alpha}).               \tag{3}
$$
By the proof of CT34 §6 at reduced parameter $u^2\le\lambda$, with the actual coupling in the fields, $\|A^x_\alpha\|_2\lesssim u^{-2}$ and $\|A^x_\alpha\|_4\lesssim u^{-3/2}$. Interpolate to $2J/(J-2)$, pairing with $\|c_{x\alpha}\|_J\lesssim b$. Also $\|D^x_\alpha c_{x\alpha}\|_2\lesssim b$. Indeed differentiating the inner path leaves its own color fixed. At each outer insertion compare the transported inner color with that at the endpoint, using a loop of the stated complexity. The aligned contribution acts by a bracket of a vector with itself and vanishes. This works on reversed links by using the prefix through the reversed step. Along each run $K_u$ sums to a constant. The last sum thus costs $\lesssim \|w\|_1 b(u^{-2}+\lambda^{-1})$, at most $O_{\log}(m^{-.059})$ and smaller by $m^{-1}$ on a row.

Set $M=\|K_u*|w|\|_2$. Then $M\lesssim u$ by Young. On a row $M\lesssim1$ by the three-dimensional logarithmic kernel sum, sup bound $O_{\log}(m^{-2})$ and support size $O(m^4)$. Consequently
$$
 \|a\|_{L^4(\ell^2)}\lesssim bM,\qquad
 \lambda^{-1}\|\nabla a\|_{L^2(\mathrm{HS})}\lesssim \sqrt m M/\lambda .
$$
For the latter differentiate the paths before summing, counting $O(m\log m)$ steps with logarithmic edge multiplicity. On a row DA33.2 now costs $O_{\log}(m^{-.619})$ in norm.

For the full box $bM$ can grow. Keep the frozen Hessian in [H37 (8)](heat37.md). As there, the face quadratic form equals the squared oriented sum of the four inserted generators transported to the face base, up to an error bounded by the face chord times a constant times their squared lengths. This follows by replacing the final face product by identity in the two insertions. The summed expected error costs $\lesssim b^2 M^2/\lambda$ by [H17.3](heat17.md). Rotate each tail into any one dyadic frame $G$ covering the enlarged support, and freeze the vector field to
$$
 a^0_y=\sum_x w_x h_x(y)
  (\operatorname{Ad}_{G_xP_x^{-1}}-\operatorname{Ad}_{G_xQ_x^{-1}})e .
$$
Here $G$ starts at its own common root. Replacing the inner transport from $x$ to $y$ by that of $G$ and dropping the remaining short face transports costs $\lesssim b^2M$ in $L^2(\ell^2)$ by two fourth moments, one for $c$, one for the rotation error. The ordinary curl of $a^0$ costs $\lesssim b$ in that norm by Young, since $|d h_x(y)|\le C(1+|y-x|)^{-4}$ on the enlarged support. The reversed gradient and one-link bracket in H37 (8) cost $\lesssim m M^2/\lambda^2$ together by Cauchy. Thus
$$
 \|\delta a\|_2\lesssim b+b^2M+bM/\sqrt\lambda+\sqrt m M/\lambda=o(1).
$$

## Time-odd rows

Read each orientation along its first axis, with an open temporal segment covering the box and root. Replace its paths by the average of a time trunk and coordinate-ordered lower spatial path, and the upper version returning one step to the tail. This costs $o(1)$ by the first bound. In temporal gauge these are exactly the rows in [AN34 §3](scalar34.md), up to orientation sign. A common root anywhere on the trunk changes the squared norm by no rotation cost. The difference in AN34 (5) on each row costs $O_{\log}(m^{-.619})$ by the row bound. Hence the row second norm is at most an absolute constant times its coefficient norm plus this error. AN34 (7) sums the **squares** of these bounds at absolute cost three, as the segment is shorter than half a period. Minkowski on the list of rows and summing six orientations prove (1).

All changes concern deterministic path choices. A random choice optimized against observed fields need not have the derivative bound. The estimate is compatible with a massless Gaussian and does not contract a physical transfer by itself. See the [joint diagnostic](heat39.py) and [log](HEAT39.txt) for a power check and an exact periodic chain where replacing the odd rows by even ones loses the factor three.

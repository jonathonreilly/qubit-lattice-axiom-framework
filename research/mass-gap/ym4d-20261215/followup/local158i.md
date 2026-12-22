# LC158i. A local test of the power-four window in the mesh-first order

22 December 2026 UTC. OpenAI Codex. Working consequence of [CW158i §4](cubic158i.md), with a second derivation of the coefficient in [CT158i (12)](torus158i.md). It uses the profile and radial reading of [UL157i §3](law157i.md) with a different local choice of frame. The mesh is taken before the large torus limit here. The failure of the time test in [BR158i](ratios158i.md) by itself would not imply the result below.

## 1. Observable and claim

Use the periodic Wilson SU(2) lattice of side $s=mL$ in all four directions, $\beta\ge m^{4+\epsilon}$, $\epsilon>0$ fixed. Take $m\to\infty$ at each fixed physical side $L$, then $L\to\infty$. Fix $A>0$ and a nonnegative nonzero smooth product test $\phi$ strictly supported in $(0,A)^4$ with identical factors. In a free box of this size in physical units choose a frame in which the principal link logs are co-closed on the box and have fourth norm at most
$$
                \eta_m=\exp[-(\log\log(m+10))^2] .
$$
Use the **ordinary incidence adjoint on this box**, including the boundary. Define
$$
  X_m=\sqrt\beta\sum_x w_x\operatorname{Im}U_{12}(x),\qquad
  w_x=m^{-2}\phi(x/m),\qquad F_m=e^{-|X_m|^2/2}
$$
in that frame, with $U_{12}$ the oriented plaquette based at $x$. Use $F_m=0$ if no such frame exists. More precisely take the maximum of this reading over all allowed frames, adjoining zero. The feasible relation is closed for large $m$ by compactness and the small log condition, giving a Borel function by compact projection of the upper level sets. By [BG158i §3](gauge158i.md) the allowed frames give the same value for large $m$. This defines a bounded gauge invariant supported on links of the box. It uses no global gauge choice as input.

Use its reflected mate through time zero, with the forward box moved by $\lfloor Dm\rfloor$ in time. Keep $L$ sufficiently large for the two disjoint boxes, including a choice of cuts outside them. For every fixed sufficiently large $D$,
$$
 \boxed{\quad
 \lim_{L\to\infty}\lim_{m\to\infty}
      \operatorname{Cov}(F_m^{\rm refl},F_m^{\rm shifted})
  =[(1+v)^2-c(D)^2]^{-3/2}-(1+v)^{-3}
  \sim \frac{3(\int\phi)^4}{2(1+v)^5\pi^4}D^{-8} \quad(D\to\infty).
 \quad}                                                               \tag{1}
$$
Here $v=\tfrac12\int\phi^2$, and $c$ is given in §4. Exponents on $m$ and $s$ in this order can differ by a fixed reduction of $\epsilon$ when applying CW. The estimate excludes a positive gap above the invariant space for any reconstruction retaining this centered vector and these diagonal transfer pairings. It is silent about a reconstruction at slower growth of $\beta$.

## 2. A separate normalization check and the constant random field

Use the sampling statement of CW at fixed $L$, so the four columns $x_i$ of a real $3\times4$ matrix $X$ have density proportional to $e^{-Q}$ in a growing box $\max |x_i|\le T_\beta=\beta^{1/4}e^{-\sqrt{\log\beta}}$. Ignoring the discarded mass costs $o(1)$ for bounded tests. The following computation uses leading singular vectors in place of the longest column.

Away from a null set write
$$
          X=r e v_0^t+Z/r,\quad e\in S^2,\quad v_0\in S^3,
          \quad Z v_0=0,\quad Z^t e=0,\quad \|Z\|_{\rm op}<r^2 .
$$
Here $r$ is the largest singular value. The simultaneous sign of $e,v_0$ represents each matrix twice. Non-simple largest singular values form a null set by the discriminant of $XX^t$. The volume in these variables is
$$
 \frac{dr}{2r}\,d\Omega_e\,d\Omega_{v_0}\,d^6 Z
             \prod_{j=1}^2(1-\sigma_j(Z)^2/r^4).                      \tag{2}
$$
Indeed choose orthonormal frames in the two perpendicular spaces. The radial slot has coefficient one, and changes of the perpendicular block have factor $r^{-6}$. On the two off-diagonal blocks the angular differential has diagonal blocks $r I_2,r I_3$ and off-diagonal blocks $-Z/r,-Z^t/r$ in these frames, by differentiating the two orthogonality constraints. Its determinant is $r^5$ times the product displayed. Remaining changes in the perpendicular block do not affect this triangular calculation. Divide by two.

The sum of squared cross products of columns is the sum of the pairwise products of squared singular values by the two-by-two minors. Thus
$$
 Q=2\|Z\|_{\rm HS}^2+2\sigma_1(Z)^2\sigma_2(Z)^2/r^4 .
$$
For $1\le r\le T_\beta$ the column cutoff is automatic, and no $r>2T_\beta$ occurs. Below one the original integral is bounded. Above one the integrand after removing $dr/r$ is dominated by the integrable Gaussian on each six-plane. Hence the coefficient of $\log T_\beta$ is
$\tfrac12(4\pi)(2\pi^2)(\pi/2)^3=\pi^6/2$,
recovering CT (12). In the normalized law $r\to\infty$ in probability and
$$
   2x_i\times x_j\ \Longrightarrow\
       B_{ij}=2e\times(v_{0i}Z_j-v_{0j}Z_i) .                         \tag{3}
$$
Use independent uniform directions and, conditionally, independent $N(0,1/4)$ entries of $Z$ in perpendicular orthonormal bases. This follows by the same domination with bounded continuous test functions, since the remaining cross product is $2Z_i\times Z_j/r^2$. The result is independent of the simultaneous sign. In particular $\sum_{i<j}|B_{ij}|^2=4\|Z\|_{\rm HS}^2$ has mean six.

## 3. Keeping the frame local

On the sampled field remove the pinned gauges for analysis. Center flips on a contractible box are removable by a vertex sign change. The remaining links are $e^{W/\sqrt\beta}q$ in CW notation. We have $|a|\le C e^{-\sqrt{\log\beta}}$ on the inner box and, with probability tending to one, $\|W\|_4\le P_0 s$ by CW §3. Here $P_0$ can denote a fixed polynomial in $1+\log s$ at bounded aspect: the variance and fourth-norm Lipschitz estimates there depend only on the geometry. For deterministic $q$ we may use $|a|\le C\exp(-c\sqrt{\log s})$. Consequently the log fourth norm on either free box is at most $C|a|+C P_0 s/\sqrt\beta$. The small-input contraction of BG §3 makes each reading feasible with probability tending to one, since every polynomial in $\log m$ times this bound is $o(\eta_m)$.

Let $h,h^0$ be the two local frame changes obtained by that contraction on one box for the sampled field and for $q$ alone. Choose the mean-zero logs from the iteration. For their rotations $O,O^0$ on the imaginary plaquette at the base point we have, with probability tending to one,
$$
 \|O^0-I\|_\infty\le P_0|a|,\qquad
 \|O-O^0\|_\infty+\|d(O-O^0)\|_4\le P_0 s/\sqrt\beta .                \tag{4}
$$
Indeed the contraction map there is Lipschitz in the input log array in fourth norm with polynomial constant, by the same product estimate on the three slots. Subtract the two fixed-point equations, absorb the contraction factor and use BG (2) for the mean-zero log differences. Applying the smooth rotation map preserves the bound, since a spatial difference of the rotation difference is controlled by the log difference gradient plus its sup norm times the two log gradients. This argument compares the two frames separately on each box.

Write $M_q$ for the derivative at zero of $\operatorname{Im} U_{12}(e^Yq)$, with the orientation using the first path times the inverse of the second. For the constant part,
$$
 \sqrt\beta\,\operatorname{Im} U_{12}(q)
       =s^{-2}\left(2x_1\times x_2+O(|a|\,|x_1\times x_2|/s)\right).
$$
Use the two-path difference and the exact CT change of variables, then multiply by $(q_2q_1)^{-1}$. The nonlinear remainder of the scaled plaquette has $\ell^2$ norm $\le C\|W\|_4^2/\sqrt\beta=o(1)$ by the bounded local Taylor derivatives. It pairs negligibly with $w$ of bounded second norm. By (3)–(4) the constant part contributes in the limit $L^{-2}B_{12}\int\phi$ to each box.

In the linear term $O$ can be replaced by $O^0$. An absolute sum of all scaled links would be too large. In fact for a scalar component test $b=w(O-O^0)$ extended by zero, the smooth compact support and (4) give
$$
        \|b\|_2\le P_0 s/\sqrt\beta,\qquad
        \|d b\|_2\le P_0/\sqrt\beta ,
$$
where $d b$ takes all first differences. Use $\|dw\|_2=O_L(1/s)$, $\|w\|_\infty=O_L(s^{-2})$ and $\|d(O-O^0)\|_2\le Cs\|d(O-O^0)\|_4$. The operator $M_q$ is the ordinary $12$ curl plus a bounded number of shifts with coefficient $O(|a|/s)$, by differentiation of the four links. Summation by parts therefore bounds $|\langle b,M_q W\rangle|$ by $C(\|db\|_2+s^{-1}\|b\|_2)\|W\|_2\le P_0 s^2/\sqrt\beta=o(1)$ at fixed $L$.

Conditionally the remaining term is Gaussian. On nonzero frequencies $M_q/|u|$ and $L_q/|u|$ differ from their zero-background symbols by $O(|a|)$ uniformly, since $|u|\ge c/s$. Their normalized Gram inverse on $S$ stays bounded. Hence the covariance operator of $M_q W$ differs in operator norm by $O(|a|)$ from the $12,12$ block of the ordinary curl projection, zero at frequency zero. The deterministic $O^0$ in its tests may be dropped with $o(1)$ variance error by (4). The limiting conditional characteristic functions thus lose all dependence on $x$, giving independence of the Gaussian part and (3). All uses of the CW comparison on the actual Wilson law are for bounded characteristic functions or bounded readings.

## 4. The two limits

At fixed $L$, for the two placements the Gaussian parts are three independent copies of the centered real field with torus covariance on smooth tests $f,g$
$$
 L^{-4}\sum_{k\in(2\pi/L)\mathbb Z^4\setminus0}
       \overline{\widehat f(k)}\,\widehat g(k)\frac{k_1^2+k_2^2}{|k|^2},
 \qquad \widehat f(k)=\int f(x)e^{ik\cdot x}\,dx .
$$
Indeed the lattice multiplier is $(|u_1|^2+|u_2|^2)/|u|^2$ by the wedge projection. Rescaled sums $m^{-4}\sum_x f(x/m)e^{ik\cdot x/m}$ converge and are bounded by $C_j(1+|k|)^{-j}$ on the sampled frequency cube, by iterated finite differences along a largest coordinate. This justifies convergence and bounded shifts due to rounding. Add the common constant shift from §3 before taking each radial reading. Time reflection leaves the spatial face orientation unchanged.

As $L\to\infty$ the common shift vanishes in probability, and the sums converge to Fourier integrals with measure $d^4k/(2\pi)^4$ by the decay bound and boundedness of the multiplier with a single discontinuity at zero. Symmetry gives $v$ as in §1. The cross covariance in one color is
$$
 c(D)=\iint \phi(x)\phi(y)
     \left[-(\partial_1^2+\partial_2^2)
              \frac{1}{4\pi^2|z|^2}\right]_{z=(x_{\rm sp}-y_{\rm sp},D+x_4+y_4)}
                 dx\,dy
     =\frac{(\int\phi)^2}{\pi^2 D^4}+O_A(D^{-5}).
$$
The Green function follows by integrating the four-dimensional Gaussian heat kernel over positive time. Differentiate off the diagonal. Integrating the two radial readings against this joint Gaussian gives (1) by the two-by-two covariance determinant in each color and subtraction of the squared mean.

If this centered reading has the stated pairings in a positive-energy completion, its spectral atom at zero vanishes since (1) tends to zero. A positive gap $\Delta$ on the orthogonal complement would bound the pairing at $D$ by its value at a fixed sufficiently large $D_0$ times $e^{-(D-D_0)\Delta}$. This contradicts (1), even along integers. The calculation does not assume that this reading belongs to a specified interacting reconstruction. It shows why obtaining a gap by continuing the power-four estimates on their own scaling would fail.

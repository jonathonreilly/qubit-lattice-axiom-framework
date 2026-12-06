# Repo search

**CITED.** FINISH row 1902, checkout `d940feb47`. The paths `library/`, `parts/` and `FINISH.md` are relative to the lane. The row-specific prior note is absent. I searched the pinned tree, including outside the lane, and ran bounded Git searches on `origin/main` (`8b11ae2bb`), `pr/10114` (`f76f6c649`), `pr/10133` (`89faef229`), `pr/10134` (`1e70c7211`) and `pr/10141` (`c73ad7b17`). The terms “tadpole ladder”, “gap-weak-ladder”, “depth-j Gaussian decrement”, the geometric factor after “100/243”, and “neutral” near “9-block” gave no hit on the five refs. The pinned-tree statement search found the FINISH entry and Fable’s design.

- On PRs 10114 and 10133, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/FLOW.md:310–325` factors the joint soft-pin saddle determinant by successive Schur complements. It identifies the sum of individually read coefficients subject to background regularity. I use the finite-dimensional argument with the hard constraint and its Haar disintegration.
- The same search for one-loop telescoping, coefficient preservation, constrained determinants and quartic tadpoles hit `UNIFORM_ONE_LOOP_COUPLING_ASTRA.md:535–547` in that directory. Its neutral Wilson coefficient in the negative-log convention is $-(N-1)(1-1/V_f)/4$ before the bulk limit. In the same directory, `RESIDUAL_FULL_COLOUR_ASTRA.md:158–163` cancels the complete neutral remainder at fixed depth. `REVIEW_UNIFORM_ONE_LOOP_COUPLING_ASTRA.md:263–270` keeps the neutral tadpole in the finite part. The four files have identical Git blobs on both refs. The present fibre fixes the iterated coarse field. On PR 10134, `parts/hard-core--independent.md:90,661` records a telescope on covariantly constant backgrounds with the constrained determinant. It gives no normalized quaternion-mean nine-block estimate.
- `library/prior/repo-search-2026-11-08.md:401–420` distinguishes flat-fibre comparison from transfer of the actual Hessian. `library/open-registry.md:162,372` assigns the account’s cumulative finite-part law and its transfer. The explicit ternary first increment is assigned here in `FINISH.md:1979`. Row 1860 fixes the path law, probes and recursion at `library/gap-weak-tool-astra62.md:25–53`. Row 1868 proves the one-step difference and the neutral enclosure at `library/gap-weak-gauss-astra62.md:93–108,280–325`. Fable states the composite proposal at `library/gap-weak-design-fable.md:106–116`. Carbon leaves stationary convergence open at `library/gap-band-carbon.md:369–382`. Its check accepts (4.4) and labels the entry-shift interpretation ARGUED at `library/gap-band-carbon-check-opus.md:452–455`.


The depth-one neutral decrement clears both edges of the requested window by more than $1/144$. Equation (8) gives the bulk interval. Equation (10) gives the corresponding SU(2) trace.

## Work plan

1. Check prior coverage and ownership. Read the goal, finish rules, design, source index and cited lines.
2. Fix the readout, block map and definition of depth. Test whether composition and the quartic increment follow for this block.
3. Test the neutral first increment with exact inequalities. Track finite volume and the bulk limit separately.
4. Give the charged finite formula and its target interval. Record the U(1), five-dimensional and K7 readings.
5. Check the evidence labels and update the ladder.

The outline and account are the supplied source export at `31a47c543775`. PROVED means a hand proof in this research note. The note is author-only and grants no scientific status.

**CITED, published comparison.** Sussman and Alpoge, with Claude and Codex, state RF10, the background-substitution condition and the Gaussian stage identity. The outline index is `library/sa-index/chunk-19.md:32–38,104–108` and `library/sa-index/obligations.md:121`. The account cites Bałaban’s bounded cumulative error, reserves the sign of each increment, and proves convergence given stationarity and offset hypotheses. These statements do not verify those hypotheses for row 1860. CA-I supplies the Bałaban quotation. The source comparison flags the different averages and gauges at `library/lit-balaban.md:155–162`. [Outline RF10–11a](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20348-L20390) · [Gaussian stages](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L21072-L21103) · [CA-I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L3898-L3932) · [CA-II](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L27108-L27118) · [CA-III](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L36809-L36860)

## Composition on the regular identity branch

**PROVED by hand.** Write $M_J=M\circ\cdots\circ M$, $N=3^J$, and $V_f=N^dV_c$. In one stage $M$, choose a uniform centred ternary offset, walk to it in uniform coordinate order, take three straight steps and return along the translated reverse walk. Normalize the quaternion mean of these paths. Use unit quaternions for SU(2), unit complex numbers for U(1), and product Haar at both ends. Write $q=1-\Re U_P$ and $m=\dim G$ for the plaquette term and number of real colours. At finite volume let $A_J(v)$ be the bare constrained minimum and $G_J(v)$ its Gaussian negative logarithm relative to its flat value. Put $G_0=0$. Use compatible untwisted tori for the readout in row 1860, first volume to infinity at fixed nonzero $p$, then $p\to0$.

Here is the flat rank check for every fixed $J$. Taking a field supported on final cell faces, constant on each face with the assigned coarse link value, gives a right inverse to the linear constraint. At each ternary step its pushforward is the same face field on the shorter lattice. Internal paths stay in one ternary cell and each crossing path crosses the face once. A closed fine one-form is a constant plus a periodic gradient. For each nonzero Fourier mode, vanishing curl makes its amplitude parallel to the lattice gradient symbol. The composite sends a constant to $N$ times that constant, and a gradient to the gradient of its root values. A closed form in the kernel is therefore a gradient with a potential zero on the final roots, after subtraction of a constant. Fix a spanning tree in each final cell. Tree fixing removes these gradients. The curl Gram form is strictly positive on the remaining fibre, of dimension $dV_f-dV_c-(V_f-V_c)=(d-1)(V_f-V_c)$ per colour. The same argument holds in each real Bloch fibre. At nonzero quasi-momentum every closed mode is exact and the root potential must vanish. At zero quasi-momentum the constant modes are fixed as above. This proves invertibility of the flat bordered matrix after tree fixing. Its entries are finite Laurent polynomials. Compactness gives a uniform inverse for fixed $J$ and an analytic inverse on a neighbourhood of the real momentum torus. No estimate uniform in $J$ is used.

The implicit function theorem now gives a regular local minimum. To integrate in two stages take local coordinates $(x,u,v)$, where $x$ runs over the first fibre, $u$ over the second fibre and $v$ is the last retained field. Fix the internal gauge trees in stages, or complete the inner trees by a tree joining their roots. The gauge Haar integrations have constant mass. Haar disintegration in $(x,u,v)$ has the same density in either order by ordinary change of variables. At fixed $v$, eliminating $x$ gives the form $H_{uu}-H_{ux}H_{xx}^{-1}H_{xu}$, by differentiating stationarity in $x$. Its determinant times $\det H_{xx}$ equals the joint form determinant. All densities are evaluated at the same joint minimum. Equivalently one can do this calculation before quotienting in product Haar coordinates and cancel the root gauge volumes. It gives, with flat constants subtracted,
$$
G_{j+1}(v)=G_j(u_*(v))+G_{\mathrm{shell}}(v).
$$
Here the shell uses the full preceding classical minimum. In row 1860 the decrement is the parent readout minus the child readout of these **full** Gaussian functions. It equals $B_{j+1}-B_j$ with $B_J=-\mathcal B(G_J)$. This definition retains the pullback even if the two parent readouts are taken in different lattice units. A bare factor $y>0$ leaves each minimum fixed. It multiplies the physical Hessian on the joint fibre by $y$. The resulting $m(d-1)(V_f-V_c)\log y/2$ is constant in $v$ and drops out. The conclusion concerns the Gaussian term of the design. The exact interacting decrement has two further terms in row 1860.

**PROVED by hand, the two limits at fixed depth.** In the divergence-free representative the flat fine lift of the wave $v_j=z^j$, $z=e^{ip}$, has a single direction-2 component $w_i$ depending on $i=x_1$. A flat ternary stage has the straight mean plus a coarse gradient. The internal mean on this particular field is zero by reversal of the direction-2 offset. Iteration imposes the sum of the $N$ consecutive $w_i$ in cell $j$ equal to $v_j$. A direction-2 multiplier independent of $x_2$ kills the internal coarse gradient in the adjoint equation. The curl equation says that the backward minus forward slope is constant in each cell. Denote its outgoing slope by $e_j$. The interior slopes interpolate linearly from $e_{j-1}$ to $e_j$. Subtract adjacent cell sums. The weights for slopes at distance $t$ from the common boundary are $N-|t|$, $|t|<N$. Hence each neighbouring boundary slope gets weight $\sum_{t=1}^{N-1}t(N-t)/N=(N^2-1)/6$. This gives
$$
 e_j=\frac{(z-1)v_j}{N^2-(N^2-1)|z-1|^2/6},\qquad
 \lambda_{j,2}=N^{d-1}(e_{j-1}-e_j)/N.                         \tag{1}
$$
These slopes and the cell sums fix every $w_i$. The denominator is positive even at $p=\pi$. Every fine slope divided by $(z-1)v_j$ tends to $N^{-2}$. At a stage with mesh $n=3^u$ the image has slopes tending, in the same units, to $n^2/N^2$. Indeed the straight sum on an affine bond field sums $n$ links and the next cell is $n$ fine sites away. The centred internal average vanishes. All these statements hold for the paired sine and cosine probes. Conjugation fixing the Cartan axis and the symmetry reversing that axis give Cartan saddles odd in each real probe amplitude. Complex conjugation does the same on the circle. In these angles the second saddle and multiplier jets vanish.

At a fixed $N$ the two derivatives of the finite trace use finite path vertices and the bounded flat inverse above, with Fourier arguments $k$ and $k\pm p e_1$. Their normalized sums converge to integrals, independent of the rectangular exhaustion. The numerator per site is real, even and analytic near $p=0$ by (1) and compactness of the internal momentum torus. At $p=0$ the fine constant lift, with bond angle $t/N$ in direction 2, is flat on the cover. Gauging it to the identity translates the charged Bloch momenta and preserves their integral. In U(1) the curvature and relative path angles vanish there. The integrated numerator is zero at $p=0$. Division by $|z-1|^2$ therefore has a limit. This extends the fixed-depth Bloch argument of row 1868 to the composite. [One-step proof, lines 174–185](gap-weak-gauss-astra62.md#the-unrestricted-form-trace)

At each fixed depth the shell alone also represents the difference in four dimensions. In the intermediate lattice of a final ternary step, the three lifted amplitudes have sum $v_j$ and consecutive slopes $(z-1)v_j/9+O(p^2)$. Thus the value at site $3j+r$ is $e^{ip(3j+r)/3}/3+O(p^2)$, $r=-1,0,1$. The two high Fourier aliases have amplitudes $O(p^2)$. The parent Gaussian Hessian is translation invariant, bounded at those aliases and analytic in external momentum by the same finite-cell argument. The two-probe sum pairs equal Fourier modes. Its high-alias contribution is $O(p^4)$ before division. The low mode contributes the volume ratio $3^d$, the squared amplitude $1/9$ and the curl ratio $|e^{ip/3}-1|^2/|e^{ip}-1|^2\to1/9$. The first variation at the identity vanishes by colour symmetry or circle conjugation. Hence $\mathcal B(G_j\circ u_*)=3^{d-4}\mathcal B(G_j)$. This verifies the background readout required by RF11a for these probes at each fixed depth.

## Quartic jet at every depth

**PROVED by hand.** At coefficient one the two parents $q$ and $q-\alpha q^2$ have identical jets through degree three at flat links. Thus the saddle and multiplier jets through order two, the Jacobian jets and the squared first-derivative trace agree. In the physical determinant the only change is the quartic insertion in row 1868 (6). For one colour its covariance in curvature variables is the orthogonal projector onto the curls of the joint fibre. Its rank is $(d-1)(V_f-V_c)$ by the rank check above. The path distribution is invariant under permutations of axes. On cubic tori every orientation contributes the same total diagonal to this projector, independently of the spanning trees. Its mean diagonal in orientation 12 is $(2/d)(1-N^{-d})$. The fixed-cell limit extends this identity to rectangular exhaustions.

The two real probes select orientation 12. Their combined squared fine curl divided by $|z-1|^2$ tends to $N^{-4}$ on each cell residue. The background colour in the Hessian of $|da|^4/4$ has weight three, and each of the other $m-1$ colours has weight one. Taking the trace and multiplying by $V_f/V_c$ gives
$$
 B_J(\alpha)-B_J(0)=\alpha(m+2) N^{d-4}\frac2d(1-N^{-d}).       \tag{2}
$$
The sign is positive for positive $\alpha$ in the decrement convention. The formula includes $J=0$. If $\theta$ is the geodesic plaquette angle, $\theta^2/2=q+q^2/6+O(q^3)$. The geodesic jet corresponds to $\alpha=-1/6$. Wilson minus geodesic therefore uses $B_J(0)-B_J(-1/6)$. In four dimensions consecutive differences give $(100/243)81^{-j}$ for SU(2) and $(20/81)81^{-j}$ for U(1). Their sums are $5/12$ and $1/4$. These are the quartic parts of the decrements. The normalized mean has its own contribution even in U(1).

## The neutral nine-block test

**PROVED by hand.** On the circle put $T_N=(1-N^{-4})/4$ and $C_N=B_J-T_N$. Here $T_N$ is the Wilson quartic term from (2). The geodesic action on the circle is exactly quadratic in the regular plaquette angles. Thus $C_N$ measures the response of the normalized block. For $N=9$ both ternary means contribute. Treating the composite as one mean of paths would change this response.

### The two insertions

Write $N=3nh$, where $n$ is the incoming mesh in fine units at the selected ternary mean. For $N=3$ take $(n,h)=(1,1)$. For $N=9$ take $(1,3)$ and $(3,1)$. Write $S_n$ for the straight linear block of length $n$, including its centred box average. At flat links the iterated linear block of length $n$ differs from $S_n$ by a coarse gradient. This follows by induction from the one-step identity in row 1868, since each stage maps gradients to gradients. The straight means compose exactly, as the balanced ternary offsets fill each long cell once.

Let $R_{\mu\nu}$ weight the signed path row in direction $\mu$ by $t_\nu^2-2/3$, $\mu\ne\nu$, at the selected stage. Each such row kills gradients because all paths have the same endpoints. In angle coordinates the differential of a normalized circular mean weights each path by $\cos(f_\gamma-v)/|\mathbb E e^{if_\gamma}|$, where $f_\gamma$ and $v$ are the path and output angles. The first variation of this weight at flat links vanishes. Its second variation is minus the centred square of the first relative angle. Represent the two probes of (1) by their complex wave. Its first relative angle divided by $(z-1)v_j$ tends up to sign to $3n^2 t_\nu/N^2$ on the two active rows $(\mu,\nu)=(1,2),(2,1)$. On an affine field the translated straight path shifts by the transverse offset. The two end paths span the opposite strip for the other direction. Equivalently this is the sum of the fine curls over a strip of signed area $3n^2t_\nu$. Every other direction has zero area in the probing plane. The multiplier is $O(p^2)$ by (1). The first variation of the neutral second constraint differential is $O(p)$ by analyticity of the finite stencil and vanishing on a constant flat lift. The current therefore gives zero after division by $|e^{ip}-1|^2$ and passage to the bulk. The flat neutral constraint Hessian is zero. Both the first neutral form derivative and the first row derivative vanish, so the squared first-derivative trace is zero. Tree gauge gives a constant neutral site factor.

Differentiate the two flat rows in their actual order. Their first variations vanish, so the two second variations add. For each stage the sign from $B_J=-\mathcal B(G_J)$ restores a positive prefactor
$$
                       \rho_n=9n^4/N^4.
$$
The remaining signed trace is that of $S_h R_{\mu\nu}S_n$ against the flat minimizing lift, summed over the two active rows. Indeed an inner gradient is killed by $R_{\mu\nu}$, and an outer gradient pairs to zero with the transverse multiplier. This also follows by differentiating the two row blocks in the normalized bordered determinant. In particular no separate length Jacobian is to be added in this convention.

### Signs on the composite fibre

Use $k\ne0$ in the final Brillouin zone, and sum over all aliases $q$ with $Nq=k\pmod{2\pi}$. The omitted point has zero measure. Write
$$
 a(q)=\sum_i|e^{iq_i}-1|^2,\quad g_i=e^{ik_i}-1,\quad A_i=|g_i|^2,
 \quad H_l(u)=\sum_{j=0}^{l-1}e^{iju},\quad
 \omega_l(q)=\prod_i l^{-1}\sum_{j=-(l-1)/2}^{(l-1)/2}e^{ijq_i}.
$$
The factors of $\omega_l$ are real. The straight row is $\omega_N H_N(q_\mu)$. Up to a fine gradient, the minimizing lift from a unitary coarse Fourier coordinate is $N^{-d/2}\omega_N\overline{H_N(q_i)}W_{i\mu}/a(q)$, with
$$
 D_i=N^{-d}\sum_q\omega_N^2 |H_N(q_i)|^2/a(q),\quad
 G=\sum_i A_i/D_i,\quad v_i=A_i/(D_iG),\quad
 W=D^{-1}-D^{-1}gg^*D^{-1}/G.                                    \tag{3}
$$
Here $D$ is diagonal and $\sum_i v_i=1$. To check the lift, multiply the straight row by the fine gradient. The product is $\omega_Ng$ and $Wg=0$. Hence the longitudinal term drops from the free covariance, and multiplying $W$ by the compression of $D$ gives the identity on $g^\perp$. This is row 1868 (11) with the actual composite flat symbol. The central alias has all its window factors nonzero, so $D_i>0$.

At the selected digit write $x_i=|e^{inq_i}-1|^2$, $w_i=1-x_i/3$, $w=\prod_iw_i$ and $P_{I}(s)=\prod_{j\notin I}(1-sx_j/3)$. Define
$$
 \mathcal E[f]=N^{-d}\sum_q
     \frac{\omega_n(q)^2\omega_h(3nq)^2}{a(q)}f(q),\qquad
 D_{*,\mu}=\mathcal E[|H_n(q_\mu)|^2 w^2].
$$
In particular $D_\mu=\mathcal E[|H_N(q_\mu)|^2 w^2]$. For the straight part of $R_{\mu\nu}$ the weight replaces one $w_\nu$ in this last positive sum by $-x_\nu/9=(w_\nu-1)/3$. After division by $D_\mu$, multiply by $1-v_\mu$ to get the straight trace. This follows by multiplying the row symbol by (3). The factor $H_N(q_\mu)$ is independent of $q_\nu$.

For the end paths use the one-stage path integral in row 1868, lines 294–302. Assign independent uniform order variables to the steps. Given time $s$ for step $i$, a direction $j$ other than $i,\nu$ supplies the factor $1-sx_j/3$. The weighted internal path has entries $\overline{(e^{inq_i}-1)}t_i^\nu$, where
$$
 t_\nu^\nu=-\tfrac19\int_0^1 P_{\{\nu\}}(s)\,ds,\qquad
 t_i^\nu=\tfrac{x_\nu}{27}\int_0^1sP_{\{i,\nu\}}(s)\,ds\quad(i\ne\nu).
$$
The outgoing and returning paths give the multiplier $-(e^{3inq_\mu}-1)$. The outer straight segment extends this difference to $-g_\mu$. On the input side $H_n(q_i)\overline{H_N(q_i)}\overline{(e^{inq_i}-1)}=|H_n(q_i)|^2\bar g_i$. Hence the internal trace per ordered pair is the corresponding term of
$-\mathcal E[w\sum_i |H_n(q_i)|^2t_i^\nu g_\mu\bar g_iW_{i\mu}]$.

The torus integral is invariant under axis permutations. We can average over all $d(d-1)$ ordered pairs before the integral, then multiply by two for the probe. Since $g_\mu\bar g_iW_{i\mu}=G(v_\mu\delta_{\mu i}-v_\mu v_i)$ and the sum over all $\mu$ is zero, summing over $\mu\ne\nu$ leaves the negative of the term $\mu=\nu$. Substitute the two $t$'s. The terms proportional to $s x_i |H_n(q_\nu)|^2$ and $s x_\nu |H_n(q_i)|^2$ cancel upon swapping $i,\nu$. The internal trace **summed** over ordered pairs becomes
$$
 -\frac{G}{9}\sum_{\nu\ne i}v_\nu v_i\int_0^1
    \mathcal E[|H_n(q_\nu)|^2 w P_{\{\nu,i\}}(s)]\,ds .            \tag{4}
$$
The factor $|H_n|^2$ and both squared windows are needed for the nine-block.

### The three-alias estimate after an inner block

For the three angles mapping to one under tripling, order $x=2-2\cos u$ increasingly and let $w_j=1-x_j/3$ in that order. We have $w_1\ge2/3$, $w_2\ge0$, $-1/3\le w_3\le0$, and $\sum w_j=\sum w_j^2=1$. On **every prefix**,
$$
 \sum w_j^2\le\sum w_j\le\tfrac32\sum w_j^2,\qquad
 \sum w_j^4\ge\tfrac13\sum w_j^2.                                  \tag{5}
$$
The lower first inequality follows from $0\le w_1,w_2\le1$ and the full equality. For the upper one use $w_1\ge2/3$ for length one. For length two the difference of the left sum and $3/2$ times the square sum is $-1/2-w_3+3w_3^2/2\le0$. For the fourth powers use $w_1^2\ge4/9$ for length one. For length two use Cauchy and $w_1^2+w_2^2=1-w_3^2\ge8/9$. For length three use Cauchy again. Summation by parts gives (5) for sums with any nonnegative decreasing weights. These prefix comparisons extend the one-stage estimate in row 1868, lines 321–325.

Here is the extra ordering fact for the outer digit. If $3q=r$, put $b=2-2\cos r$. For $e=2,4$ and $t\ge0$,
$$
                 \sum_{3q=r} w(q)^e e^{-t(2-2\cos q)}
                         \quad\hbox{decreases weakly with }b.        \tag{6}
$$
Indeed the three $w$'s are the roots of $w^3-w^2+b/27=0$, since $x(3-x)^2=b$. Write $p_l=\sum w^l$. Differentiate $-\log(1-z+bz^3/27)=\sum_{l\ge1}p_l z^l/l$. For $l\ge3$ this gives
$$
 \partial_b p_l=-\frac{l}{27}[z^{l-3}]
        \prod_{j=1}^3(1-w_j z)^{-1}\le0 .
$$
The product for $w_1,w_3$ has nonnegative coefficients. Pair successive terms in the alternating geometric sum using $w_1\ge |w_3|$. Multiplication by the series for $w_2\ge0$ preserves their sign. The lower powers are constant. Multiplying $e^{-3t}$ by the series for $w^e e^{3tw}$ now gives (6), including its endpoints by continuity.

Insert $1/a=\int_0^\infty e^{-ta}\,dt$. The alias sums factor by coordinate at fixed $t$. In the innermost digit, the heat weight is decreasing at fixed $3q$ and the outer windows are constant on the three aliases. In the outermost digit, first sum the inner aliases. Its scalar weight is (6) with $e=2$, or with $e=4$ and a positive constant if $|H_3(q)|^2=9w(q)^2$ also occurs. Thus (5) applies at either digit. This reasoning uses finite sums at $k\ne0$.

In the straight trace the relative replacement is $(1-\sum w/\sum w^2)/3$ for the selected coordinate, with the weights just described. It belongs to $[-1/6,0]$. Consequently the loss per ordered pair after symmetry averaging is at most $(d-1)/(6d)=1/8$ in four dimensions.

In (4) two coordinate sums contain $w_j$, and the others contain $(1-s)w_j+sw_j^2$. All are nonnegative by (5). Relative to the corresponding sums with $w_j^2$, they cost at most $3/2$ and $3/2-s/2$. Thus the integral in (4) lies between zero and
$$
  D_{*,\nu}(3/2)^2\int_0^1(3/2-s/2)^2\,ds
       = (57/16) D_{*,\nu}.                                         \tag{7}
$$
Also $D_\nu\ge3D_{*,\nu}$. For $h=1$ use $|H_3(nq_\nu)|^2=9w_\nu^2$ and the fourth-power comparison in (5). For $(n,h)=(1,3)$ apply that comparison first in the inner digit and then in the outer digit with (6). The two factors of nine give $D_\nu\ge9D_{*,\nu}$ in this case. Now $Gv_\nu=A_\nu/D_\nu$, $A_\nu\le4$ and $\sum_i\sum_{\nu\ne i}v_i=d-1$. After division by $d(d-1)$ the internal loss is at most $4(57/16)/(27d)=19/144$ for $d=4$. This proves the sign and bounds both terms of the normalized mean.

### Depth one

Each active stage contributes between $-2\rho_n(1/8+19/144)$ and zero. For $N=9$ the weights are $1/9$ and $1/729$. For $N=3$ the weight is $1/9$, and row 1868 gives the sharper straight loss $3/32$ per ordered pair by summing the three resolvents exactly. Use this one-stage result with (7). [Row 1868, lines 316–321](gap-weak-gauss-astra62.md#a-bulk-bound-for-the-complete-neutral-colour) · [Check 1879, lines 121–125](gap-weak-gauss-astra62-check-opus.md)
$$
 -65/1296\le C_3\le0,\qquad -(1+1/81)37/648\le C_9\le0 .
$$
The Wilson difference is $T_9-T_3=20/6561$. Hence the bulk result is
$$
 \boxed{\displaystyle
 b_1^{\rm U(1)}\in
 \left[-\frac{5748}{104976},\frac{5585}{104976}\right]
 \subset(-1/18,1/18)\subset(-1/16,1/16).}        \tag{8}
$$
For the endpoint comparisons, $104976/18=5832$, which exceeds both numerator magnitudes. The neutral colour of SU(2) has the same vertices on the Cartan probe. The other two real colours have separate commutator terms. The depth-one neutral test passes. This is a bulk inequality proved by hand. It needs no finite-torus extrapolation.

**PROVED by hand, one momentum check of the two digit weights.** Set the internal momentum to $k=\pi e_1$ and the coarse polarization to 2. Solving the one-dimensional difference equation (1) at this momentum gives the fine lift
$$
 \frac{w_{Nj+r}}{(-1)^j}
   =\frac{3(N^2+1)-12r^2}{2N(N^2+2)},\qquad |r|\le(N-1)/2.
$$
Its cell sum is one in these units and its negative second difference is $12/[N(N^2+2)]$. The two end transports cancel because the field is invariant in direction 2. In the straight sum, weighting one balanced digit $t$ of $r$ by $t^2-2/3$ kills the constant. Its covariance with $r^2$ is $n^2(2/3-4/9)=2n^2/9$. The relative row response is therefore $-4n^2/[3(N^2+2)]$. This recovers row 1868’s $-4/33$ at $N=3$. At $N=9$ it gives $-4/249$ on the inner digit and $-12/83$ on the outer digit. This tests the different digit weights before the bulk integral.

A second hand check tests the internal paths with unequal inner segment norms. Take $N=9$, $n=3$, $q=(\pi/3,\pi,0,0)$. The middle phases are $(-1,-1,1,1)$, the final weights are $v_1=v_2=1/2$ by symmetry, and the two inner squared segment norms are $4,1$. Weight the offset in axis $\nu=1$ or $2$. On its own axis the weighted signed step is $2/9$ times the mean prefix phase $(1-1/3)/2$, giving $2/27$. On the other active axis the step is occupied with probability $2/3$. Only a preceding weighted axis contributes, with order probability $1/2$ and mean weighted phase $-4/9$. This gives $-4/27$. Dividing by the corresponding $\overline{e^{inq_i}-1}=-2$ gives $t_\nu^\nu=-1/27$ and $t_i^\nu=2/27$. In the unsummed trace these give $-G/18$ and $-G/12$ for the two ordered pairs after removal of the common factor $N^{-d}\omega_n^2w/a$. The other pairs vanish. Their sum $-5G/36$ agrees with (4), as $P_{\{1,2\}}=1$ and $v_1v_2(4+1)=5/4$.

## SU(2) at depth one

**PROVED by hand, exact finite formula.** Use the same final torus of $V$ sites and the same external momentum $p\ne0$ for two separate bare calculations, $N=3$ and $N=9$. Fix one spanning tree in each fine $N$-cell. For each real probe $v$, take the real or imaginary parts of (1) and its cell sums for the fine angles $a_e$ and the first multiplier $\lambda'$. Here $T=i\sigma_3$ is a unit imaginary quaternion. Set
$$
 U_e(t,x)=e^{t a_eT/2}e^{x_e}e^{t a_eT/2},\qquad
 F_c(t,x)=\operatorname{Im}\big(e^{-t v_cT/2}M_J(U(t,x))_c e^{-t v_cT/2}\big).
$$
Put $x_e=0$ on tree bonds. The three components of $F_c$ impose the final unit-mean constraint in a target chart with unit volume density at the origin. Keep the normalization at **each** of the $J$ means. In tree coordinates the fine Haar density at each moving origin is constant. These facts account for the two measure factors of row 1868 (1). With unit rows there is no raw-mean factor to restore.

Evaluate the derivatives at $x=0$ and keep terms through $t^2$ in the bordered matrix
$$
 H(t)=\partial_x^2\!\left[\sum_P(1-\Re U_P)
                  -t\sum_c\langle\lambda'_c T,F_c\rangle\right],\quad
 Q(t)=\partial_x F,\quad
 S(t)=\begin{pmatrix} H(t)&Q(t)^*\\Q(t)&0\end{pmatrix},\qquad X=S(0)^{-1}.
                                                                    \tag{9}
$$
The Cartan parity above permits the linear background and linear multiplier in this formula. Their omitted terms begin at $t^3$. The matrix has $3[(d-1)N^d+1+d]V$ rows. It includes all three colours, the two derivatives of each constraint, and the constrained current.

For an explicit bare-vertex prescription, set $x_e=\epsilon u_e+\eta w_e$ on two unit bond-colour variations. Multiply quaternions in the ring with $t^3=\epsilon^2=\eta^2=0$. Use quaternion conjugation for a reversed occurrence. The coefficient of $\epsilon\eta$ gives the corresponding Hessian entry, also when the two variations coincide. The coefficient of $\epsilon$ gives the constraint entry with $\eta=0$. Each mean takes the weighted sum $b$ of the row 1860 paths and returns $b(1+\delta)^{-1/2}$ with $\delta=b\cdot b-1$. Use the polynomial $1-\delta/2+3\delta^2/8-5\delta^3/16+35\delta^4/128$. Higher powers vanish in this ring. Link exponentials use their truncated power series. For $N=9$ feed the resulting **unit** quaternions to the second set of ternary paths. This rule specifies every first and second form and row derivative from the bare vertices, including the cross terms from the two normalizations.

Write $S^{(l)}=l![t^l]S(t)$. Form the finite number
$$
 L_N(p,V)=\frac{1}{2V|e^{ip}-1|^2}
 \sum_{v=\cos,\sin}\operatorname{Tr}
       \big(XS^{(2)}-XS^{(1)}XS^{(1)}\big).
$$
All entries are algebraic at a compatible periodic momentum. The twice-differentiated log absolute bordered determinant gives
$$
 \boxed{\displaystyle
 b_1^{\rm SU(2)}=\lim_{p\to0}\lim_{V\to\infty}
                    \big[L_3(p,V)-L_9(p,V)\big].}                   \tag{10}
$$
The finite expression inside the brackets is the regulated answer. Each $V$ denotes the number of sites on the **final** coarse torus for that calculation. A single alternating mode on a small torus does not take either limit. [One-stage sign and vertex check, lines 154–174](gap-weak-gauss-astra62.md#the-unrestricted-form-trace)

**PROVED, enclosure budget.** A direct interval $[m-e,m+e]$ for (10) certifies the test by inclusion exactly when $e+|m-c|\le1/16$, where $c=11\log 3/(3\pi^2)$. Its greatest possible width is $1/8$. If one bounds only the charged difference and adds (8) with independent endpoints, a sufficient charged interval must be contained in
$$
 \left[c-1/16+5748/104976,\ c+1/16-5585/104976\right].
$$
Its width is $1789/104976$. A joint bound on the two differences can keep their correlation.

**CITED / ARGUED from the external entry check.** Use row 1883’s outward rounded interval $B_1=b_0\in[L,H]=[752295,796663]/10^6$. Its hand truncation error is below $1/625$. The reported interval already includes that error. Its finite arithmetic awaits a Lean kernel check. Conditional on those endpoints, a standalone enclosure for $B_2$ certifies the full test for every $B_1\in[L,H]$ precisely when it is contained in
$$
 [c+H-1/16,c+L+1/16]=[c+0.734163,c+0.814795].
$$
The available width is $0.080632$ and the radius at the midpoint $c+0.774479$ is $0.040316$. A miss of this sufficient interval by a broad enclosure leaves the test undecided. Row 1883’s interval also straddles the lower edge of the proposed entry bracket centred at $c+100/243$. An entry certificate for that more specific bracket remains open. [Row 1883, lines 16–18, 174–198, 203–207](gap-weak-charged2-astra62.md)

## Other readings

- **PROVED, 4D U(1).** The complete neutral depth-one value passes its zero-centred test (8). The quartic jet of the bare cosine gives $20/6561$ there. A positive stationary lower decrement cannot be inferred from this enclosure.
- **PROVED, 5D SU(2).** The classical readout is $N^{d-4}y=Ny$, by (1) or by summing the squared fine curl. One further ternary step multiplies the tree stiffness by three. In the raw difference $B_{j+1}-B_j$ the full Wilson-minus-geodesic quartic contribution is $(2/3)3^j+(80/243)81^{-j}$, obtained from $(N-N^{-4})/3$ in (2). A pulled-back parent coefficient also acquires a factor three. The charged determinant uses the five-dimensional vertices of (9). A four-dimensional stationary price does not apply.
- **PROVED, K7 on the identity branch.** At $Y=\beta_F+8\beta_A/3>0$ take $\alpha=4\beta_A/(3Y)$, with $\alpha$ fixed on a coupling ray. The full difference from Wilson at matched stiffness is $(5\alpha/2)(1-81^{-J})$ in $B_J$, and $(200\alpha/81)81^{-j}$ in $b_j$. For $(\beta_F,\beta_A)=(3/2,9/10)$ the depth-one shift is $800/(1053\cdot81)$. The quadratic stiffness agrees with Wilson. The other plaquette well and its mass require an interacting estimate. [K7 convention, row 1868, lines 38–40 and 93–108](gap-weak-gauss-astra62.md)

## Verification record

The bulk estimate follows from the written inequalities (3)–(8). The first momentum check uses the scalar saddle equation. The two-axis check counts the paths directly. The supplementary [exact path check](../ym4d-weak-ladder/check_neutral.py) enumerates the ternary paths in their original order and compares their trace with (4) plus its straight part at rational Laurent substitutions. It also checks the endpoint arithmetic. Its Python source parses. FINISH row 1889 held the machine’s numeric lock on the acquisition attempts. No numerical job was started. No proof step depends on this replay or on compiled arithmetic.

## Ladder update

**PROVED by hand.** The complete Gaussian functions compose on the regular branch and give coupling-independent decrements. The quartic ladder (2) holds at every fixed depth. The U(1) test passes at depth one by (8). Equation (10) specifies the remaining SU(2) test on bare vertices. **GUESSED in Fable’s design.** The all-depth approach to $c$ at rate $9^{-j}$ or faster is still open. An enclosure of the two charged colours at depth one, the limit in Carbon’s item (ii), and the interacting return are distinct obligations. The strong and weak endpoints do not move.

RESULT: The neutral depth-one decrement lies in $[-5748,5585]/104976$, inside $[-1/16,1/16]$. The quartic ladder and fixed-depth composition hold. The charged SU(2) depth-one window and stationary convergence remain open.

# RL111. A shorter weak-coupling comparison and all buffered second moments

20 December 2026 UTC. Continue [CQ111](calibrate111.md), [SI111 §3](shared111.md) and [RM111](match111.md). Working argument, same-family review, independent checks open. Isotropic four-dimensional pure Wilson SU(2) with probability Haar. The only gate remains inside the observed function. No empirical premise.

## 1. Claim

In CQ111 take $s=m^{12}$, $S=m^{11}$, use the same time box $[1/8,9/8]$, positive $\xi,\delta$ sufficiently small as specified below, $L=\log(2/\delta)/4$, $C_*L=4$. The **first** crossing in CQ111 (5) then satisfies
$$
         \tfrac14\log m<\beta_m\le m^{25/4}.                       \tag{1}
$$
No use of IR111i is necessary for this version. We use the single-face and rectangle estimates in [W10](ward10.md) with the grid averaging of SI111. This preserves the nonstatic diagonal construction of CQ111 §4. The sufficient test on the selected running weakens to
$$
 \boxed{\quad
 B/m\sim C_*\log S,\quad B\ \text{even},\qquad
 P_B=\frac{\operatorname{Tr} R^{2B}}{(\operatorname{Tr}R^B)^2}
                      \ge\tfrac12-O(S^{-4/5}).\quad}             \tag{2}
$$
Under the phase and extension inputs of CQ111, this yields
$$
 S^{2/5}(1-r_1^B)\to\infty,\qquad
 A=G_s(s)+s d\le C\exp(-c m^{33/5}/\log m).                        \tag{3}
$$
With the additional annular comparison [SW58 (1)](swap58.md) and its named premises, the edge $3/C_*$ and simple vacuum extend to the entire **buffered raw second-norm** local Gram completion specified in §4, including arbitrarily rare normalized readings. The joint laws on any fixed physical box even agree to vanishing **relative** error for all events. This still does not give a spectral statement for vectors outside that completion. Equation (2) is open.

## 2. A shifted-pair estimate on the true finite four-cube

Here are details ensuring that smoothing the reading in all four directions is allowed before the first crossing. In this section only, $\beta=m^{25/4}$, $\lambda=\sqrt\beta$ and $R_0$ is the dyadic ceiling of $m^{17/16}$. Use the compact Ward test of SI111 with radius $R_0$ and the packets of [LC66 (5)–(6)](local66.md), now strictly inside the smaller box. Take a nonnegative real product bump $\varphi$ of positive integral about a point of time $t_0=1/2$, with even time profile about that point and support in a box of side $<1/8$. On spatial $12$-faces use the weights
$$
 b(x)=m^{k-2}\nabla_3^k \varphi(x/m),\qquad k=32,
$$
where $\nabla_3$ is one forward lattice difference. Use the $\operatorname{sinc}$ of the length of the vector sum of the scaled imaginary plaquettes with these weights, transported by a dyadic tree inside a common subbox with margins. Set $\operatorname{sinc}(0)=1$. This is an allowed ungated $f$ in CQ111. Its reflected copy uses the reflected paths. The probability of failing the gate is $O(m^4/\beta)=o(1)$ by the one-face second moment. Retain any additional multiplier $|H|\le1$ outside a cube of radius $32R_0$ enclosing both readings in one translated product.

Use one dyadic grid of side $16R_0$ around the pair, with the random offsets of SI111, for the common frame. The two boxes are within $O(m)$ of the center, so all estimates are uniform over the smoothing shifts in CQ111 and both delays. On each local tree prepend a path from the common root to its root. This changes no length of a vector sum. Swapping the resulting transports for the common grid paths costs at most $C m^2 R_0/\lambda=o(1)$ in the expected absolute error of each sinc. Indeed each path discrepancy has second norm at most $C R_0/\lambda$ by rectangle sorting as in SI111 (6). The sum of square roots of run lengths of the two hierarchical paths and the connector is $O(\sqrt{R_0})$. Oppositely signed steps are allowed, with inverse or translated rectangles and immediate cancellations on each sorted line. The scaled plaquette has bounded second norm, $\|b\|_1\le C m^2$, and sinc of the norm is Lipschitz by its unit-sphere characteristic function. No derivative of the multiplier or of a gate is used.

Integrate each of two independent unit color vectors over its sphere to get the two sinc factors. At fixed colors let $f_*$ be the sum of the two corresponding vector-valued 2-forms including their placements. In the common grid let $F$ be the scaled transported field of SI111, $X=\langle f_*,F\rangle$. On the infinite lattice with positive form Laplacian $\mathcal L$, put
$$
 h=\chi_{R_0} d^*\mathcal L^{-1}f_*,\qquad
 g=f_*-dh,\qquad v=\langle f_*,dh\rangle
      =\langle f_*,dd^*\mathcal L^{-1}f_*\rangle .
$$
In this section $d$ in a form expression denotes the lattice exterior derivative. With the smooth cutoff of SI111 (8),
$$
 \|h\|_\infty\le C/m,\quad \|h\|_1\le C m^2 R_0,\quad
 \|g\|_1\le C m^2\log(2R_0),\quad
 \|d^*g\|_1\le C(m^2/R_0)(m/R_0)^k .                             \tag{4}
$$
Use $\|f_*\|_\infty\le C m^{-2}$, sum the first-difference Green kernel out to $O(m)$ and bound the farther part by $C m^2$ times its supremum there. For the first norms sum the first and second differences to radius $O(R_0)$, including the cutoff derivative. For the final estimate the uncut expression has $d^*g=0$. In the commutator annulus move the $k$ spatial differences to the kernel. Each term is at most $C m^{k+2} R_0^{-5-k}$ by the derivative bounds in W10, on $O(R_0^4)$ sites. The identity for $v$ holds because the cutoff is one on both supports. The projection multiplier gives $0\le v\le\|f_*\|_2^2\le C$.

Let $D_h$ be the left variation with color $h_e$ transported back from the common frame at the starting vertex of each edge, $\mathcal H$ the action without coupling. Expectations below also average the grid. From SI111 (6)–(10) one obtains
$$
 \begin{split}
 E|\langle g,F\rangle|&\le C\big[m^2R_0\log(2R_0)/\lambda
                        +(m^2/R_0)(m/R_0)^k\log(2R_0)\big],\\
 E|\lambda D_h\mathcal H-X|&\le E|\langle g,F\rangle|
                         + C\|h\|_1\log(2R_0)/\lambda,\\
 E|\lambda^{-1}D_h X-v|&\le C m^2\|h\|_\infty
                                 (R_0+\log(2R_0))/\lambda,\qquad
 |\operatorname{div} D_h|\le C\|h\|_1 .
 \end{split}                                                       \tag{5}
$$
For the first line replace $F$ by the curl of the scaled imaginary links with mean error $C R_0/\lambda$ per face. Sum by parts and use the mean norm $C\log(2R_0)$ of each such link. The second line pairs the incident generator transport error with a scaled plaquette at fixed grid by Cauchy, then averages the first norm of the grid cost as in SI111 (10). In the third, each differentiated face gives the signed sum of the four generators up to their rotation errors and the final face defect. The derivative of its conjugating path adds at most $C R_0\|h\|_\infty$ times the unscaled face defect, since the commutator kills the identity. Sum with $\|f_*\|_1$. All errors, including the divergence divided by $\lambda$, vanish. In particular $m^2R_0/\lambda=O(m^{-1/16})$.

Haar integration by parts against $H e^{itX}$ gives
$$
 \frac{d}{dt}E[H e^{itX}]=-t v E[H e^{itX}]+o(1),\qquad 0\le t\le1
$$
uniformly. The initial value is $E H$ at every grid. Thus the projected Gaussian moment times $E H$ holds up to $o(1)$ also for arbitrary exterior multipliers. This is an averaged conditional statement, without a uniform estimate at prescribed exterior values.

After the two sphere averages the limiting expectation at zero smoothing and delay $j=4,8$ is
$$
                 e^{-v_0}\sinh(c_j)/c_j .
$$
Here $v_0$ is the limiting one-packet variance per color and
$$
 c_j=\int\frac{(p_1^2+p_2^2)p_3^{2k}}{2|p|}
      e^{-(j+2t_0)|p|}
      |\widehat b_0(p)|^2
      \left(\int a_0(u)e^{|p|u}\,du\right)^2
                        \frac{d^3p}{(2\pi)^3},
$$
where $\varphi(t,x)=a_0(t-t_0)b_0(x)$. Indeed the diagonal curl symbol is the sum of the two spatial squared differences divided by the four-axis sum. Scaling frequencies by $m$ and summing by parts on the smooth bump gives integrable domination also with $2k$ powers, and integration of the continuum time frequency gives the displayed kernel. The fixed displacements enter before that integration as bounded phases, so convergence is uniform over compact shifted configurations by truncating the frequency tails. The independent colors have uniform dot product on $[-1,1]$. Since $c_4>c_8>0$, the two expectations have strictly positive difference $d_1$. Choose $\xi$ sufficiently small for the smoothed difference to remain above $d_1/2$ eventually and $\delta<\min(10^{-6},d_1/8)$. They may also satisfy the earlier high-end choices of CQ111. The exterior estimate in (5) bounds the variance of the average exactly as in CQ111 §2 since $R_0/s\to0$. This proves the upper in (1) by the same continuous supremum. The lower uses CQ111 (3). The optimizer at the first crossing need not be this packet.

## 3. Using the buffer before testing the entire spectrum

Under (2) the trace is at most $2+O(S^{-4/5})$. Keep the periodic phase-ball lower (6) of CQ111. Before applying the compact-band test translate $F_m$ backwards by $15m/128$, leaving a positive buffer $m/128$. Thus its original difference in each infinite-volume reflected space uses precisely the multiplier
$$
                 e^{-(4+30/128)E}(1-e^{-4E})
$$
on the translated vector, by the semigroup law. Suppose $1-r_1^B=O(S^{-2/5})$ on any subsequence. The sum of the weights after the first two is $O(S^{-4/5})$ by [CR111 (5)](critic111.md). Hence RM111 excludes compact weight in $(0,(3+4/5)/C_*)$ as in CQ111, since the level count there is $o(S^3)$ and the translated readings are bounded. The multiplier vanishes at zero and infinity, and
$$
             (4+30/128)(3+4/5)>16=4 C_* L .
$$
Thus its limiting integral is strictly below $\delta/2$, impossible. The same trace estimate as in CQ111 (7) gives (3) since $S^{3/5}=m^{33/5}$. Applying RM111 with the original trace and PV109 as in CQ111 gives the stated bounded-system conclusions. This is a necessary separation for a disappearing level as well, but $1-r_1^B\gg S^{-2/5}$ alone would allow a vanishing physical energy.

## 4. A cost small enough even for arbitrarily rare readings

Assume now SW58 including CHM58 and MA58 as in RM111 §5. Put $W_0=\beta_m+m^3\beta_m^{1/4}$. By (1),
$$
 W_0=O(m^{25/4})=o(m^{33/5}/\log m).
$$
For a nonnegative reading $h$ in any fixed physical box take two enclosing cubes of fixed physical radii with positive separation, and let $K_h$ be its Gibbs expectation given the exterior of the larger cube. By SW58 and comparison to the mixture of pins,
$$
               0\le K_h\le e^{C W_0}\mu h .
$$
This holds by events then integration, and the kernel on the boundary surface is the same for the finite four-cube and the infinite law. Place the whole comparison in the inner cell of PV109. Thus for $0<\mu h<\infty$,
$$
 \left|E_P h /\mu h-1\right|
    \le e^{CW_0}\sqrt{1-e^{-A}}
    \le C\exp(-c m^{33/5}/\log m).                                 \tag{6}
$$
This gives relative density bounds by testing all events, uniformly in the specified support class. The argument works also with any of the component laws in place of $\mu$. The comparison is for bounded **physical** supports, not arbitrary growing supports. Without SW58 an elementary crossing-face bound $C\beta_m m^3$ in the exponent suffices if one repeats the entire calibration and (2) on $s=m^{18}$, since $S^{3/5}=m^{51/5}$ then. The purity requirement on that larger side would be a new assumption.

On the original side (3) gives $W_0=o(\log(S/\sqrt{md}))$ with the exact case understood separately. Apply RM111 §5 with whole products. More explicitly include every sequence of strictly buffered gauge-invariant future readings of bounded physical support and bounded raw second norm along the selected sequence. Use one common free ultralimit of their reflected Grams and constants, quotient by the null space and complete. For any countable subsystem common ordinary subsequences suffice. At each fixed physical delay their periodic and volume-first Grams agree by (6) and Cauchy applied to absolute products. The physical time semigroup is strongly continuous because every such vector has an earlier representative with a fixed positive buffer to spend. On retracting by $u m$ steps up to rounding, the norm change at delay $t$ is bounded by the raw norm times $\sup_{E\ge0} e^{-u E}(1-e^{-tE})$ in the limit. This also handles rounding, using a slightly smaller $u$ at finite cutoff. Vacuum simplicity follows by PV109 and MI107, which require only the bounded integrated second norm. RM111 gives the edge on this entire completion by the finite-filter comparison before the limit. The moving bounded reading lies in it. This larger Hilbert completion need not be separable or generated by a specified system of continuum fields. Unsmeared products without bounded raw second norms are not covered.

[Exponent and scale controls](refine111.py) · [output](REFINE111.txt). The two ends of (1) are analytic comparisons. No Wilson sampling was used. Next try (2) at this actual first crossing with the admissibility indicator inside the reading only. A local estimate under a measure enforcing the indicator everywhere would change the problem.

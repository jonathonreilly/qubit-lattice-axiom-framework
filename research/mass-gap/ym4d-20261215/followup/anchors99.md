# AF99. A sharper initial precision bound at the physical crossing

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Input 337bddcda. Working proof pending independent verification. No framework premises.

Use [EH98](entropy98.md) on the actual Wilson torus at $t=\beta$, even $B\ge6$, even $s\ge8$, $V_s=s^3\ge\beta\ge2$, $0\le u\le\beta$. The initial common-field integral $I_u$ and history entropy $J_u$ there satisfy
$$
       \boxed{\quad I_u+J_u\le C V_s (u/\beta)^{3/5} .\quad}          \tag{1}
$$
Keep also the stronger $C V_s u^2/\beta^2$ for $u\le c$ from EH98. The new bound improves the power $1/4$ there. For example, on the joint Wilson window of [OC99 (1)](opposite99.md), with space first, let $u_-\ll\beta/B^5$ and $u_+\gg\beta/B$ denote precisions with ratios tending to zero and infinity respectively. Then
$$
      \lim_s\frac{B^3}{V_s}\int_{u_-}^{u_+}E_{q_w}C_w\,dw
                            =\pi^2/8+o(1).                          \tag{2}
$$
Indeed use (1) at the lower end and OC99 at the upper end. The exact square-root tilt is used throughout. The powers differ by four. This does not locate a unique transition scale.

## 1. A reference independent of the history

Use EH98 §1 notation. Under the ordinary $2B$ circle $\nu$, let $X,Y$ be the two adjacent rows at the first seam, in the same frame including the relative time links. Put
$$
   A=X+Y,\qquad E_X=\sum_{p\ {\rm spatial\ in}\ X}h_p,\qquad
   S=E_X+\tfrac12\sum_e|X_e-Y_e|^2 .
$$
Against the centered Gaussian $\gamma$ of covariance $uI$, the conditional likelihood $W_1$ gives a Gaussian of the same covariance with mean $u GA$ averaged over independent Haar vertex gauges $G$. For any positive reference likelihood $W_*$ of integral one, EH98 (4) gives
$$
        \tfrac12 J_u+\tfrac32 I_u
              \le \log E_\nu\int W_1^3/W_*^2\,d\gamma .             \tag{3}
$$
In particular this order of moments requires an exponential estimate. An expected fit alone under the ordinary law does not suffice.

For a dyadic integer $1\le R\le s/8$ put $\delta=\min(1,(uR)^{-1/2})$ for $u>0$. We will construct a reference, when $c\le u\le\beta$ and $R\le(\beta/u)^{1/5}$, with
$$
          \log\int W_1^3/W_*^2\,d\gamma
             \le C_c\{V_s/R^3+uR^2 S\}                             \tag{4}
$$
**pointwise** in $X,Y$. Here $c>0$ is fixed. The geometry is related to the transported averages in [R26](reverse26.md) and [DG98](dyadic98.md). The approximation here is to a random coarse connection. Interpolating both fields with the same corner variables eliminates a unit-scale mismatch on every coarse face.

Take a uniformly translated periodic grid with $m=\lfloor s/R\rfloor$ intervals per coordinate, lengths in $[R,2R]$ by balancing. Each coarse edge has a positive orientation. For the reference draw independent coarse links $P_f$ with density proportional to
$$
                  (1+|1-P_f|/\delta)^{-6}
$$
against Haar. Its normalizing integral is between $c'\delta^3$ and $C\delta^3$ by radial shells on the three-sphere. Take independent uniform unit quaternions $h_v$ at all grid corners. For each closed grid box with lower corner $a$, write $P_{av}$ for the ordered coarse product to each of its eight corners $v$ in coordinate order.

Use the continuous piecewise affine weights $w_v(x)$ obtained by sorting the three fractional box coordinates $t_{i_1}\ge t_{i_2}\ge t_{i_3}$. Give weights $1-t_{i_1}, t_{i_1}-t_{i_2}, t_{i_2}-t_{i_3}, t_{i_3}$ to the four corners obtained by turning on coordinates in this order, starting at zero. The other weights vanish. At ties the intermediate weight is zero, and on a face the weights agree with those from the neighbouring box. Thus they are globally consistent, change by at most $C/R$ along a unit link, sum to one and use at most four corners per point. The Lipschitz estimate follows by splitting a segment at the sorting planes.

For each positive fine edge $xy$ choose deterministically one box containing it, in lifted coordinates if necessary. Compute both ends in this box:
$$
       z_x=\sum_v w_v(x)P_{av}h_v,\quad
       z_y=\sum_v w_v(y)P_{av}h_v,\quad
       Q_{xy}=\widehat z_x^{-1}\widehat z_y,\qquad
                        \widehat z=z/|z|.
$$
Use identity for any undefined normalization. The reference only needs a link array, so its values at a face can use different box descriptions for different edges. Define $\gamma W_*$ by mixing Gaussians of covariance $uI$ and mean $2uGQ$ over this construction and independent Haar vertex gauges $G$.

## 2. Giving mass to the appropriate coarse links

For the fixed history use straight coarse products of $X$. Choose frames $d_v$ at coarse vertices by the rooted hierarchy of EH98 §3 applied to the $m^3$ indices. Explicitly use the nested dyadic boxes based at zero through the first power of two at least $m$, intersected with the index cube. The path to a corner goes through the lower corners of its successive boxes, with coordinate runs in fixed order. The frame is the inverse path transport from zero. Put $D_{vw}=d_v^{-1}X_{vw}d_w$ for coarse neighbours, with $X_{vw}$ the straight product. For a nonwrapping coarse edge let $l$ be the smallest dyadic side containing both indices in one box. There are at most $C V_s/(R^3 l)$ edges at level $l$. The chord $|1-D_f|$ is the chord of a loop of length at most $C lR$ after cancelling a common prefix up to conjugation. The loop closes in the lift.

For any fixed closed path of length $p$ closing in the lift, sorting and cancelling the steps fills it with at most $p^2$ plaquettes, allowing repetitions. Its squared chord is at most $p^2$ times the sum of their squared chords. Each occurrence, averaged over all grid translations $\sigma$, is uniform among its orientation. In particular
$$
              E_\sigma |1-D_f|^2\le C(lR)^4 E_X/V_s .
$$
Restrict $P_f$ to within chord $\delta$ of $D_f$. The negative log mass is at most $C+6\log(1+|1-D_f|/\delta)$ by the ball volume. On nonwraps use
$$
 \log(1+b/\delta)\le C+2\log l+C b^2/(\delta^2 l^4),\qquad b\ge0 .
$$
The constant and log costs summed over dyadic levels are $O(V_s/R^3)$. Since $\delta^{-2}\le C_c uR$, the remaining cost averaged over translations is at most $C_c uR^2 E_X$. On the $O(V_s/(sR^2))$ wraps use $C\log(2+\beta)$ per coarse link. This gives $O_c(V_s/R^3)$ because $s\ge\beta^{1/3}$ and $R\le(\beta/c)^{1/5}$. Write $P_{\rm cost}(\sigma)$ for the total negative log mass. Thus
$$
                 E_\sigma P_{\rm cost}\le C_c(V_s/R^3+uR^2 E_X).
                                                                    \tag{5}
$$
This restriction is used only to lower bound a portion of the announced reference.

## 3. Fine gauges and a comparison of normalized increments

At fixed coarse reference links take a trial law for $h$ with density at most $2^{m^3}$ against its original product law. Visit vertices in fixed order. For each incident box require the new $P_{av}h_v$ to have Euclidean distance at least $\epsilon$ from every real span generated by at most three already assigned distinct corner vectors of that box. These spans have dimension at most three in four-space. There are absolutely boundedly many constraints per vertex. The probability of the $\epsilon$-neighbourhood of any such subspace on the unit sphere is at most $C\epsilon$ by the one-coordinate density. For fixed sufficiently small $\epsilon$ the allowed fraction is at least half. Draw uniformly there. Every set of up to four vectors in any box now has smallest singular value bounded below by a fixed positive constant, by successive orthogonalization and the bounded column norms. Consequently
$$
        |z_x|,|z_y|\ge c_*>0,\qquad |z_x-z_y|\le C/R               \tag{6}
$$
for every edge. Furthermore every marginal on $k$ specified vertices has density at most $2^k$ against product Haar, by iterating the conditional upper bounds only at those vertices.

For the true field form the **single** global vertex array
$$
        F_x=\sum_v w_v(x)X_{xv}d_v h_v
$$
with the straight coordinate-ordered fine path to $v$. On shared faces the paths to active corners lie in the face and agree in both charts. For any vertex,
$$
                    E_h |F_x|^{-2}\le C .                         \tag{7}
$$
In fact use the marginal bound on at most four corners. Under independent Haar freeze all but a coefficient of size at least $1/4$. The moving term is uniform on a sphere of radius at least $1/4$ in four-space. The probability of landing in any ball of radius $b\le1$ is at most $Cb^3$ by the cap bound, which implies (7). All these assertions are conditional on $X,\sigma,P$. We do not require a simultaneous positive minimum of $|F|$.

For an edge in its assigned box put $x'=d_a^{-1}X_{ax}F_x$, $y'=d_a^{-1}X_{ax}X_{xy}F_y$. Define $b_e$ to be the sum over corners of the chords comparing $X_{ax}X_{xv}$ with the coarse path from $a$ to $v$ made with actual links. Each is the chord of a closed loop of length $O(R)$ inside the box. Let $t_e$ sum the chords comparing $X_{xv}$ with $X_{xy}X_{yv}$. Each comparison slides the unit step past the runs before its own axis, so it uses at most $CR$ elementary squares, also for signed paths. While $x,y$ may be on a face, both paths here use corners of the chosen box. Under the restrictions of §2,
$$
 \begin{aligned}
 |x'-z_x|&\le C(\delta+b_e),\\
 |(x'-y')-(z_x-z_y)|&\le C[(\delta+b_e)/R+t_e],\\
 E_\sigma\sum_e b_e^2&\le CR^4 E_X,\qquad
 E_\sigma\sum_e t_e^2\le CR^2 E_X.                                \tag{8}
 \end{aligned}
$$
Indeed the coarse frame cancels along the path and each coarse link differs from $P_f$ by at most $\delta$. For the second line first replace the paths from $y$ by those from $x$ after transport, then use the changes of weights. The last line uses translation averaging of the occurrences as in §2.

For nonzero $x',y'$ of norm at most one and (6),
$$
 |(\widehat x'-\widehat y')-(\widehat z_x-\widehat z_y)|
   \le \frac{C}{|x'|}\left(|(x'-y')-(z_x-z_y)|+|x'-z_x|/R\right).
$$
If $|x'-z_x|\ge c_*/4$ use $|\widehat x'-\widehat y'|\le2|x'-y'|/|x'|$ and (6). Otherwise translate both $z$'s by $x'-z_x$. Along the translation both norms stay above $3c_*/4$. The derivative of normalization $|z|^{-1}(I-\widehat z\,\widehat z^t)$ is Lipschitz on this region by the explicit formula. Thus the change of their normalized increment costs $C|x'-z_x||z_x-z_y|$. The remaining mismatch at $y'$ is bounded by twice its unnormalized error divided by the translated reference length. This proves the inequality.

Use the gauge $k_x=\widehat F_x$ so $X^k_{xy}=k_x^{-1}X_{xy}k_y=\widehat x'^{-1}\widehat y'$. The discrepancy from $Q_{xy}$ is bounded by the normalized increment error plus $|\widehat x'-\widehat z_x||\widehat z_x-\widehat z_y|$, by subtracting identity in each product. The latter has the same bound. By (7)–(8),
$$
           E_h\sum_e|X^k_e-Q_e|^2
                 \le C\sum_e[(\delta^2+b_e^2)/R^2+t_e^2].           \tag{9}
$$
The inverse moment only multiplies deterministic geometric errors. This avoids integrating an exponential of an inverse length.

## 4. The mixture and the entropy comparison

By (5) and (8) at least half the shifts have the sum of $P_{\rm cost}$ and $u\sum_e (b_e^2/R^2+t_e^2)$ at most $C_c[V_s/R^3+uR^2 E_X]$. Use those shifts and the restricted coarse links. For each such choice at least half the trial draws of $h$ satisfy twice the bound (9). They have original mass at least $2^{-1-m^3}$. Since $u\delta^2/R^2\le R^{-3}$, the resulting part of the original reference has mass at least $e^{-C_c[V_s/R^3+uR^2 S]}$, and throughout it
$$
                u\sum_e |A^k_e-2Q_e|^2\le C_c[V_s/R^3+uR^2 S].
$$
Here both $X,Y$ use the same $k$, so their difference retains its exact length.

Normalize that part, retain the fresh common Haar gauge $G$, and pair its means $2uGQ$ with $uG A^k$. The numerator law is unchanged by this procedure since $G$ absorbs every fixed $k$. Lower bounding the denominator by the selected part costs the inverse square of its mass. Joint convexity of $p^3/q^2$ and the identical-covariance Gaussian integral then cost at most the maximum of $\exp(3u\sum_e|A^k_e-2Q_e|^2)$ there. This proves (4). No new likelihood chosen from $X$ is substituted into (3).

Finally [AT97c (3)](arithmetic97c.md) gives $\log E_\nu e^{\beta S/4}\le C V_s$ since these are distinct actual plaquettes on one ordinary circle. By convexity the log moment at $z\in[0,\beta/4]$ costs at most $C V_s z/\beta$. For $c\le u\le c_1\beta$ take $R$ the largest dyadic integer at most $(\beta/u)^{1/5}$. At large $\beta$ it fits since $s\ge\beta^{1/3}$. With $c_1$ sufficiently small, $C_c uR^2\le\beta/4$. Inserting (4) in (3) costs $C V_s(R^{-3}+uR^2/\beta)$, giving (1). Use EH98 for $u\le c$, $u>c_1\beta$ and bounded $\beta$ by increasing constants. At zero the integral and conditional entropy vanish.

**Decision.** This bound is uniform in period. At fixed coupling one can make its density arbitrarily small by choosing a small starting precision. It has no decay in $B$ at any fixed positive precision. A rate needs the spatial interaction to control the opposite-seam signal at decreasing precisions. [NL99](control99.md) excludes using just the temporal convolution and a single successful terminal estimate in that step.

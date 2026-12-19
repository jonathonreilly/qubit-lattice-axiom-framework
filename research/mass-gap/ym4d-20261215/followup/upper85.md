# QU85. Matching the four-row divergence by moving the paired bridges

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof pending independent review.

Use [QL85](lower85.md), including $d\ge2$ fixed, $s\ge\lceil\log^2\beta\rceil$ and the same spatial boxes. Then
$$
 \boxed{\qquad \lim_{\beta\to\infty} L_h/s^3=6\int f_h
                      \quad (0\le h<\infty).\qquad}                \tag{1}
$$
Consequently the entire positive measure of [CI62 (1)](circle62.md) in the scaled time variable converges weakly as finite measures on $[0,\infty)$,
$$
 \frac{12}{\beta}\,j(h/\beta)\,dh\ \Longrightarrow\
                  -6\,d_h\!\left(\int f_h\right).                 \tag{2}
$$
In particular there is no escaping positive mass at scaled time infinity **in this order**. For $h>0$ we prove the upper by a change of variables in a joint experiment. An upper bound in probability on typical paired-law observations would not suffice.

## 1. A reference on the same four displays

Write $\mathbb P$ for the full pair of ordinary short circles with four heat displays. Let $\mathbb R$ instead start with the four **clean long** pins, then draw exactly the short-circle bridges given those pins, and add the same independent heat. Thus
$$
   D_{\rm KL}(\mathbb R\Vert\mathbb P)=L_0,\qquad
             \mathbb R_{\rm display}=U_h .
$$
Read the paired bridges as two copies from row 0 to 1 and two from 2 to 3, where these indices count displayed times. Each individual bridge together with its endpoints has precisely the marginal of a length-$d$ arc in the long law. This holds also with the two endpoint noises. Hence every face under $\mathbb R$ has the [H17.3](heat17.md) moment and tail bounds. For analysis we can adjoin the original long histories conditionally on the clean pins.

For an invertible change $\Psi$ of the hidden variables fixing the displays, data processing and substitution give
$$
 L_h\le L_0+
 E_{\mathbb R}\big[\Delta H-\Delta \log k-\log {\cal J}\big].       \tag{3}
$$
Here $H$ is the paired Wilson action, $k$ the product of the four heat densities, $\Delta$ means value after minus before, and $\mathcal J$ is the forward Haar Jacobian. We construct this change for each fixed band $\lambda\ge\epsilon^2$, $0<\epsilon<1$.

## 2. Fixed frames during the change

Keep **every temporal link fixed** and change only internal spatial links, including those on trees. Use the spatial tree frames of the four **noisy** rows. They stay fixed. For each bridge use frames at its interior rows obtained by propagation of the starting noisy frames along its temporal links, making the first $d-1$ temporal steps identity. At the last step the temporal links are a common root value times small deviations, with the endpoint still in its own noisy tree frame. Denote the adjoint of the root value by $O$. Root frames of the spatial trees are always identity. These choices depend only on the fixed variables. They preserve Haar on the internal spatial links.

Use scaled exponential coordinates $z$ of **all** these spatial links in the fixed frames. There is no tree constraint in this chart. Let $q_i$ denote the transverse band of the clean pin coordinates and $y_i$ that of the noisy pin logs. In each box choose rotations $R_i$ from row $i$ to row zero, with $R_0=I$, using only the displays. We require two facts in volume-averaged mean square.

* They approximate the actual long temporal root transports up to $o(1)$.
* Each of the four short bridges from $i$ to $j$ satisfies $R_i O R_j^*=I+o(1)$ in the same sense.

For the first, take the mean of $y_0 y_i^*$ over a fixed narrower band, say $1\le\lambda\le2$, summing over spatial modes and using the three-vector entries. Divide by the mean cross covariance per colour of the aligned reference on those modes. This number stays positive by the periodic inverse at temporal distance $id$ and independence of the two noises. Take a nearest rotation (a measurable choice by finite nets with vanishing mesh also suffices). Indeed QL85 §1 gives averaged first-norm convergence of this empirical matrix to the corresponding Gaussian one in true transported frames by Cauchy–Schwarz. Its Gaussian variance is $O_{d,h}(1/V)$ by independent modes. Projection to bounded rotations gives the claim. For the second apply the **two-row** version with rows $i,j$ to each bridge separately by the exact marginal in §1. The same estimate applied on the original long arc gives the same measured rotation for that pair. In particular the product of the two long transports from zero gives that relative rotation, with the first inverted. This argument never gives the change access to the original long histories.

Here are additional chart details. On each box the scaled norms of the spatial logarithms and of the last temporal deviations are bounded in every fixed moment by a polynomial in $l$ at each link. For a pin, compare its link to the noisy gauged link by the heat chord, using the same frames. Through an interior bridge each gauged spatial link changes by a single face chord per step until the last temporal transition. At the last transition move a temporal link back to the root along a spatial tree path, using the incident temporal faces and the two rows of spatial links. These triangle inequalities give the claimed bounds. If all internal face and noise chords are at most $\beta^{-1/2+1/64}$ the corresponding scaled bounds are at most $C_d l^3\beta^{1/64}$ per variable. Failure in one box has probability at most $C_{d,h}V e^{-c_{d,h}\beta^{1/32}}$ by §1 and QL85. In the displayed frames $q_i$ differs from the clean tree value of QL85 by a vanishing squared error per site. The first-order change is a gradient annihilated by $\Pi$, with remaining terms bounded by a polynomial in $l$ times $\beta^{2/64-1/2}$ on this event, as in QL85. The same estimates at any fixed moment follow using the exceptional probability and the chart diameter.

It follows that in the frames aligned by $R_i$ the band pairs $(q,y)$ admit the same total squared error $o(s^3)$ comparison as in QL85 §1 to the independent-mode model
$$
      q\sim{\cal N}(0,G_U^{-1}),\qquad
      y=q+\eta,\qquad \eta\sim{\cal N}(0,2hI)
$$
with independent noise. Indeed the band norms divided by $\sqrt V$ have bounded fourth moments from the magnetic representation. This justifies multiplication by the data-dependent rotation errors. All four vectors in a mode below are in these aligned frames, with three copies for colour.

## 3. Changing the posterior

For $R=U,P$ put
$$
 C_R=(G_R+(2h)^{-1}I)^{-1},\qquad
 \mu_R=C_R y/(2h),\qquad T=C_P^{1/2} C_U^{-1/2}.
$$
On the retained modes take the affine pin change
$$
         q'=\mu_P+T(q-\mu_U),\qquad \delta=q'-q.                   \tag{4}
$$
Undo the aligning rotations to get actual shifts at each pin. Add just these transverse shifts to the spatial logs, leaving every other coordinate component unchanged. On each bridge $i\to j$ shift the interior coordinates by the corresponding Dirichlet interpolation in the common aligned frame, rotated back by $R_i^*$,
$$
        \frac{\sinh((d-k)\omega)}{\sinh(d\omega)}\delta_i
           +\frac{\sinh(k\omega)}{\sinh(d\omega)}\delta_j ,
                     \qquad 1\le k<d.                             \tag{5}
$$
Here the $\delta_i$ in the interpolation are aligned. The map on all spatial logs is triangular between pin and interior groups with determinant $\prod\det T$, counting all modes and colours. Its linear part, inverse and shifts as linear functions of $y$ have bounded operator norms at fixed inputs.

For precision about the compact chart, interpolate pin matrices by $T_t=(1-t)I+tT$ and all shifts by $t\delta$ for $0\le t\le1$, along the path from the original variables. The matrices have uniformly bounded inverses since $T$ is similar to a positive definite matrix by conjugating with $C_P^{1/4}$ and the spectra stay in a compact positive interval. Thus the time-dependent affine velocity in current variables has bounded derivative and size at most $C(|z|+|y|)$. In the current box only, disable its map if the displayed spatial log vector on the four rows of internal links, including all modes, has norm greater than $\beta^{1/32}$. Otherwise multiply this velocity by a smooth radial cutoff equal to one up to $|z|=\beta^{1/16}$ and zero beyond $2\beta^{1/16}$. Its derivative remains bounded. The flow is a diffeomorphism on each fibre and is identity near chart cuts. It implements (4)–(5) on the good event of §2 for large $\beta$. Its absolute log Jacobian is $O(V)$ globally by bounded derivative, including the Haar density ratios. On the good event it is $\sum\log\det T+o(1)$ per box by the sine Jacobian. On the exceptional event the action cost is at most $C\beta V$ for incident faces. On the moving region the log heat difference is polynomially bounded by the small-angle formula of QL85, since the displayed coordinates there are small too. Elsewhere it is zero. Thus the exceptional contribution to (3) is $o(s^3)$ without imposing any single simultaneous good event.

## 4. The cost including the other links

On the good boxes the paired action is quadratic to $o(1)$ per box on internal faces before and after the change, by the product Taylor estimate of QL85, now in fixed frames. In a mixed face the linear form is the difference of the two spatial variables in a common frame plus the spatial gradient of the temporal deviation. Every shift is transverse, so the gradient term is unchanged in the squared norm by orthogonality. Spatial curls likewise see only transverse components. In the last step replace $R_i O R_j^*$ by identity in the band terms of the **difference** of actions. This costs $o(s^3)$ in expectation by §2 and Cauchy–Schwarz. For the interior band norms use the same magnetic bound as at the endpoints, since their curls approximate the actual spatial faces with vanishing per-site error by the chart estimates. Constant colour rotations preserve all bands.

With that replacement every residual from the linear interpolation on the paired bridges is unchanged by (5). Completing the squares of the tridiagonal action, including half spatial weight per incident arc, leaves precisely the change of $\tfrac12 q^*G_P q$ summed over retained modes. Similarly the small-angle heat expansion gives for $-\Delta\log k$ the change of $|q-y|^2/(4h)$ there. The ordinary squared log-coordinate distance differs from the scaled squared group distance by $o(1)$ summed in each good box, by the same Taylor bounds.

Crossing faces also have to be kept. The expected sum of squared shifts on links incident to them is $o(s^3)$. Indeed (4)–(5) use bounded-operator linear maps on the aligned pin data, so the total mean square error in replacing their outputs by the aligned Gaussian copies is $o(s^3)$. Rotations back preserve each link length. On those copies the covariance operator of each shifted array is bounded at fixed band and $h,d$, so the restriction to $O(V/l)$ boundary links per box costs $O(V/l)$. Exceptional boxes are covered by the preceding tail estimate. Each link displacement in chord is at most its log shift divided by $\sqrt\beta$. Apply the product chord inequality to the crossing plaquettes and use H17.3 on their original chords and bounded incidence. The total expected action change on them is $o(s^3)$.

## 5. Subtracting the two divergences

Now (3) uses only bounded-operator band quadratic differences and deterministic log determinants, up to $o(s^3)$. Use the aligned Gaussian comparison of §2. In the Gaussian experiment the conditional law of $q$ given $y$ is $\mathcal N(\mu_U,C_U)$, and (4) pushes it to $\mathcal N(\mu_P,C_P)$. Thus the mean change of
$$
       \tfrac12 q^*G_Pq+|q-y|^2/(4h)
$$
minus the log Jacobian is exactly **minus** the conditional divergence averaged over $y$. By the chain rule this equals $-(f_0-f_h)$ per spatial mode and colour. Riemann summation gives
$$
       \limsup L_h/s^3
          \le 6\int f_0-6\int_{\lambda\ge\epsilon^2}(f_0-f_h).
$$
Send $\epsilon\downarrow0$ by $0\le f_h\le f_0$ and the integrable logarithm. QL85 gives equality. By monotonicity and continuity the convergence is uniform on compact $h$ intervals. Since the limit tends to zero as $h\to\infty$, (2) follows by CI62 (1) and $N=3s^3$. The statement controls integrals over heat intervals. It gives no pointwise comparison of the two posteriors and no exponential bound in physical time at fixed coupling.

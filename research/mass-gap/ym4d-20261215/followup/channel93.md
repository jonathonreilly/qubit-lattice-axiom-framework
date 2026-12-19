# AC93. An arbitrary channel on the full transported row

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [QP93](quaternion93.md) and [ER93](rate93.md) 3a23e16eb. Independent verification open.

Use their ordinary isotropic four-dimensional SU(2) Wilson torus with both clean pins $J=(X,Z)$, $n=6\ell^3$, fixed $0<\beta<\infty$, even spatial side $\ell\ge8$, period $4d$, $d\ge2$. Use $q$ for the unit quaternion transports on one arc at both pins. The half force is $a=b(J)+L(J)q$ as in QP93. Keep its normalized norms. Let $D$ be **any** further record with
$$
       \epsilon=I(q;D\mid J)/n,\qquad
       U=\|E[q\mid J,D]-E[q\mid J]\|^2.
$$
It may use all pins in selecting the observation. Only the joint law with $J,q$ matters. Uniformly over such records and both sizes,
$$
        \boxed{\qquad U\le C_\beta\sqrt{\epsilon\,\rho(1/\epsilon)} .\qquad} \tag{1}
$$
Here $\rho$ is ER93's function, with zero on the right at zero information. This also bounds the corresponding half-force gain up to $\beta^2$. For records permitted to depend on the pins, the normal derivative argument at fixed record in QP93 would not by itself prove (1).

We first prove a bound on dependence **between spatial tiles of the Gaussian output**. The label $D$ will enter only in the last step. This gives another derivation of the endpoint upper in ER93 once its spatial covariance and Gaussian estimates are available.

## 1. Two precisions and a comparison of derivatives

Subtract the known spatial shift from $a$ and write $l=L(J)q$. At given pins use two independent standard Gaussian noises and observe
$$
             B_s=\sqrt s\,l+\xi,\qquad H_t=\sqrt t\,q+\xi'.
$$
Partition the link indices deterministically into tiles $T$. Keep all the pins known in every prediction. For each output link $i$ compare prediction from all readings with prediction from just those on its tile, writing $\Delta_i z$ for the difference for target $z_i$. Use
$$
 R_z=n^{-1}\sum_i E|\Delta_i z|^2,\qquad
 K(s,t)=n^{-1}E_J D_{\rm KL}
   \left(P_{B_s,H_t\mid J}\ \bigg\Vert\ \prod_T P_{B_{s,T},H_{t,T}\mid J}\right).
$$
By Gaussian differentiation,
$$
          2\partial_s K=R_l,\qquad 2\partial_t K=R_q .              \tag{2}
$$
Indeed the divergence to a product of standard normal references minus the sum of the marginal divergences to their references is the total correlation in (2). The derivatives of those divergences are half the squared prediction norms by QP93 §3 or by subtracting the Gaussian shift costs from the signal informations. The differences of the squares give the squared prediction differences by nesting. The identities include right derivatives on the axes.

We show uniformly over the partition, for $w=s+t\le1$,
$$
                   R_q\le C_\beta R_l+C_\beta s w^{1/4}.           \tag{3}
$$
Omit **only** the $B_s$ reading on link $i$ in both predictors of that link. Use a minus superscript for these lists, varying with $i$. For each target the mean squared gain from either list over the clean pins alone, summed over $i$ and divided by $n$, is bounded by $C_\beta w$. Indeed it is at most the gain using the full two channels by nesting. They can be obtained from the full transport reading at precision $\beta^2 s+t$ by Gaussian splitting and orthogonal projection, so QP93 (1) applies with no exterior.

The two minus likelihoods at fixed raw arc and other pins have no dependence on $x_i$. This uses removal of the spatial shift at **every** link. Fix the other pins and the larger minus list and compare the two corresponding forward mixtures as functions of $x_i$. The law of $x_i$ given the larger list has the bounded upper and lower densities used in QP93 §2. Applying its radial comparison to these two mixtures gives
$$
                      R_q^-\le C_\beta R_l^- .
$$
Here $R_z^-$ is the same sum with the two minus lists for each link. No variation of a tangent channel at the varied link was made.

## 2. Restoring the omitted reading

For either minus list let $h_i$ be the predicted $q_i$ minus its prediction from the pins alone. In a varying link frame,
$$
 D_i h_i=\operatorname{Cov}(q_i,l_i\mid J,\text{minus list})
                                -\operatorname{Cov}(q_i,l_i\mid J).
$$
The list is held fixed in the derivative. The second individual derivatives of $h_i$ and the single-link log derivative of its conditional pin density are bounded by $C_\beta$, since the link enters each mixture by just its unit-transport exponential. Integrate the first derivative square by parts and sum. By the previous gain bound and Cauchy,
$$
       n^{-1}\sum_i E|D_i h_i|_{\rm HS}^2\le C_\beta\sqrt w .
$$
This proof uses the actual law for each list separately. Multiplication on the left by $L_i$ gives the same estimate on the change of $\operatorname{Cov}(l_i,l_i)$.

For $z=q,l$, adding the omitted reading at link $i$ up to precision $s$ increases its predicted square by the integral from zero to $s$ of the expected square of the corresponding covariance with $l_i$. At a partial precision $r$ this expected square differs from its value at zero by at most $C_\beta\sqrt r$. In fact the additional information on the unit link given the list is at most $C_\beta r$ by comparison with centered Gaussian noise. The covariance is a bounded Lipschitz function of that one-link posterior in total variation, so use Pinsker and Jensen. The square of the bounded covariance at zero differs in mean from the clean square, on average over links, by $C_\beta w^{1/4}$ by the last display. In the difference of the two increases the clean squares cancel. As differences of predicted squares equal the prediction error between nested lists,
$$
                  |R_z-R_z^-|\le C_\beta s w^{1/4}.
$$
This proves (3). In particular the cost of restoring the reading has a higher order than $s$ when $w$ is small.

Take $C_0\ge1$ at least the coefficient of $R_l$ in (3). Integrate (2) along $(s,t)=(C_0(h-v),v)$ for $0\le v\le h$, $C_0 h\le1$. We obtain
$$
                   K(0,h)\le K(C_0 h,0)+C_\beta h^{9/4}.         \tag{4}
$$
This compares two dependencies, each conditional on the original clean pins. It applies to the same fixed partition at every point of the segment.

## 3. The cost for spatial tiles

For $h>0$ small take tiles of spatial side between $R$ and $2R$, $R=\lceil h^{-1/24}\rceil$, including both ends, or one tile if necessary. Set $\Sigma=\operatorname{Cov}(a\mid J)$. There is a deterministic translate of this partition for which the squared norm of its off-block part is at most $C_\beta\omega(h)$, where
$$
                 \omega(h)=\rho(1/h).
$$
Indeed, averaged over translations, points at distance at most $\sqrt R$ are separated with probability at most $C/\sqrt R$. Use the uniform bound on $\|\Sigma\|^2$ and the far estimate of ER93 at $\sqrt R$. Here and below we use the slack in ER93 (6). Specifically its four conclusions in (1) and its Gaussian estimate remain true with $c_*$ replaced by any fixed $c'<2c_*$, since their proof bounds the stage errors by $\exp(-2c_*(\log\log R)^2+O_\beta(1+\log\log R))$ for **any fixed positive power** of $R$ in the stage selection. Thus arguments changed by fixed positive powers and constant factors fit the stated $\omega(h)$, using for example $c'=3c_*/2$ first. This step would not follow by bounding ratios for fixed powers with no slack.

The number of links in a tile is at most $B=C h^{-1/8}$. Use $S$ for the block diagonal part of $\Sigma$, $\sigma=\|\Sigma\|^2$, so that $\|S\|_{\rm op}\le C_\beta B$ pointwise. At precision $r$ the summed tile gains for $l$ over the pins, divided by $n$, are at least
$$
          r\|S\|^2-C_\beta r^2 B .
$$
Test the centered predictions against $\sqrt r S$ times the centered readings and use twice the inner product minus the squared test norm. The linear coefficient is $\|S\|^2$ and the quadratic cost is $E\operatorname{tr}S^3/n\le C_\beta B\sigma$. The full gain through $C_0h$ is at most $r(\sigma+C_\beta\omega(h))$ by ER93's Gaussian estimate, with the known shift removed. Subtract the tile gains and integrate (2) on the tangent axis. With (4) this gives
$$
          \boxed{\quad K(0,h)\le C_\beta h^2\omega(h) .\quad}       \tag{5}
$$
The comparison includes the normal components. It does not charge the extensive Gaussian shift cost for each tile.

## 4. The unrestricted label

Put $V=\operatorname{Cov}(q\mid J)$ and let $L_0$ denote its block diagonal part on the partition above. By QP93 (2), $\|L_0\|^2\le C_\beta$, and $\|L_0\|_{\rm op}\le C B$ pointwise. Let $A(r)$ and $A_D(r)$ be the full quaternion gains from $H_r$ alone and from $D,H_r$, both measured against $E[q\mid J]$. Generate the new Gaussian noise independently of everything including $D$. Gaussian differentiation and data processing give
$$
              \int_0^h(A_D(r)-A(r))\,dr=2I(D;H_h\mid J)/n
                                      \le 2\epsilon .              \tag{6}
$$
For the upper on the unlabelled integral, subtract the summed tile gains as in (2). Their difference integrates to $2K(0,h)$. Each tile gain starts at zero and its derivative is its expected posterior covariance square. On a tile of at most $B$ links its prior covariance has Frobenius norm at most $B$. Changing the tile law by total variation $v$ changes the covariance by at most $C Bv$ in that norm, using $|q_T|\le\sqrt{|T|}$. More precisely the change in the squared norm is at most $C |T|^2 v$. The expected total variation is at most $C\sqrt{r|T|}$ by the shift comparison and Pinsker. Sum over tiles, divide by $n$ and use (5) to obtain
$$
  \int_0^h A(r)\,dr
       \le \tfrac12 h^2\|L_0\|^2
           +C_\beta h^2(\omega(h)+B^{3/2}\sqrt h).
$$
For the other direction, set $P=\operatorname{Cov}(E[q\mid J,D]\mid J)$, so $E\operatorname{tr}P/n=U$. First use the labelled mean. Predict its residual from $\sqrt r L_0(H_r-\sqrt r E[q\mid J,D])$. The mean residual covariance given $J$ is $V-P$. The same linear test as in §3 gives
$$
 A_D(r)\ge U+r\|L_0\|^2-2r(L_0,P)-C_\beta r^2 B
             \ge (1-CrB)U+r\|L_0\|^2-C_\beta r^2B .
$$
The quadratic cost uses $0\preceq V-P\preceq V$. In (6) the leading tile terms now cancel. For small $h$, $h B$ and $B^{3/2}\sqrt h$ are smaller than $\omega(h)$, so
$$
                  U\le C_\beta(\epsilon/h+h\omega(h)).
$$

To optimize with the exact $\rho$ in (1), take $h=\sqrt{\epsilon/\rho(1/\epsilon)}$. In the preceding proof of (5) and the unlabelled upper, keep $3c_*/2$ in the error at $1/h$ by starting with $7c_*/4$ in the spatial and Gaussian estimates. Then this error is bounded by $C_\beta\rho(1/\epsilon)$ since $\log\log(1/h)=\log\log(1/\epsilon)+O(1)$ as $\epsilon\downarrow0$. This proves (1). When the information per link is bounded away from zero use the bounded signal. At zero use conditional independence.

In particular at $D=Y$ the two end transports are conditionally independent given $J,Y$, so their joint information about $Y$ given $J$ is bounded by the sum of the two separate informations, at most $n\delta$ in ER93. This yields its first bound also for the four-coordinate prediction, using just the **unrestricted** version of its spatial and Gaussian estimates. A label on only one end can instead use just that end's information if the extra end is discarded throughout, or by drawing the label from its conditional law given the pins and the target end alone, preserving its target joint law. The gain in (1) remains a clean-pin result. Neither (4) nor (6) starts an evolution from a positive duration of pin heat.

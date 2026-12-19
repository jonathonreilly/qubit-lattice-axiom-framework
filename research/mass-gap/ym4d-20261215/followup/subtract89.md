# GS89. Subtracting the response inside the boxes

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument from 0a2c75ff4. Independent verification open.

Use the finite [JP88](joint88.md) joint pins $J=(X,Z)$ on the ordinary four-dimensional SU(2) Wilson circle, $s\ge8$ even, $4d$ time layers, $d\ge2$, $0<\beta<\infty$ fixed, Haar probability and log weight $\beta$ times each real half trace. The two open arcs $A,C$ are iid conditional on $J$. Under this law $Q$ write $a,c$ for their half forces at **both** ends, $F=a+c$, $m=E[a\mid J]$, $\Sigma=\operatorname{Cov}(a\mid J)$. Use JP88 invariant frame derivatives and its norm, with expectation and division by $n=6s^3$ including for matrix squares. Write $\sigma=\|\Sigma\|^2\le C_\beta$. Use $[T]=E\operatorname{tr}(T)/n$ and use inner products for normalized expected contractions.

At the pins add $Y=\sqrt r(a-m)+\xi$ with independent standard real Gaussian noise. Put
$$
       A(r)=\|E[a\mid J,Y]-m\|^2,\qquad M_r=\operatorname{Cov}(a\mid J,Y).
$$
We prove the following **linear dependence on the squared error** $e$ of a coarser approximation described below. With $B$ its size bound and $0<r\le1$,
$$
 \boxed{\quad |A(r)/r-\sigma|+
          \frac1r\int_0^r\|M_q-\Sigma\|^2\,dq
          \le C_\beta (e+B^{30}r^{1/4}).\quad}                      \tag{1}
$$
Here $M_q$ uses the actual observation at $q$. In particular this controls the square **before** averaging the Gaussian readings. The leading coefficient in the upper estimate matters when this estimate is iterated. A bound by a constant, or charging the entropy twice without subtracting the response inside the boxes, loses that feature.

## 1. Inputs to the estimate

Use a convex combination $g$ of the [BX88](boxes88.md) hidden predictors, as extended in JP88 §1. Each is the prediction of $a$ given $J$, a deterministic exterior record on $A$, and local Gaussian readings, then averaged over the added noises **at the actual arc**. Let $v(J)$ be a smooth plane function. Put
$$
 u=g-v,\quad H=\operatorname{div}u+F\cdot u,\quad
 \Gamma=\operatorname{Cov}(g,a\mid J),\qquad
 e=\|u\|^2+\|Du\|^2+(\Gamma,\Sigma).
$$
Each summand of $\Gamma$ before weighting is the covariance of a conditional mean, hence $0\preceq\Gamma\preceq\Sigma$. Each deterministic record contains a common deterministic exterior $G$, itself from such a box partition. The deterministic partitions are nested, each smaller hidden box lying in a larger one. Conditional on $J,G$ the remaining variables form independent blocks. Each random coordinate of $a$ belongs to one block, as in BX88. Group the scalar force coordinates by these blocks and put any determined coordinates in singleton groups. Use corresponding records on $C$. Let
$$
 b=E[a\mid J,G],\quad V=\operatorname{Cov}(a\mid J,G),\quad
 \Gamma_*=\operatorname{Cov}(b\mid J),\quad L=E[V\mid J]=\Sigma-\Gamma_*.
$$
Then $0\preceq\Gamma_*\preceq\Gamma$ by nested projection, $L$ is block diagonal, $\|\Sigma-L\|^2\le e$, and $0\le\sigma-\|L\|^2\le2e$. Use $b_C,V_C$ for the reflected versions.

Take $B\ge2$ bounding the number of scalar coordinates in a block, and in the pin neighborhoods of any one output of $a,b,g,v$ or any one posterior covariance entry in a block, with the same bound on reverse incidence for vectors. Increase $B$ to include the total number of pin coordinates used by all these functions for outputs within any one block. Each of the first three individual derivatives and each entry is bounded by $C_\beta$, using BX88 §1 and differentiation of conditional integrals. Use partitions for which all smaller hidden blocks refine the larger ones, so a random transport in a larger block uses no hidden variable of another such block. In particular $\|L\|_{\rm op}\le C_\beta B$ pointwise. For a deterministic record, $Db=E[Da\mid J,G]+V$ by differentiation. Write $\bar V$ for the convex average of the **posterior** covariance matrices for the records used in $g$, averaged back over their Gaussian noises at the actual arc. We will use
$$
               \|\bar V\|^2\le \sigma+C_\beta e+\eta.              \tag{2}
$$
For generality add $C_\beta\eta$ to the right of (1) if (2) requires $\eta>0$. Section 5 bounds this extra error by a power of the largest input precision. Constants here and below are independent of the number of terms in the convex combination.

## 2. A coupling and its entropy

Let $P$ on $J,A,C$ have the original pin marginal. First generate $Y$ conditional on $J$, then draw two independent arcs from the posterior given $J,Y$. Thus each one-arc marginal with the pins stays unchanged. Denote the two centered forces by $a_0=a-m,c_0=c-m$. In particular
$$
 E_P a_0\cdot c_0/n=A(r),\qquad E_P H/n=T:=E_P[(g-m)\cdot c_0]/n .
$$
Here $E_Q H=0$ by integration by parts. From [GP88 §1](gaussian88.md) we have $A(r)\le C_\beta r$, $A'(r)=\|M_r\|^2$ and the output divergence per link to standard Gaussian given the pins is $K(r)=\tfrac12\int_0^r A(q)\,dq$. Testing against $\sqrt q\, L Y_q$ and using $2(x,y)-\|y\|^2\le\|x\|^2$ gives
$$
     A(q)\ge q(\sigma-e)-C_\beta q^2 B^2 .
$$
We claim
$$
       D(P\Vert Q)/n\le r A(r)-r^2\sigma/2+
                                      C_\beta r^2(e+B^3r).        \tag{3}
$$
In fact retain $Y$ in the pair law. Relative to $Q$ times a standard Gaussian with density $\phi$, the log density is
$$
 \sqrt r\,Y\cdot(a_0+c_0)-r(|a_0|^2+|c_0|^2)/2-\log(p_J(Y)/\phi(Y))
$$
with $p_J$ the output density. Change the comparison Gaussian given the pair by the normalized tilt
$\exp(\sqrt r\,Y\cdot(a_0+c_0)-r|a_0+c_0|^2/2-rY^\top L Y/2)$.
Project away $Y$. The resulting upper bound is
$$
 r A(r)-K(r)+\tfrac r2[I L+r\Sigma L]
 -\tfrac1{2n}E\log\det(I+rL)
 -\tfrac{r^2}{2n}E_P (a_0+c_0)^\top L(I+rL)^{-1}(a_0+c_0).
$$
The last three terms total $r^2(\|L\|^2/4-(L,\Sigma)/2)+O_\beta(B^3 r^3)$. Indeed the shared posterior means contribute at most $C_\beta B A(r)$ inside the last normalized quadratic form, and the resolvent replacement costs $C_\beta B^2 r$. Use the scalar Taylor bound on the nonnegative spectrum. The coefficient is $(-\sigma+\|\Sigma-L\|^2)/4$. The lower bound on $A(q)$ handles $K(r)$ and proves (3).

## 3. The block subtraction in the reverse inequality

Set $K_*=(a-b)\cdot(c-b_C)$. Under $Q$ given the pins and both deterministic exteriors this is a sum of independent centered block terms. Its conditional second moment is $\operatorname{tr}(V V_C)$. Under $P$ its expectation is a square of posterior means. Testing it against $\sqrt r L Y$ as above, now using $E[(a-b)a_0^\top\mid J]=L$, gives
$$
              E_P K_*/n\ge r\|L\|^2-C_\beta r^2 B^2.              \tag{4}
$$

We give details of the posterior estimates needed when moving this test in $J$. In this section hats denote prediction given $J,Y$. A block conditional expectation at fixed $J,G$ changes under $Y$ by at most $C_\beta B^2\sqrt r$ in second norm per bounded entry of a block test. Indeed the extra log weight in that block has oscillation bounded by $C_\beta\sum_{i\ {\rm in\ block}}(\sqrt r |Y_i|+r)$, and the change of a bounded mean is bounded by a constant times this oscillation by interpolation. This holds also for functions of other blocks times one block residual, by conditioning and independence. Constants in entry estimates here use ordinary unnormalized scalar second norms.

Let $M^\square$ be $M_r$ restricted to diagonal blocks, and $W=\widehat V$. Write $D_*$ for the conditional mean given $J,Y$ of the block diagonal posterior covariance of $a$ given $J,Y,G$. Then $0\preceq D_*\preceq M^\square$, and $\|W-D_*\|\le C_\beta B^3\sqrt r$. Moreover
$$
                \|M^\square-\Sigma^\square\|
                                 \le C_\beta B r^{1/4}.            \tag{5}
$$
Here is the local regularity argument. For a single link $j$, omit its three observations, keeping the others. Subtract all known shifts first, so each retained reading measures just the temporal force in its own frame. The remaining likelihood at fixed other pins has no dependence on $J_j$ at fixed arc. The cost in squared mean for any bounded force entry, product of two entries, or derivative entry of restoring this reading is $O_\beta(r)$ by the oscillation bound. The change of the three means at $j$ from the prior with the reading omitted has expected squared size at most the full gain there by projection. This bounds also the radial change by [RC76 §§1–2](recovery76.md). Indeed the two functions of $J_j$ are unit-transport exponential integrals with the other readings in the mixing weight of the first. The second arc is unchanged. The proof uses just probability mixing measures, the one-link density comparison and the normal derivative bound there. Therefore the change of the mean of $Da$ has squared norm $O_\beta(r)$, since only the on-link temporal part varies.

For each $i,j$ in one block, differentiate the difference of the two means at $i$ in direction $j$ while that reading is omitted. This gives the difference of the means of $D_j a_i$ plus the covariance difference in column $j$. The second derivative of the difference is bounded, as is the conditional pin score in this direction. Integration by parts bounds the expected first derivative square by $C_\beta$ times the scalar second norm of the mean difference at $i$. Summing with at most $B$ partners and using $A(r)\le C_\beta r$ gives (5) after restoring the omitted readings. This argument uses the joint law with the retained readings, with their known shifts already removed.
Consequently
$$
 E_P\operatorname{tr}(V V_C)/n=\|W\|^2\le \sigma+C_\beta B^5r^{1/4}. \tag{6}
$$

We also need $|E_P u\cdot D K_*|/n\le C_\beta(e+B^{10}r^{1/4})$. In the derivative hitting $a-b$, use the conditional independence given $J,Y$, the entry bounds, and $\widehat{c-b_C}=O_\beta(B^2\sqrt r)$ per entry in second norm. For the derivative hitting $c-b_C$, its conditional matrix mean equals $-W$ up to $O_\beta(B^2\sqrt r)$ per active entry, by the formula for $Db_C$ and the block observation bound for $Dc$. The other factor contracted against $W$ is the diagonal-block part of $\widehat{(a-b)u^\top}$.
At given $J,G,Y$ replace the posterior in the active block by the law before $Y$. Each output of $u$ in this block uses only its own hidden block and given data, by nesting. The restored conditional matrix is
$$
 U_G=E[(a-b)u^\top\mid J,G].
$$
It is block diagonal and positive semidefinite. For each term in $g$, condition in both orders on its full record including its generated readings. The result is the covariance of its posterior mean conditional on $J,G$, since that record includes $G$. In particular $E[U_G\mid J]=\Gamma-\Gamma_*$. The entry errors cost $O_\beta(B^2\sqrt r)$ as above. Thus the absolute main term is bounded by
$$
 (W,\widehat{U_G})\le (M^\square,\widehat{U_G})+C_\beta B^5\sqrt r
 \le (\Sigma,\Gamma-\Gamma_*)+C_\beta B^5 r^{1/4}.
$$
Use (5) and $\|\widehat{U_G}\|\le C_\beta B$. This proves the required derivative estimate. In particular we did not replace the two posterior matrices by independent samples from the clean law.

Flow the pins for time $4r$ with velocity $u$, at fixed arcs. Use the log change of the $Q$ density plus the log Jacobian, **plus** $rK_*$ at the moved point minus its log normalizer conditional on both exteriors and the moved pins under $Q$. The exponential integrates to one by substitution. The flow term has $P$ expectation per link
$$
       4r T + 8 r^2 E_P(u\cdot DH)/n+O_\beta(B^6r^3).
$$
Under $Q$ the second expectation divided by $n$ is $-E_Q H^2/n\ge-C_\beta e$ by weighted divergence as in CT88 §2. The changing terms are $c\cdot(Du)u$ and $u\cdot(Dc)u$. The change of the first costs $C_\beta B\sqrt r$ after division by $n$, using $A(r)\le C_\beta r$ and the unchanged first marginal, the second costs $C_\beta\|u\|^2$ by bounded operator norm. Expand the conditional log normalizer blockwise to $r^2\operatorname{tr}(V V_C)/2$. The per-link remainder including moving that coefficient is at most $C_\beta B^6r^3$. Each block summand is bounded by $C_\beta B$, its third cumulant at any tilt by $C_\beta B^3$, and a derivative of the variance sum costs at most two block indices and one velocity sum per block. The second directional derivative of $K_*$ and the second flow derivative of $H$ likewise use at most four free neighborhood sums per output, with bounded entries. Thus (4), (6) and the derivative estimate yield by entropy
$$
             D(P\Vert Q)/n\ge 4r T + r^2\sigma/2
                                -C_\beta r^2(e+B^{12}r^{1/4}).     \tag{7}
$$

## 4. Recovering the full gain

For each term of $g$ let $\mathcal B$ denote its full record, generated independently of $\xi$ given $J,A$. Write $b_{\mathcal B},V_{\mathcal B}$ for the corresponding mean and covariance before adding $Y$. Given $J,\mathcal B$ the blocks for this record are independent. Expanding the extra likelihood within each such block gives
$$
 E[a-b_{\mathcal B}\mid J,\mathcal B,Y]
        =\sqrt r\, V_{\mathcal B}Y+O_{L^2,\beta}(B^4 r)
$$
per scalar entry. The linear term from the quadratic penalty is $O_\beta(Br)$ and the second derivative along the likelihood interpolation is bounded by a constant times the squared oscillation, whose second norm costs $O_\beta(B^2r)$. Replace $Y$ on the right by $\xi$ **inside** the subsequent conditional expectation at cost $C_\beta Br$. Condition down to $J,Y$, averaging over the original records at the actual arc before that projection. We obtain
$$
 \|\widehat{a-g}\|\le\sqrt r\,\|\bar V\|+C_\beta B^4 r
$$
by independence of $\xi$ before projection. Thus $A(r)-T\le\sqrt{A(r)}\|\widehat{a-g}\|$. Using (2), $\|\bar V\|\le C_\beta B$ and twice the product bounded by the sum of squares gives
$$
   A(r)-r\sigma\le 2T+C_\beta r(e+\eta+B^{10}\sqrt r).
$$
Combine with (3) and (7), which give $4T\le A(r)-r\sigma+C_\beta r(e+B^{12}r^{1/4})$. This proves the first estimate. For the second use $E[M_q\mid J]=\Sigma-P_q$, where $P_q$ is the covariance of the posterior prediction given $J$, $0\preceq P_q\preceq\Sigma$, $[P_q]=A(q)$. Then
$$
  (\Sigma,P_q)\le C_\beta B q+\sqrt e\,\sqrt{(\Sigma,P_q)}
$$
by splitting at $L$. Expand the square and integrate $A'(q)$ to finish (1).

## 5. Paying for (2)

For a summand of $g$ use force precision in $[\epsilon,2\epsilon]$ and transport precision in $[\epsilon^{5/2},2\epsilon^{5/2}]$ as in [GP88 §1](gaussian88.md) with the smaller second interval. Assume its exterior obeys GP88 (2). Choose the pair by averaging so that
$$
      \|V_{\mathcal B}\|^2+\epsilon^{3/2}
          \|\operatorname{Cov}(a,q_{\rm tr}\mid J,\mathcal B)\|^2\le C_\beta,
$$
where $q_{\rm tr}$ denotes the unit temporal transports. This follows by integrating (3) there in each precision and using the $O_\beta(\epsilon)$ value bound. Later we will require a sharper first term. In GP88 (7) the last two derivative corrections therefore have combined norm $O_\beta(\epsilon^{1/4})$. By the single-link argument before (5), the change in the prediction of $Da$ from that at $J$ alone has norm $O_\beta(\sqrt\epsilon)$. Here omit the three force readings at the varied link, keep the exterior and all transport readings, and apply RC76 to this pin-independent likelihood after the same known shift removal. The bound for restoring the three readings still holds. Thus for the largest input scale $\epsilon_0$,
$$
        \|\bar V-(Dg-E[Da\mid J])\|\le C_\beta\epsilon_0^{1/4}.
$$
Differentiating the exact mean gives $E[Dg\mid J]=Dm-\Gamma$ and $Dm=E[Da\mid J]+\Sigma$. The component of $Dg$ orthogonal to pin functions has squared norm at most $\|Du\|^2$. Therefore $\|Dg-E[Da\mid J]\|^2\le\|\Sigma-\Gamma\|^2+\|Du\|^2\le\sigma+e$. This verifies (2) with $\eta=C_\beta\epsilon_0^{1/4}$, using also the uniform bound on $\|\bar V\|$ from the chosen precisions.

The result concerns an auxiliary observation at the exact pins. The two actual halves cease to be independent at the noisy displays. In particular (1) alone cannot be restarted at an arbitrary time of pin heat.

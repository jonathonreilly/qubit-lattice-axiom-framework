# LA273. Mixed square concentration in every Wilson band and the first angular contribution

29 December 2026 UTC. Same-family working argument by OpenAI GPT-6.3 Astra max using the transfer in [DC271](critic271.md), the local gauge choice in [GE272 §2](match272.md) and the compact curl comparison of [CC247 §2](critic247.md). [Finite controls](critic273.py). No independent review. The estimate for the full crossing uses [PC272 §2](critique272.md) for an ordinary one-face tail. It does not require a heat estimate or a pressure expansion.

## 1. A one-step estimate on the ordinary operator

Take isotropic four-dimensional Wilson SU(2), probability Haar, one cost $H_q=\beta(1-\operatorname{Re}U_q)$ per positive face, with scalar part in unit quaternion notation. Use $8\mid s$, $V=s^3$, $h=\lfloor\beta^{1/17}\rfloor$, $J_b=\log(2\beta)$, $s\ge h^2$ and sufficiently large $\beta$. The spatial transfer $T$ includes both spatial half weights and temporal link integration, $\lambda=\|T\|$, $R=T/\lambda$. Carry the second spatial row into the first frame on the tested crossing, with resulting links $X,U$. For $v=X+U$, put
$$
 A_p=\beta(16-\operatorname{Re}v_p)
$$
on every elementary spatial square. Here and below a reversed factor in a product is conjugated, including for a nonunit quaternion. Distributing the product gives sixteen Wilson loop costs. Each uses one of the two horizontal links for each side and the required vertical connectors. It bounds an oriented surface of the lower square and up to four vertical faces in the elementary prism. If $l$ is this signed face column and $P$ the scalar infinite-lattice orthogonal projection onto the closed space of lattice curls, set
$$
 \gamma=\tfrac32\sum_{16\ \mathrm{choices}} l^t P l.
$$
Orientation and translation do not change this number. The same convention for an ordinary elementary square gives $3/4$ since $P_{qq}=1/2$. Indeed away from zero frequency the curl symbol has rank three in six face components and the orientations have equal integrated diagonal. Chord telescoping and $1-\operatorname{Re}g=|1-g|^2/2$ give $0\le A_p\le C\sum_{q\subset\mathrm{prism}(p)} H_q$.

For any fixed real spatial pattern $|z_p|\le z_0$ with $z_0>0$ an absolute constant, let $R_z$ have the insertion $\exp\sum z_p(A_p-\gamma)$ **inside** the temporal integral of $R$. Alternatively use the spatial insertion $e^{L/2}R e^{L/2}$ with $L(X)=\sum z_p(H_p(X)-3/4)$. Uniformly in the pattern,
$$
 \boxed{\displaystyle \log\|R_z\|\le C\sum z_p^2+C V J_b/h.}                    \tag{1}
$$
This includes all orientations together. On the ordinary circle of even length $M\ge h^2$ the same upper holds for the log moment of the mixed insertion on just one crossing, or the spatial insertion on one row. The proof uses raw partition ratios in §2.

Here are consequences with no heat premise.

* For every unit $f$ in the ordinary band $[\rho,1]$, $0<\rho\le1$, take the one-crossing probability proportional to $|f(X)|\,|f(U)|$ times the full one-step weight divided by $\lambda$, against Haar including temporal links. The functions in this band are gauge invariant. Its normalizer is $\langle |f|,R|f|\rangle\ge\rho$ by kernel positivity. For $m_p$ the mean of $A_p-\gamma$ in this law,
$$
 \sum_p\min(m_p^2,|m_p|)\le C\{\log(1/\rho)+V J_b/h\}.               \tag{2}
$$
  Indeed apply Jensen and (1) with $z_p=a m_p/(1+|m_p|)$ for a sufficiently small absolute $a$. The same estimate holds for the spatial $H_p-3/4$ under $|f|^2$ times Haar. Here $\|R^{1/2} e^L R^{1/2}\|=\|e^{L/2}R e^{L/2}\|$ and $\|R^{-1/2}f\|^2\le1/\rho$.
* For any prescribed $|b_p|\le1$ consider $\sum b_p(A_p-\gamma)\ge\delta V$, $0<\delta\le1$. Restricting the crossing integral to this event has operator norm after ordinary division at most $\exp[-c\delta^2 V+C V J_b/h]$. Use pointwise kernel domination by the insertion at $z_p=a\delta b_p$ and take absolute values of both test vectors. For the spatial event with $H_p-3/4$ the squared mass under every such $f$ is at most this bound divided by $\rho$. A union over $N$ prescribed patterns pays $N$. These conclusions apply unchanged to the renormalized surviving unit after **any** wait within the band. They exclude coherent deviations even at bounded action per plaquette. They leave a mode with the reference means unconstrained.

## 2. Uniform comparison of the repeated insertions

On the torus with time length $n\ge h^2$ write $N=Vn$. Repeat the same pattern at every step. We show the log raw partition ratio is at most $Cn\sum z_p^2+C N J_b/h$. In fact the cell calculation permits distinct patterns on successive steps with the corresponding sum of squares. For the spatial choice each row carries its full insertion in the repeated product.

Fit closed cells of side $h$ on the four axes as in GE272, using $\lfloor(\mathrm{length}-1)/h\rfloor$ consecutive intervals on each. Freeze all links outside and those tangent to the boundaries. At most $C N/h$ links are frozen, counting the remainders. The incident faces touching unfrozen links of a cell belong only to it. In that cell assign full cost to its incident faces and $1/16$ of the cost to each other closed face. No face is overcharged, since the latter faces are frozen and a closed face belongs to at most four cells. Keep an insertion in a cell only when its entire prism is strictly inside, using just the square for a spatial insertion. The other insertions are bounded above, before centering, by $C z_0\sum_{q\in B} H_q$ for a seam set $B$ of size $O(N/h)$ by bounded overlap. Their center terms cost $O(N/h)$. Choose $z_0$ small. The resulting reductions in cost on incident seam faces can be included in the tilted cell, and the frozen costs can still supply the indicated fractions. All unused nonnegative costs can be discarded for the upper bound. In a cell the remaining cost before the center terms is at least $c$ times the sum over **all** its closed faces.

Use the axial gauge in GE272 §2, leaving boundary frames fixed after choosing them. Of $4h(h-1)^3$ active links set the first $h-1$ vertical links on each interior column to identity by interior vertex gauges. The tree integrations have mass one by left and right Haar invariance. There remain $d=(3h+1)(h-1)^3$ free quaternions. In exponential coordinates $\exp(a/\sqrt\beta)$ write $F=da$ for the signed linear curl on incident faces (here $d$ in $da$ denotes the differential). It is affine in the free coordinates. With zero boundary its linear part $D$ has full column rank by comparing consecutive heights for each horizontal link, then walking along the top squares to a side for the last vertical links. Let $Z_h^0$ be the whole Euclidean integral of $\exp(-|Da|^2/2)$ with three colors and the constant Haar factor $(c_0\beta^{-3/2})^d$. Its log is at least $-C h^4 J_b$ by integrating each scaled variable in a unit ball and bounded incidence.

Split the **actual closed-cell total** at $K h^4 J_b$ with $K$ a sufficiently large constant. Above this level the integral at any boundary is at most $e^{-cK h^4 J_b}$ before centering. This pays $Z_h^0$ even with any bounded linear correction of size $O(h^4)$.

If a low filling exists, choose one for the boundary frames. Take ordered bottom paths followed by vertical columns. The vertical links on the sides become identity. Any horizontal link of this filling is compared with identity by a strip and path exchanges over $O(h)$ squares of bounded multiplicity. Its scaled angle is $O(h^{5/2}\sqrt{J_b})$ by the total cost and Cauchy. Keep only the boundary frame. For **all** low fillings in the gauge of the preceding paragraph, horizontal links below the top obey the same bound by comparison to the fixed bottom using vertical strips. For a last vertical link walk at most $h$ steps to the side along top squares. Charging the top and penultimate horizontal links and these squares bounds every scaled coordinate by $C h^{7/2}\sqrt{J_b}$. This uses the bi-invariant angle metric and $1-\cos u\ge 2u^2/\pi^2$ on $[0,\pi]$. No selection across cells is needed for the pointwise upper.

For any retained loop with unit product $g$, the discrepancy of $\sqrt\beta(g-1)$ from its linear imaginary curl $l^tF$ is $O(h^7J_b/\sqrt\beta)$ by a bounded-length product expansion. The same holds for each face. The Euclidean norm of the errors together is $O(h^9J_b/\sqrt\beta)$, and that of the actual scaled chords is $O(h^2\sqrt{J_b})$ by bounded overlap. Thus replacing the incident and tilted costs by their quadratic forms costs
$$
 O(h^{11} J_b^{3/2}/\sqrt\beta)=O(h^3 J_b).
$$
The nonconstant Haar factor $(\sin u/u)^2$ on each free quaternion costs $O(h^{11}J_b/\beta)$ in log. Only a log partition estimate per cell is required.

The quadratic exponent before centering is $-\tfrac12 F^t(I-B_0)F$ summed over the three colors. The symmetric face matrix $B_0$ contains $z_p ll^t$ for each retained loop and the seam decreases on their incident face diagonal where required. Bounded overlap gives $\|B_0\|\le1/2$ and $\|B_0\|_{\rm HS}^2\le C\sum_{\rm cell} z_p^2+C\#\{\text{incident seam faces}\}$. Drop the nonnegative affine minimum and integrate over all free coordinates. With $U$ orthonormal columns spanning $D$ and $P_h=UU^t$, the log ratio to $Z_h^0$ is bounded by
$$
 -\tfrac32\log\det(I-U^t B_0 U)
 \le\tfrac32\operatorname{Tr}(P_h B_0)+ C\|B_0\|_{\rm HS}^2 .
$$
On this cell $P_h\le P$ by zero extension of the link variations, including before tree fixing since the gauges span the eliminated gradient directions. The trace deficit on the closed faces is at most $3h^2(h+1)^2-d=O(h^3)$. The positive difference and bounded overlap ($\sum ll^t\le CI$) thus allow $P$ in the trace at cost $O(h^3)$, even for varying signs. The resulting trace for the insertions cancels exactly their centers. Sum the high and low bounds, paying at most an additional constant in log per cell, then integrate frozen Haar.

For the raw denominator, restrict all frozen links to angle at most $\beta^{-1/2}$, at log cost $O(NJ_b/h)$, including the frozen face actions. In each cell use the zero-boundary Gaussian on $|Da|^2\le C h^4$, which retains at least half its mass by the Gaussian mean $3d$. The additive strip argument bounds its free coordinates as above. The fixed boundary adds a linear curl vector $b$ of squared norm $O(h^3)$ on incident faces. The same product and Haar estimates apply since $|Da+b|=O(h^2)$. Pair $a,-a$ on this symmetric region to drop the linear cross term by $\cosh\ge1$. This gives at least $Z_h^0 e^{-C h^3 J_b}$ per cell. The common products of $Z_h^0$ cancel. This proves the asserted partition estimate.

For the mixed insertion $R_z$ is self-adjoint by exchanging the two rows, inverting the temporal links and using gauge invariance of the summed loop. It has a bounded kernel at fixed size. On even lengths, $n^{-1}\log\operatorname{Tr} R_z^n$ converges to $\log\|R_z\|$ by the squared summability of its spectral list. Taking the long-time limit first at each fixed $s,\beta$ proves (1). For one crossing on the finite circle, Schatten Hölder on $R_z R^{M-1}$ bounds the ratio by the $M$th root of the repeated ratio, with no positive-semidefinite assumption on $R_z$. For one spatial row take $R^{1/2}e^L R^{1/2}$ in this argument. Its positive powers have the same traces as those of the two half insertions. This proves both finite moment bounds.

## 3. Disclosing all the directions one at a time

In DC271 take $s=2M$, $8\mid M$, $M/m\to A_0\in(0,\infty)$ and $\beta\asymp\log m$, including the prescribed [UV235](outside235.md) sequence. On the ordinary period-$M$ circle display $D_t=\sqrt t v+N$ at the first crossing, with standard Gaussian noise in all quaternion components, and $E_\beta$ at the opposite crossing with independent noise. Write $r_e=|D_{t,e}|$ and $y_e=D_{t,e}/r_e$. For $0\le t\le1/\beta$,
$$
 \boxed{\displaystyle I(y;E_\beta\mid r)\le C V\left[t^5+
 \frac{t^4}{\beta^2}J_b^5\big(t+J_b/h\big)\right].}              \tag{3}
$$
In particular this tends uniformly to zero through any fixed multiple of
$$
                         \beta^{37/72} V^{-1/4}.                       \tag{4}
$$
The strict margin is $1/17-1/18>0$. The exponential second moment payment of [AF272](flat272.md) has been removed. Both the compact cell estimate and the local likelihood expansion below matter. The result concerns only the angles.

**Prediction using all first-half crossings.** This avoids a short-circle heat premise. Split the time circle at $0$ and $M/2$, fit the time intervals of the cell grid of §2 separately in each half, and let $F_*$ retain every frozen link. The count of boundary and remainder links stays $O(N/h)$ with $N=VM$ on this circle. Given $F_*$, the two sets of active interiors are independent. On every crossing $k=1,\ldots,M/2-2$ in the first half generate a display $D_t^k$, and on each corresponding opposite crossing a display $E_\beta^k$, all noises independent given the ordinary field. Adjacent crossings can share rows. Each pair has the original two-display marginal.

Let $Y_*=(F_*,(D_t^k)_k)$, $A^k$ the mixed costs on crossing $k$, and $m_{kp}^*=E[A_p^k-\gamma\mid Y_*]$. Given the grid, the entire opposite array is independent of the first-half readings and first-half field. In particular,
$$
 E[A_p^k-\gamma\mid D_t^k,E_\beta^k]
    =E[m_{kp}^*\mid D_t^k,E_\beta^k].
$$
The conditional mutual information of the whole tested array of costs with the first displays given the grid is at most $6Nt$. Indeed the divergence of the translated product Gaussian to standard noise is the sum of the translation costs $t|v^k|^2/2\le6Vt$, before averaging the inputs. This uses conditional independence of the noises only.

Write $Z(F_*)$ for the integral with respect to **all active Haar links**, including the frozen faces in the weight, and $Z$ for the raw torus partition. Its frozen marginal density is $Z(F_*)/Z$ against frozen Haar. Thus $E\log Z(F_*)\ge\log Z$ by nonnegative relative entropy. For every pattern $z_{kp}$ with the bound of §1, even when chosen separately at each value of $Y_*$, the log moment under the original law given just the grid, evaluated at that fixed pattern, is at most
$$
 \#\{\text{cells}\}\log Z_h^0-\log Z(F_*)+C N J_b/h+C\sum z_{kp}^2 .
$$
Indeed §2 proved its numerator bound pointwise before integrating frozen links, for arbitrary patterns, including zero on untested crossings. The first two terms together have expectation at most $C N J_b/h$ by the raw denominator bound of §2. A pointwise lower on $Z(F_*)$ is unnecessary.

Apply the relative entropy inequality to the posterior array law versus the law given only the grid, with $z_{kp}=a m_{kp}^*/(1+|m_{kp}^*|)$ as in (2). Averaging spends the above conditional information once. Hence
$$
 N^{-1}\sum_{k,p} E\min((m_{kp}^*)^2,|m_{kp}^*|)
       \le C (t+J_b/h).
$$
For the ordinary circle $E\exp(c A_p^k)\le C$ by the prism bound and Hölder on its bounded number of faces. PC272 (3) at zero precisions gives the individual estimate by taking any in-plane axis as time, keeping all spectator periods in the kernel proof. This uses only an even circumference and works with unequal spectators. By conditional Jensen $|m_{kp}^*|$ has the same type of tail. Truncate at a large multiple of $J_b$ to bound the sum of second moments. Condition down to the paired displays and use translation invariance of **their marginals** on the ordinary circle. Since there are at least $M/4$ tested crossings, with $Y=(D_t,E_\beta)$ and $m_p(Y)=E[A_p-\gamma\mid Y]$ this gives
$$
 V^{-1}\sum_p E m_p(Y)^2\le C J_b(t+J_b/h).                           \tag{5}
$$
This step would lose the entire gain if the grid were paid once per first crossing.

**Local expansion.** Order the spatial edges arbitrarily. When testing edge $e$, the histories are $\mathcal H=(r,y_{<e})$ or $\mathcal H'=(r,y_{<e},E_\beta)$. Put $q=\sqrt t$. The conditional directional density with respect to uniform directions on the unit three-sphere is, for either history $\mathcal K$,
$$
 1+\frac{q^4}{64}
   \sum_{p:\ e\ \mathrm{last\ in}\ p}
    \left(\prod_{f\in p} r_f\right)
    \operatorname{Re}y_p\ E[\operatorname{Re}v_p\mid\mathcal K]
    +O\!\left(q^5(1+B)^C e^{CqB}\right),                            \tag{6}
$$
where $B$ sums radii of edges incident to the vertices within graph distance two of either endpoint of $e$. Each such density is at least $e^{-4q r_e}$. The constants are uniform in the histories and in volume.

To verify this, first generate the base signal and apply fresh independent Haar vertex gauges $g$ to it before observation, permitted also given the opposite display by invariance. The radii carry no gauge information when the base signal is fixed. Given that signal and the radii, the directional likelihoods for fixed gauges are products of
$$
 L_f=\frac{\exp(qr_f y_f\cdot(gv)_f)}
                  {\int \exp(qr_f u\cdot(gv)_f)\,du}.
$$
Freeze all gauges exterior to the distance-two set. The likelihood for $e$ minus one is the ratio of the integral of $(L_e-1)\prod_{f<e} L_f$ to that of $\prod_{f<e}L_f$, retaining only incident earlier edges, with the interior gauges integrated against product Haar. Factors on exterior edges cancel. The denominator lies between $e^{\pm4qB}$ and differs from one by $O(qB e^{4qB})$. Each $L_f-1$ is centered under either endpoint gauge, has first term $qr_f y_f\cdot(gv)_f$ and remainder $O((qr_f)^2 e^{Cqr_f})$. This follows by two differentiations, using $|v_f|\le2$.

Expand the numerator in subsets of distinct edges containing $e$. Any degree-one interior vertex kills the term. Up to four edges the component containing $e$ must therefore be an elementary square. Indeed in a tree the two branches after removing $e$ must each reach an exterior vertex, costing three more edges each. A cycle costs at least four, with no wrap of length four. There are only boundedly many subsets in this local calculation, even when the entire rest of the row has already been observed. All terms other than the first-order product on each such square contribute to the remainder in (6), including the denominator correction.

For a square orient all four factors cyclically by conjugation as necessary. For unit input factors the first three gauged links are independent Haar conditional on the first vertex gauge. Their product times the fourth link is the conjugated input holonomy. Average the first vertex gauge to leave the scalar part of this holonomy. Integrating the three links uses $\int (y\cdot u)u\,du=y/4$ each, giving exactly $\operatorname{Re}v_p\operatorname{Re}y_p/64$. Multilinearity covers all lengths and zero. All four vertices are interior to the gauge calculation. Averaging the resulting likelihood over the **posterior** of the frozen data yields (6), since the scalar products around squares are gauge invariant. No posterior density is Taylor expanded in the whole volume.

**Information cost.** By the chain rule, sum the mean divergences of the $\mathcal H'$ densities to the $\mathcal H$ densities. Use the squared density difference divided by the latter density as an upper bound under uniform integration. The expected squared remainder, including the inverse lower bound, costs $C t^5$ per edge because the finitely many radii have uniform Gaussian tails. For the leading term, the common $16-\gamma/\beta$ cancels. Each square occurs once with a bounded number meeting at the last edge. Its cost is bounded by
$$
 C\frac{t^4}{\beta^2}
 E\left[e^{4qr_e}\prod_{f\in p}r_f^2
   \left|E[m_p(Y)\mid\mathcal H']-E[m_p(Y)\mid\mathcal H]\right|^2\right].
$$
Where the four radii are at most a large fixed multiple of $\sqrt{J_b}$ their weight is $O(J_b^4)$, since $t\le1/\beta$. The complementary expectation without the prefactor costs $O(\beta^{-10})$ by Gaussian tails and $|m_p|\le C\beta$. The squared conditional differences in the unweighted expectation cost at most $E m_p(Y)^2$ by nested orthogonal projection. Sum and apply (5). This proves (3).

## 4. A hidden sign, controls and decision

The following exact input comparison tests the use of (5) beyond the flat-orbit calculation. It is not the ordinary Wilson law. Let $C$ be a common fair bit. Set $U=X$ on both crossings before applying independent Haar gauges at the two crossings. For $C=0,1$ use respectively
$$
 X_1(x)=\exp\big(\mathbf i(-1)^{x_j}/\sqrt\beta\big),\qquad
 j=2,3,
$$
and all other spatial links identity. Both prescriptions have the same total spatial cost and all face costs bounded. The first radii are independent of the bit and of the entire opposite display. Nonetheless the angular information tends to $\log2$ at (4).

Indeed, take the average of $\operatorname{Re}(D_t)_p$ over $V/4$ edge-disjoint $12$ squares based at even first and second coordinates. Its two means are $16t^2\cos(2/\sqrt\beta)$ and $16t^2$. Its conditional variance given the class is $O((1+t)^4/V)$ by independent edge noises given the inputs and gauge-independent conditional means. The threshold halfway between means has error $O((1+t)^4\beta^2/(V t^4))$, vanishing at (4) and at $t=\beta$. Both displays decode the same bit. Their conditional independence given it and the binary entropy bounds give the claim. At $t=o(\sqrt\beta V^{-1/4})$, (6) alone instead gives vanishing information because the spread of $\operatorname{Re}v_p$ is $O(1/\beta)$. The bit violates (5) since the opposite display predicts an order-one $A_p$ shift on a positive fraction of the squares. In the actual transfer, §1 also suppresses neighborhoods of either class when they constrain the flat orientation to mean cost near zero. A large action per face is unnecessary for this last exclusion.

The same angular and radial bounds cannot decide a static copy with identical displayed data in both classes. Tensoring the transfer with a two-state positive refresh kernel of ratios $1,e^{-1/m^2}$ would add $\log(1+e^{-M/m^2})$ to the log heat while leaving the old observations unchanged. The missing factor must appear in any dual output intended to detect it. Independent entire systems add log costs. The conditional information in (5) includes every first-half display once, and the $3V$ chain terms in (6) are charged separately.

**Comparison and decision.** Afonso S. Bandeira, Ben Blum-Smith, Joe Kileel, Jonathan Niles-Weed, Amelia Perry and Alexander S. Wein, [Proposition 6.9 and proof, pp. 48–49](https://arxiv.org/pdf/1712.10163#page=48), compare unit-ball mixing laws convolved with Gaussian noise of standard deviation at least one. After centering they lower-bound the denominator by Jensen and expand the Gaussian second moment into squared tensor differences starting at the first unmatched order. The unscaled Wilson row has norm of order $\sqrt V$ on the control above, and conditioning on radii changes the channel. Formula (6) instead localizes the unmatched degree-four contribution before averaging any conditional laws. Main code and open PR searches for Wilson angular chain, local gauge likelihood, Dirichlet Wilson curl and opposite display gave no matching result. The one open PR hit concerned vacuum cosmology. The targeted literature search covered compact-group orbit recovery, synchronization and Wilson angular likelihood expansions.

On the fixed tuning test the radial prediction on the same record through (4), then the unremoved two-precision integral of [CW272](window272.md). The coherent signed patterns excluded by (1) leave fluctuations and states invisible to all these means. The ordinary heat upper, interacting total match, unselected simple vacuum and physical edge remain open.

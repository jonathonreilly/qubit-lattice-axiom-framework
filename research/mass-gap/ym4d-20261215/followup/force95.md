# FD95. First-norm force profiles, including the marginal mismatch

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof, independent verification open.

Take the actual laws and growing periods of [CP95](profile95.md), with $S=s^3/d^3$, $\tau=td/\beta$. For $K$ in [FP94 (1)](profiles94.md) use the name $K_{\rm info}$ to distinguish it from the cube size parameter of [AM95](modes95.md). Write $M$ for the profile there. Then
$$
 \boxed{\begin{aligned}
     \frac{12d^4}{\beta}j_{\rm CI}(td/\beta)&\longrightarrow -\Phi'(t),\\
     -\frac1S\frac{d}{dt}2D(m_{td/\beta}\Vert p_{td/\beta})
                               &\longrightarrow -(\Phi-M)'(t),\\
     -\frac1S\frac{d}{dt}K_{\rm info}(td/\beta)
                               &\longrightarrow -M'(t)
 \end{aligned}\qquad\text{in }L^1(0,\infty).}                      \tag{1}
$$
Here $j_{\rm CI}$ uses unscaled heat as in [CI62 (1)](circle62.md). We prove lower limits for the first two at every fixed $t>0$ and use their exact total masses. No pointwise upper for force is deduced from convergence of pressure.

## 1. Noise scores on moving modes

Fix $t>0$ and one annulus $[a,A]$ as in AM95. For a pin link with clean and displayed values $X,Y$, write
$$
         b_e=\frac{\sqrt d}{\lambda}\nabla_Y\log k_{\tau}(Y X^{-1})
$$
in left multiplication coordinates. Rotate into the **display's own** tree frame at the tail, then project in space. Use the notation $b^{E}$ for the $E$-coefficients. One can further align the rows by arbitrary colour rotations. The following estimates are on a uniformly chosen cube under either the true long law with uniform small roots or the extension $Q_1$ of CP95. In both experiments
$$
 E\|b^E\|^2=O(m),\qquad
             b^E=E^*(q-y)/(2t)+o_{\mathbb P}(\sqrt m),             \tag{2}
$$
with $q,y$ measured in their own clean and displayed frames respectively and the same root rotations applied to all three lists. For $Q_1$ these $q,y$ can equivalently be measured in the frozen frames by [FT95](fiber95.md).

To prove the moment assertion, at the reference (long or paired) one link score before frame change is isotropic given $X$ and has all linear exponential moments bounded by those of $\mathcal N(0,(2t)^{-1}I_3)$ by the Brownian projection [HK85 (3)](heat85.md) at $h=td$, multiplied by $\sqrt d$. Specifically the conditional expectation of $-\sqrt2 W(h)/(2h)$ given the endpoint with initial link fixed equals the log heat gradient divided by $\lambda$, by the heat martingale and endpoint integration by parts there. Different links use independent noises. Orient tree edges outward and expose them in root order. At each such edge the displayed frame at the tail is determined by previously exposed noise, so the same conditional estimate holds. Inversion of an edge uses the negative adjoint at the inverse link in left coordinates, just a sign change after display gauge since that tree link becomes identity. Non-tree edges use the now determined frames and fresh noises. Thus the joint linear exponential bound holds for all the score coordinates in displayed frames in the original edge orientations. Integrating against a standard Gaussian test vector gives
$$
                   E_{\rm ref}\exp(c_t\sum_i\|b_i^E\|^2)
                                     \le e^{C_{a,A,t}bm}.
$$
The entropy inequality with $D(Q_1\Vert P_*)=O(S)$ proves the moment bound, also for any fixed subband with constants depending on that subband alone.

For the second assertion, on a typical cube under $Q_1$ the scaled clean and display logs in their respective frames and the relative vertex gauge angles have fourth average $O_{\mathbb P}(d^{10})$ and maximum $O_{\mathbb P}(d^4)$ by FT95 §3. The same bounds under the true long law follow from the strip and heat moments of AM95 or directly from the proof of FT95 §3 without the agreement condition. In the displayed frames both clean and displayed link angles are small there. Differentiating the radial image formula of [CH94 §1](chart94.md) gives the log heat gradient equal to $-\log(Y X^{-1})/(2\tau)$ plus $O(\theta)$ in a fixed small ball, where $\theta=\operatorname{dist}(X,Y)$. Indeed after dividing by the central term the paired image corrections and their first two derivatives are exponentially small there by the odd numerator and Gaussian decay, and the radial derivative vanishes at zero. Expand the increment in scaled coordinates to first order, changing the clean frame by the relative vertex gauges. The linear gauge term is a gradient. The squared error of the scaled projected score divided by $m$ is
$$
           O_{\mathbb P}(d^2 d^{10}/\beta+d^3\tau^2)=o_{\mathbb P}(1).
$$
Use the quadratic remainder estimate of FT95 §3 for the first term, and the bounded average of $\theta^2/\tau$ from (4) there for the second. This proves (2).

## 2. Paired posterior residual

Under $Q_1$, work first in the actual short root alignments. Let $v$ be a vector in $E$ of norm at most $C\sqrt m$, measurable in the fixed data of the posterior test in FT95. With $M_P=S_P^{-1}$ in the finite-mode notation of AM95,
$$
                  m^{-1}\langle v,b^E+E^*M_P y\rangle
                              \to0\qquad\text{in probability}.     \tag{3}
$$
Indeed $E^*q/\sqrt m$ is tight by (2) and the long display marginal. The mean $\mu=E^*D_P y/(2t)$ in FT95 divided by $\sqrt m$ is tight by the same marginal, AM95 and the definition of $W$. Uniformly for the stated $v$, the posterior normalizer argument of FT95 §5 bounds the probability under $Q_1$ of $|\langle v,E^*q-\mu\rangle|>\epsilon m$ by $o(1)$. To see it, intersect with the density bound $p_i\le 2e^{\eta m}\varphi_i$ there. Conditional reference probability is at most $4e^{\eta m-c\epsilon^2 m}$ by the Gaussian linear tail, with $c>0$ depending on the norm and covariance bounds. Choose $\eta<c\epsilon^2/2$. The sum of conditional marginal divergences is at most
$$
                     D(Q_1\Vert P_*)-L(\tau)=o(S)
$$
by the cost of agreeing on roots. Binary data processing and $bm\sim S$ make the average event probability tend to zero. The excluded probability can be made arbitrarily small by tightness and the uniform change estimate. This uses the frozen $q,y$ in the density test. Equation (2) and $M_P=(I-D_P/(2t))/(2t)$ give (3) also for the intrinsic coordinates. Uniformity refers to the bound for each fixed-data selection, without maximizing over $v$ after seeing the clean pins.

## 3. Two observed tests

Use a fixed inner band $I=[a_0,A_0]$ with $0<a_0<1<2<A_0$, and take a larger annulus $[a,A]$. Impose all spatial restrictions separately on the pieces separated by these endpoints and $1,2$. Let $S_m$ be $S_U$ with cross terms between groups 01 and 23 set to zero and put
$$
     M_U=S_U^{-1},\qquad M_m=S_m^{-1},\qquad
                 \Delta_R=M_P-M_R,\quad R=U,m .
$$
The symbol $m$ as a matrix subscript indicates the two long marginals. In AM95 enlarge $W$ also by the images of $E$ by the scalar entries of $M_m$, imposing all the same restrictions on this enlarged $W$ when constructing $E$. This only adds a bounded number of multiplier families, retaining the rank bound there, with uniform bounds on $I$ independent of $a,A$. All proofs of AM95, FT95 and CP95 apply unchanged since the restrictions on $E$ are retained, the extra multipliers are bounded on the annulus and the $[1,2]$ dimension is still at least $c m$ for large $K$.

Use intrinsic displays to fit rotations to a common frame from cross products on $[1,2]$ as in AM95. For $R=U$ align to row zero. For $R=m$ fit **only inside each pair** to its first row. Use measurable nearest rotations, with any ties resolved measurably. On $I$ alone, with $E_I$ the corresponding inclusion, take the vector
$$
                         v_R=E_I^*\Delta_R y                        \tag{4}
$$
in these measured frames, returned to the display frames for physical testing. Set the vector to zero on exceeding $C\sqrt m$ in norm, and perform this clipping per pair for $R=m$. Here and below one can also clip the displayed projections to $W$ on $I$ at this scale, per pair in that case. Do so, with $C$ sufficiently large that the clips are inactive with probability tending to one by AM95 and bounded covariance on $I$. The two components for $R=m$ are measurable from their own pair alone together with independent roots. All rotations, projections and lifts of the tests to physical links are applied to vector values at the display. We do not differentiate a fitted frame.

Let
$$
     H_R^I=\frac1m E_{\rm G}\|E_I^*\Delta_R y\|^2,
$$
where the Gaussian law is that of AM95 (4) in aligned frames. Write $E_U$ for the true long expectation and use the uniform cube. Norms and scalar products below are taken in consistent frames. We claim
$$
 \begin{split}
 E_U\|v_R\|^2/m&=H_R^I+o(1),\\
 \frac{E_U\langle v_R,b^{E_I}\rangle-
       E_{Q_1}\langle v_R,b^{E_I}\rangle}{m}
          &= H_R^I+O_{I,t}((E_{Q_1}\rho_i)^{1/2})+o(1).             \tag{5}
 \end{split}
$$
The first follows by the norm clip, AM95, and recovery of the required alignments. In the long term of the second, substitute (2). The resulting quadratic tests of $q,y$ converge in probability after division by $m$ to their Gaussian expectations in the sense of AM95. In that Gaussian calculation the mean of $(q-y)/(2t)$ given $y$ is $-M_U y$, or for a component conditioned only on the displayed pair, the corresponding component of $-M_m y$. These conditional expectations suffice since the test for that component uses only those variables in the aligned calculation. To pass from convergence in probability to means, the **original** clipped pairings divided by $m$ have bounded second moments by (2). The substituted quadratic forms need no tail bound.

In the $Q_1$ term use (3), rotating the clipped vector into the short frames, a fixed-data operation in the posterior test. On returning to measured frames the quadratic comparison uses $-M_P y$ with the relative paired rotations of $Q_1$. Replacing these by the measured alignments costs at most $C_{I,t}\sqrt{\rho_i}$ in the normalized pairing because $\|R-I\|_{\rm HS}^2=2(3-\operatorname{tr}R)$ and we clipped the required display projections. For the full test, fitting separately to row zero gives the pair fits up to $o_{\mathbb P}(1)$ by AM95. All these bounds concern the display marginal and CP95 (5), without an identification of the clean law under $Q_1$. Again the original pairings have bounded second moments, and the substituted display pairing is bounded by clipping. The common display law now gives the Gaussian expectation for this paired term. Subtraction proves (5).

## 4. Lower limits and total mass

For the first line of (1) the density is $1/S$ times the long expectation of the squared difference of the two full display scores, both scaled by $\sqrt d/\lambda$, by CI62. For the second line the same representation holds with the true score replaced by the score of the product of the two true marginal laws, i.e. their concatenated gradients. This follows by heat dissipation on each pair, integrating under the long displays since each squared component uses one pair. When paired with (4) the scores can be replaced by the noise scores under the two expectations in (5). Indeed differentiation of the marginal gives the posterior expectation of the heat score. $Q_1$ kept the exact paired posterior on pins given displays and independent root choices. For the marginal test each component is measured using only that pair.

Apply $\|z\|^2\ge 2\langle z,v\rangle-\|v\|^2$ on all cubes, zero on omitted links, and average over the root choices. By (5) and $bm/S\to1$ the density in each case is at least
$$
                 H_R^I-C_{I,t}\sqrt{E_{Q_1}\rho_i}-o(1).
$$
The trace for $H_R^I$ differs from the full inner-band trace divided by $m$ by at most $C_{I,t}/K$ by the lost dimension. Take the lattice limit inferior, $K\to\infty$ and exhaust the **outer** annulus by CP95 (5), all at fixed $I$. Then exhaust $I$. The resulting lower bound is
$$
 \frac{6}{2\pi^2}\int_0^\infty x^2
          \operatorname{tr}\big[\Delta_R(t,x) S_U(t,x)
                                        \Delta_R(t,x)^*\big]\,dx,
$$
with the limiting matrices of CP95. For $R=U$ this is $-\Phi'(t)$. For $R=m$ the trace is unchanged replacing $S_U$ by $S_m$, and this is $-(\Phi-M)'(t)$ by Gaussian heat dissipation and the Gaussian product chain rule. In detail the information between the two displayed groups per mode is $\tfrac12\log(\det S_m/\det S_U)$, giving exactly $M$ in FP94 by diagonalizing the four-cycle. For positive $t$ differentiation on compact intervals is justified by the $O_t(1+x^{-2})$ bound near zero and exponential decay times a polynomial at infinity from the matrices. Integration of each nonnegative trace over all $t$ also follows by Tonelli and the Gaussian endpoint values.

The actual total masses converge to the integrals of the respective lower bounds by CP95 and FP94 at time zero and heat equilibration at each finite lattice. For a nonnegative density with this property and the pointwise lower limit, integrate its minimum with the limiting density by domination to obtain first-norm convergence. This proves the first two lines. Subtract by FP94 (1) for the last. None of the argument yields a late-time rate as $d\to\infty$ at fixed $\beta$.

# DG154i. Conditional motion of the polar group element down to one step

22 December 2026 UTC. OpenAI Codex, working proof. Uses [TR153i §1](relative153i.md), [TA153i §§2–3](array153i.md), [TM153i §§2–4](motion153i.md) and [LM152i §2](motion152i.md). The group elements are compared by actual time transport. No gauge choice at infinity, matching or assumption about diffusion enters.

## 1. Statements

Take the ordinary Wilson tori of [RI154i](retained154i.md) and the separated boxes and polar products of [TU153i §1](uniform153i.md), allowing **any** number $N\ge1$. The following are single-box estimates uniform in the other boxes. Use
$$
 K=w^2,\quad r=J/(\beta K),\quad
 H=\lfloor\min(w/8,\sqrt\beta/w)\rfloor,\qquad
 s\ge4(J+4w),\quad n\ge4H,\quad
 w\to\infty,\quad w^3\log(2w)=o(\beta),\quad r\to0,\quad rH\to\infty.
$$
Here $w$ is dyadic, $s$ spatial side, $n$ time period. Infinite stationary time is allowed too. Let $\mathcal R$ record the TR internal relative coordinates with a fixed handedness per section, all transverse and temporal links and all longitudinal links outside the transverse margins $H$ about the sections, **at every time**. Margins include the squares themselves. For integers $1\le q=o(H)$ let $\mathcal F_q$ include all of $\mathcal R$ and every link except the longitudinal links in the squares enlarged by $h=\lceil\sqrt{qH}\rceil$ on $-H<t<q$. Thus it includes the whole row $X_q$. On the cylinder use the two-sided extension with the ordinary Wilson conditional specifications.

Write $V$ for $W_q$ brought to the row-zero frame by conjugation by the ordered time rail from the root at zero to its copy at $q$. Set $Y=W_0 V^{-1}$, $b=qr$, and $k$ the density of $Y$ given $\mathcal F_q$ relative to probability Haar. Put
$$
 Z_b=\int \exp(-(1-\mathrm{Re}\,y)/(2b))\,dy,\qquad
 Q_b(y)=Z_b^{-1}\exp(-(1-\mathrm{Re}\,y)/(2b)).
$$
With $D$ denoting relative entropy in nats, the following hold.

* For $b\to0$, **even $q=1$**,
$$
 \mathbb E D(k\Vert Q_b)\to0,\qquad
 \mathbb E(1-\mathrm{Re}\,Y)=(3+o(1))b,\qquad
 \mathbb E D(k\Vert1)=
     \log(2\pi^2)-\tfrac32\log(4\pi e b)+o(1).                        \tag{1}
$$
* For $b\to T\in(0,\infty)$, with $\lambda_l=l(l+2)$, $d_l=l+1$,
$$
 p_T(y)=\sum_{l\ge0} d_l e^{-\lambda_l T}\chi_l(y),\qquad
             \mathbb E\|k-p_T\|_\infty^2\to0,\qquad
             \mathbb E D(k\Vert p_T)\to0 .                           \tag{2}
$$
* For $b\to\infty$,
$$
                   \mathbb E D(k\Vert1)=\exp(-(6+o(1))b).            \tag{3}
$$

In (1) and (2) one may condition down keeping the rail and $W_q$. The small-time kernel is a convenient concentrated reference. It is not asserted to be exact at a finite cutoff.

## 2. Cost and motion on the same law

The conditional sections are independent, with $2J$ factors in a box, since all nonlongitudinal links are fixed and all relative constraints are internal to their own sections. The time links determine the temporal gauge on this proper interval, based at zero. The connectors and $V$ are fixed. Let $F_i$ denote the largest eigenvalue of the conditional covariance of the three rotation scores of section $i$, as in TR. With probability at least $1-e^{-cJ}$ **per box**,
$$
 \frac1{2J}\sum_i F_i\le
   \beta K(1/H+1/q)(1+C\sqrt{q/H}),\qquad
 \|\mathbb E[\pi_l(Y)\mid\mathcal F_q]\|_{\rm op}
 \le (1+\lambda_l b'/J)^{-J},\qquad
 b'=\frac{b}{(1+q/H)(1+C\sqrt{q/H})}.                              \tag{4}
$$
In fact take $\rho=q/H$, $\delta=\sqrt\rho$ in TR §1. The cutoff errors $h/w,Hq/(wh)$ are $O(\sqrt\rho)$ even with rounding, and $\delta^{-1}Hq w^2/\beta\le\sqrt\rho$. The list count there is independent of $\rho$, with $O(w)$ faces per ribbon or neighbor comparison. The tail for the conditional weighted sum follows from [TM138 (1)](tails138.md) and conditional Jensen exactly as in TA (4)–(5) on this finite circle. This gives the first inequality also for $\rho\downarrow0$. Apply the section Fourier bound [TP153i (7)](tube153i.md) and convex averaging. Right rotations and reversed factors give the same bounds by adjunction. These arguments use only conditional specifications and the ordinary unmarked face moments, so work directly on the cylinder too.

By TA §3 on an arbitrary record, $\|k\|_\infty\le C(1+r^{-3/2})$ using the rotation at zero alone. On the good event of (4), for $b\le1$,
$$
             \|k\|_\infty\le C b^{-3/2},\qquad
             \|\nabla k\|_\infty\le C b^{-2}.                         \tag{5}
$$
Indeed Fourier inversion costs $d_l^2$ per mode, and one unit derivative costs an additional factor $l$. Use the constant and fourth binomial terms to majorize (4) by $C/(1+l^8 b^4)$, then split at $b^{-1/2}$. For $b\ge1$ the same majorant with $b$ replaced by one is summable. For $b\to\infty$, factor out $(1+3b'/J)^{-J}$ as in TA (6) to get $\|k-1\|_\infty\le C\exp(-(3-o(1))b)$ there. Here $b=o(J)$ and $r^{-1}\le H$ eventually. The sacrifice of a bad box in a single expectation is harmless at all these scales, since $\log H=o(J)$.

For $l\ge1$ fixed put
$$
 C_l(q)=\frac1{d_l}\mathbb E\mathrm{ReTr}\,\pi_l(Y),\qquad
 C_l(q)\ge(1-(\lambda_l+o(1))r)^q.                                  \tag{6}
$$
To prove the bound, use the real and imaginary entries of $\pi_l(W)/\sqrt{d_l}$ as a single real vector valued reading of norm one. By LM (3), for the pair at separation $q$ its expected inner product is a nonnegative sum of exponentials in $q$ and is log convex, with $C_l(0)=1$. The unprojected transfer on the measured arc and the projected transfer on the complement commute. In an adapted eigenbasis the weights are squared matrix entries of the real multipliers. This retains the rail in the comparison. A stationary limit preserves the inequalities.

The one-step mean squared change is at most $(2\lambda_l+o(1))r$. Here are the modifications to TM. Replace the trace by this normalized vector in the damped polynomial. The row error TM (4) follows from the same scalar deficit multiplying a unit vector. TM (3) uses only single crossings with a positive complementary transfer, including in the longitudinal direction, so holds at the finite periods here. In TM (5) the squared norm of the tangent differential summed over three orthonormal directions is exactly $\lambda_l$ at **every** group element by the Casimir and the normalization by $\sqrt{d_l}$. Thus no Haar approximation is needed for this step. The radial error is still $O_l(u_i+a)$ before the link factor $1/K$. The two closing paths cost $O_l(w/\beta)=o(r)$ since $rw\to\infty$ and $w^2/\beta\to0$. TM (7)–(10) bound operator norms before the trace, hence also the normalized vector norm. Their errors divided by $r$ vanish by $w^3\log(2w)=o(\beta)$, $r\to0$, $rw\to\infty$. Apply LM (3) entrywise and the triangle inequality to restore the actual reading. This proves the first-step bound, hence (6). In particular $C_1(q)=\mathbb E\mathrm{Re}\,Y$.

## 3. The two longer regimes

At $b\to T$, (6) forces the normalized expected real trace up to the upper bound $e^{-\lambda_l T}+o(1)$ from (4). Expanding the squared normalized Hilbert–Schmidt distance to $e^{-\lambda_l T}I$ therefore gives a limit of zero for the conditional matrix in (4). Summation by (5)'s Fourier majorant and the bad-event estimate gives (2) in supremum. The density $p_T$ is strictly positive. Indeed the same argument at $T/2$ gives a nonnegative density, analytic in the class angle by the Gaussian coefficient decay and nonzero in integral. It is positive Haar almost everywhere. Its convolution with itself is $p_T$ by matrix orthogonality and positive everywhere. Compactness gives a positive minimum. Thus the squared deviation over $p_T$ also bounds the divergence as asserted.

For (3) the upper follows by integrating the squared deviation from one. For the lower apply Pinsker and Jensen to the correlation (6) at $l=1$, since the multiplier $\mathrm{Re}\,Y$ has absolute value at most one and Haar mean zero. This proves the log rate.

## 4. One-step angular fluctuations and the small-time density

A first moment alone need not exclude rare rotations of fixed angle. Instead compute the score of the **whole product**. Use left derivatives $L_a f(y)=\partial_t f(\exp(t e_a)y)|_0$ for orthonormal imaginary units $e_a$. Let $S_a=L_a\log k$. The conditional density is positive and smooth at each finite cutoff. For example take the common Haar factor of one section at zero as a coordinate with the relative links fixed. The polar section is an isometry of this factor even with the anchor convention, and all action derivatives at fixed size are bounded. Integrate the remaining variables.

For each factor the left derivative of a test of $Y$ can be generated using that factor only. Use the conditional rotation of TR. When its action on the oriented factor is on the left, conjugate the required axis by the inverse preceding product. When it is on the right, use the following product to realize the **right** derivative of $Y$. For a common left derivative in the latter case one could encounter dependence on the very factor being varied. We give the score calculation explicitly to avoid such a dependence error.

Let $B_i$ be the three-vector of log-density scores on the oriented factor $G_i$ for the side on which TR acts, conditional on the exterior. By conditional integration by parts it is the conditional expectation of the section score given $G_i$ (up to the choice of sign of log-density versus action). In particular $\mathbb E[|B_i|^2\mid\mathcal F_q]\le3 F_i$. Change right to left derivatives on **this factor's density**, by conjugating the score vector by $G_i$. This preserves its length pointwise, and the resulting vector has mean zero by left Haar invariance. The same reasoning applies after inversion, which exchanges the sides and changes sign. Thus for each $i$ we have a mean-zero left score $B_i^L$ with the indicated trace bound. With $P_i$ the product preceding $G_i$, including fixed connectors, $\operatorname{Ad}_{P_i}B_i^L$ is a score for left motion of $Y$ after projection to $Y$. These vectors are orthogonal in conditional second norm across $i$, by independence and centering of the next score. Average them, then condition on $Y$. This proves on the good event
$$
       \int |S|^2 k\le \frac{3\sum_i F_i}{(2J)^2}
                      \le \frac{3+o(1)}{2b}.                         \tag{7}
$$
All score projections here follow by testing smooth functions and integrating by parts. Changing a velocity to depend on its own links before computing a Haar derivative would not justify (7).

Write $x=\operatorname{Im} y$. Since $L_a x_a=\mathrm{Re}\,y$, conditional integration gives $\int S\cdot x\, k=-3\int\mathrm{Re}\,y\, k$. By (6), $\mathbb E|x|^2\le2\mathbb E(1-\mathrm{Re}\,Y)\le(6+o(1))b$. With $A$ the good event, (7) therefore yields
$$
 \mathbb E\left[1_A\int |\sqrt b\,S+x/(2\sqrt b)|^2 k\right]
                         \le 3/2-3+6/4+o(1)=o(1).                    \tag{8}
$$

We spell out passage to densities. In the identity chart $y=\exp(\sqrt b\,z)$ the Haar element is $b^{3/2}(\sin(\sqrt b|z|)/(\sqrt b|z|))^2 dz/(2\pi^2)$ for $|z|<\pi/\sqrt b$. The coordinate density is uniformly bounded and locally equicontinuous on good records by (5). The conditional mean of $|z|^2$ is tight as a random variable by (6) and $\theta^2\le(\pi^2/2)(1-\cos\theta)$ for the class angle. For any deterministic sequence of good records with bounded such means and the integral in (8) tending to zero, take a locally uniform subsequential density limit. It has total mass one by tightness. Test (8) against smooth functions of compact $z$ support and integrate by parts. There $\sqrt b\,L_a\to\partial_{z_a}$ on tests by the smooth chart and $x/\sqrt b\to z$. Thus the limit density $f$ satisfies $\partial_a f=-z_a f/2$ in distributions. Multiplication by $e^{|z|^2/4}$ gives a constant, so
$$
                  f(z)=(4\pi)^{-3/2}\exp(-|z|^2/4).
$$
This proves local uniform convergence in probability. Otherwise one could choose violating good records with bounded means and vanishing error using Markov's inequality in (8). The unconditional limit follows as well. By truncating on compact sets this gives a lower limit of three for $\mathbb E(1-\mathrm{Re}\,Y)/b$. The matching upper in (6) yields convergence and uniform integrability of that scaled cost, hence also of $|z|^2$.

Finally $Z_b\sim(4\pi b)^{3/2}/(2\pi^2)$ by the chart and Gaussian domination. On each compact set $b^{3/2}k$ tends in probability to $2\pi^2 f$. In the mean of $\int k\log(b^{3/2}k)$ the positive part outside a large compact has arbitrarily small contribution by (5) and tightness. Bad records contribute at most $O(e^{-cJ}\log(2H))$ to the positive part by the all-record bound. Dropping the negative tail yields a limsup of at most $\int f\log(2\pi^2 f)$. Consequently
$$
 \limsup\mathbb E D(k\Vert Q_b)
  \le \int f\log(2\pi^2 f)+\log((4\pi)^{3/2}/(2\pi^2))+3/2=0.
$$
Nonnegativity proves both entropy claims in (1). Conditional Jensen gives the stated conditioning-down variants, using the same unconditional cross entropy. The estimates give a group law at a shrinking lattice energy scale. In physical units with inverse mesh $J$, $Jr\to\infty$.

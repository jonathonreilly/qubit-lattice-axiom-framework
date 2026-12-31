# DW309. A uniform precision loss from the doubled Wilson torus

31 December 2026 UTC. Working proof with [finite controls](double309.py) on [GP309 §§2–3,7](gaussian309.md) and the finite-torus [OM308 (2)](omit308.md). Same family only. The tilted law is an ordinary Wilson law even for exponentially small affinity.

Take the **raw** two-copy experiment of GP309 §7. Ordinary pure Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{Tr}U_f/2)$ on each positive face in four dimensions, $\beta\ge2$, periodic spatial side $s\ge4$, even period $t\ge4$. Keep both spatial halves and time-link integration, dividing by the actual Perron root. Set $K=R^{t/2}$, $Z_j=\operatorname{Tr}R^j$, $D=\log(Z_t^2/Z_{2t})$. Observe both opposite rows $x_1,x_2$ exactly. In each target row $y_j$ keep the tree exactly and observe the $r=2s^3+1$ remaining chords at precision $U$ as in GP309. Let $A_U$ be the affinity between the resulting pair law and its swapped alternative. Then for $U\ge816\beta$,
$$
 0\le D+\log A_U\le 3264(\log C_0)r\beta/U,
 \qquad F_{\times,U}/3\le D\le 2F_{\times,U}+3264(\log C_0)r\beta/U. \tag{1}
$$
Here $C_0$ is the absolute constant of OM308 (2). In particular the additive loss vanishes if $U/(\beta s^3)\to\infty$, saving one factor of $\beta$. Any fixed subset of $r$ links per row may be noised in the first inequality if all other links are retained exactly.

## 1. Round once and disintegrate all four arcs together

Against product row Haar the unsmoothed densities are
$$
 p=K(x_1,y_1)^2 K(x_2,y_2)^2/Z_t^2,\qquad
 q=K(x_1,y_2)^2 K(x_2,y_1)^2/Z_t^2 .
$$
Their affinity is $e^{-D}$. Under the normalized density $e^D\sqrt{pq}$ the four rows are exactly the vertices of one ordinary $2t$ Wilson circle in order $x_1,y_1,x_2,y_2$. Given the vertices fill the four arcs independently from their Wilson conditionals. This is the actual torus law by the half-weight split and symmetry of $K$.

Write $f=\log(p/q)$. For each noised link use $z=\sqrt U y+\xi$ with independent standard four-dimensional Gaussian noise and round $\widehat y=z/|z|$ ignoring the null point. Keep the remaining variables fixed. As in GP309 §7 use the arithmetic-geometric mean upper on the noisy densities with multiplier $\exp(-f(x,\widehat y)/2)$ on the first and its reciprocal on the second. Integrating gives
$$
          e^D A_U
 \le E_{\rm tilt,\xi}\cosh((f(x,y)-f(x,\widehat y))/2).             \tag{2}
$$
No intermediate partially tilted law is needed.

For each exponential in the hyperbolic cosine the four factors are $K(x_i,\widehat y_j)/K(x_i,y_j)$ or their reciprocals. Each ratio equals the conditional expectation on its original arc of $\exp(\Delta)$, where $\Delta$ is the change of the log Wilson weight on changing the endpoint. A reciprocal is at most the conditional expectation of $\exp(-\Delta)$ by Cauchy. Multiply using the four independent conditional arcs. Each target is incident to opposite signs, so **all** its changed spatial half terms cancel, including faces with two or more changed links. The only terms left in the exponent are
$$
   \sum_e a_e\cdot(\widehat y_e-y_e),\qquad
   a_e=\pm\beta(b_e^+-b_e^-),
$$
where the sum runs over the $2r$ noised links and $b_e^\pm$ are the two adjacent unit temporal staples in the link frame. Their face costs without $\beta$ are $c_e^\pm=1-y_e\cdot b_e^\pm$. All $4r$ faces are distinct since the intervening arcs have length at least two.

## 2. Integrate under the ordinary law

Given the doubled field, consider one $X=a\cdot(\widehat y-y)$. By nearest-point rounding $|\widehat y-y|\le2|\xi|/\sqrt U$. Rotation symmetry gives $E(\widehat y-y)=-y E|\widehat y-y|^2/2$, so
$$
 E X\le (8\beta/U)(c^++c^-),\qquad
 |a|^2\le 4\beta^2(c^++c^-).
$$
Use an independent noise copy $X'$ and convexity for
$$
 E e^{X-E X}\le E e^{X-X'}=E\cosh(X-X')
 \le E\cosh(2X)\le e^{32|a|^2/U}.
$$
The last inequality uses $E\cosh(z|\xi|)\le e^{2z^2}$ from GP309 §7. Multiply over the independent noises. For either sign the remaining upper is
$$
 E_{2t}\exp\left(\frac{136\beta^2}{U}\sum_e(c_e^++c_e^-)\right)
 \le C_0^{4r\cdot816\beta/U}
$$
by OM308 (2) and concavity at power $816\beta/U\le1$. This bounds (2). Applying a common noise increases affinity by Cauchy. Together these prove the first estimate of (1). Use the two likelihood inequalities keeping the same two observed histories in GP309 §3 for the second.

## 3. Price under replication and next test

For $k$ independent whole pairs, log affinity losses add, giving $3264 k(\log C_0) r\beta/U$. Repeating each Gaussian observation $k$ times on the same target instead replaces $U$ by $kU$ by orthogonal separation of the sample mean. Copying the same noise gives neither gain. For exact marginalized noisy densities $p',q'$, the read $2\sqrt{p'q'}/(p'+q')$ under their equal mixture has mean $A_U$, variance at most $A_U$ and values in $[0,1]$. Thus $\lceil1/(\epsilon^2 A_U\zeta)\rceil$ independent mixture trials suffice at relative error $\epsilon$ and failure probability $\zeta$. No sampler is supplied.

**Decision.** For [OR263 (1)](orbit263.md) take $s=2t,\ t/m\to A>0$ at inverse spacing $m$. A fixed strict upper $2F_{\times,U}<\log(50/41)$ with slack and $U/(\beta s^3)\to\infty$ would suffice. The remaining unknown is the cumulative prediction cost through that precision on all chords. The common torus removes one diverging factor only in the rounding error. It does not make the short-cycle predictions small. The single-copy product comparison lacks this four-arc density. The massless Bose control in GP309 §5 fails the growing heat test and a collapsing sign can invalidate the compact threshold despite arbitrarily small overlap in a chosen packet. Neither full Wilson loss, the interacting total match nor simple unselected vacuum is proved. The search and source record of GP309 applies.

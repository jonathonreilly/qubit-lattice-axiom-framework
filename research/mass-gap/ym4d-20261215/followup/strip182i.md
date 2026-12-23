# ES182i. How much of the period change can a whole time strip see?

23 December 2026 UTC. OpenAI Codex. Working argument. The upper is on every finite ordinary Wilson torus below. The lower uses the short displacement estimates of [LM152i](motion152i.md) and [ED152i](shift152i.md). The matching upper in §4 uses the separate short-period pressure estimate of [SQ160i §5](pressure160i.md). No long-scale matching or unique vacuum is assumed.

## 1. The two erasures

Use the notation and laws of [EM182i §1](matrix182i.md). Take $n=a+b$ even, $8\le a\le b$. Choose either $i=a$ or $i=b$. In the two duplicate $i$ paths from $x$ to $z$ erase the open strip from the tip $u$ at distance $h$ on the first path, back through $x$ to the tip $v$ at distance $h$ on the second. Keep both tips, both remaining arms and $z$. Erase the temporal links inside the strip as well. Write $d_i(h)$ for the mean conditional relative entropy of $\widehat Q_i$ against $\widehat P_i$ on the erased variables, with the exterior distributed as under $\widehat Q_i$. It is increasing in $h$ in the weak sense and at most $D_i$, by the chain rule. The $d_i$ of EM is at most $d_i(1)$ since there the temporal links are retained.

Use $1\le h\le a/2$. Put $p_l=K_l/(\psi\otimes\psi)$ with $\psi$ the positive Haar-unit Perron function, $\pi=\psi^2\,dx$. This is a symmetric transition density against $\pi$. On the **ordinary period $n$** circle set
$$
 B_l=E_n\log p_l(X_0,X_l),\qquad \delta_l=B_{l-1}-B_l \quad(2\le l\le n).
$$
For any $1\le t\le a-h$ one has
$$
 \boxed{\begin{aligned}
 d_i(h)&\le G_{n+2h}-G_n
      +\sum_{r=1}^{h}\big(\delta_{n-i+r}+\delta_{i-h+r}\big)\\
       &\le \frac{2h}{a-h+1-t}(G_{2t}-G_n).
 \end{aligned}}                                                       \tag{1}
$$
In particular with $t=\lfloor a/4\rfloor$ the factor is at most $8h/a$. This works for the **longer** duplicate too. It controls the full conditional divergence, hence every measurement confined to the erasure with the same conditional reference. It is not a pointwise bound at specified exterior values.

## 2. Compare to period $n+2h$

In both laws the conditional filling between $u,x,v$ given these rows is the same. The reference distribution of $x$ at fixed exterior is proportional to $p_h(u,x)p_h(x,v)$ against $\pi$. The changed density on $x,u,v,z$ against four copies of $\pi$ is
$$
 \frac{p_h(x,u)p_h(x,v)p_{i-h}(u,z)p_{i-h}(v,z)}{Z_n}
                 \frac{p_{n-i}(x,z)}{p_i(x,z)}.
$$
For a third law use
$$
          \frac{p_h(x,u)p_h(x,v)p_{i-h}(u,z)p_{n-i+h}(v,z)}
                     {Z_{n+2h}}.                                    \tag{2}
$$
This integrates to one by composition. It has the same required conditional of $x$. In all three laws one can use the original two $(i-h)$ bridges beyond the tips given $u,v,z$. In (2) only the **row density** uses the modified length. Thus its full relative entropy cost against the changed law, in the direction changed relative to (2), exceeds $d_i(h)$ by exactly the divergence of their $(u,v,z)$ marginals. In the changed law $(v,z)$ has the ordinary period-$n$ distribution at separation $i-h$, with the complementary separation $n-i+h$. Taking the log ratio gives
$$
             G_{n+2h}-G_n+B_{n-i}-B_i+B_{i-h}-B_{n-i+h},
$$
proving the first line of (1). Using $n-2h$ in the normalization would not give a probability law.

For completeness, as in [BG172i §2](budget172i.md), $\delta_l$ is the mean divergence of the first transition given $X_0,X_l$ from the stationary transition out of $X_0$, by the bridge ratio $p_{l-1}(X_1,X_l)/p_l(X_0,X_l)$. Its difference from $\delta_n$ is $I(X_1;X_l\mid X_0)$, decreasing by the chain opened at $X_0$. Thus all $\delta_l$ are nonnegative and decreasing. The ordinary two-pin divergence at separation $t$ against the opposite pair of period $2t$ is $G_{2t}-G_n+B_{n-t}-B_t\ge0$. It follows that
$$
        (a-h+1-t)\delta_{a-h+1}\le B_t-B_{n-t}\le G_{2t}-G_n
$$
since $a-h+1\le n-t$. Both sums in (1) begin at or after $a-h+1$. The log trace decreases, completing the proof.

In the limit $b\to\infty$ at fixed $a,s,\beta,h$, write $I_l=\int p_l\log p_l\,d\pi\,d\pi$ on the stationary chain. Then
$$
 \begin{aligned}
 D_a&\to G_{2a}-I_a,& d_a(h)&\ \text{has upper limit at most } I_{a-h}-I_a,\\
 D_b&\to I_a,& d_b(h)&\ \text{has upper limit at most } I_a-I_{a+h}.
 \end{aligned}                                                       \tag{3}
$$
Indeed $K_l\to\psi\otimes\psi$ uniformly by sandwiching norm convergence between two one-step kernels with bounded row second norms. Strict positivity on the compact space bounds $\psi$ away from zero at fixed size. Apply this in (1) before its last inequality. The second limit of strip costs actually equals $I(x;z\mid u,v)$ with $u,v,z$ three independent outputs from $x\sim\pi$ through $p_h,p_h,p_a$. The displayed changed density tends to that law and the conditional reference is its $x$ law given $u,v$.

## 3. Both directions have a signal linear in the strip width

There is a fixed small dyadic fraction $\delta>0$ such that for all sufficiently large dyadic $J$, $\beta\ge J^2$, even $s,n\ge64J$, $a=\delta J$, $b=n-a$ and $1\le h\le a/2$,
$$
        \boxed{\qquad \min\{d_a(h),d_b(h)\}\ge c s^3 h/J^4 .\qquad}  \tag{4}
$$
Only separated boxes of the strip have to be erased for the lower. The test uses a single remote scalar per box, with no additional intermediate row retained as a mark. Compare [MI171i (1)](info171i.md), which prices an experiment with an extra segment, and [DM173i (1)](mixture173i.md), which tests the short duplicate near the midpoint.

Use precisely [LM152i (8)–(10)](motion152i.md)'s starting rotations $D_\alpha$, equivariant loop vector $Q_{\rm box}$ and [ED152i §3](shift152i.md)'s $f=F(Q_{\rm box})$, $b_\alpha=\partial_\alpha F(Q_{\rm box})$, $H=\sum b_\alpha D_\alpha+d/2$ with $d=\sum D_\alpha b_\alpha$. This $d$ is the divergence of the starting velocity. The letter $b_\alpha$ here is a color coefficient. ED (4) gives, for one of its two radial trigonometric functions on this torus,
$$
 c_a=Z_n^{-1}\operatorname{Tr}(K_{n-a}H K_a f)\ge c_0>0,
 \qquad c_b=-c_a .                                                    \tag{5}
$$
The second identity follows by transposition, using the skew Haar adjoint and the smooth kernels. The first is the short-separation test, prior to ED's analytic extrapolation.

In the duplicate reference change $x$ by LM's starting rotation with vector parameter $\tau\mathbf b(x) f(z)$, frozen at the old values. Apply the same displacement tapered to zero at $h$ inside **each** arm. Use the LM §4 frames on slabs of height $a/2$ with the unchanged spatial start and linear taper $(1-l/h)_+$. Their coefficients need no active link and may read beyond the changed support, always on the available arm. The strip tips and all exterior data are unchanged. Pack $M\ge c(s/J)^3$ boxes at stride $16J$ with margins as in ED §5. All coefficients and affected faces stay in their own box.

For $|\tau|\le c$ this is an invertible substitution on each conditional fiber. Indeed for fixed untouched links the one starting map has log Haar Jacobian $\tau d(x)f(z)+O(\tau^2)$ per box by the three-column determinant of ED (8). Each left exponent has parameter derivative at most $C\epsilon/J$, $\epsilon=\beta^{-1/2}$, and the sum of norms of the starting derivatives of $\mathbf b$ is $O(J/\epsilon)$ by word length. This gives the bounded quadratic error and nonsingularity along the homotopy, hence a degree-one covering. At fixed starting data the remaining active links are translations by fixed elements with Jacobian one. Only one starting determinant enters, not two.

On each arm the expected supremum of the absolute second action derivative along any such fixed bounded parameter direction is at most $C J/h$. To check the shortened taper in ED (2), the neighboring transported exponents before $\tau$ have difference of second norm at most $C_\delta(\epsilon/J)(h^{-1}+J^{-1}+\epsilon)$ by LM (9). At zero the scalar second derivative costs the square of this difference and the imaginary term costs its product with $C(\epsilon/J)|1-U_p|$, as follows by expanding the two left exponentials at a common base. Use the $C\epsilon$ second norm of the face chord and Cauchy. Away from zero add $C(\epsilon/J)^3$ per face for the third derivative. After multiplying by $\beta J^3h$ the three bounds sum to $O_\delta(J/h)$ since $\epsilon J\le1$. This calculation uses the ordinary law on each single arm under the change of measure, so also applies to the duplicate with correlated arms.

The log change of the reference density including its Jacobian has exponential conditional reference mean one. Under the changed law the first-order coefficient in a box is $2c_i$. In fact the interior first derivatives integrate to zero by Haar invariance at fixed pins. Each starting derivative acts on its own $K_i$, with half the starting determinant term assigned to it. Pair with $K_{n-i}f(z)$ and divide by $Z_n$. This proves the coefficient and explains the opposite signs in (5). The conditional entropy inequality now gives
$$
                   d_i(h)\ge M(2\tau c_i-C\tau^2 J/h).
$$
Choose $\tau$ with the corresponding sign and magnitude a small fixed multiple of $h/J$. This proves (4), without any assumption on the law at rare pins. Keeping the starting row but erasing only the interiors would give zero since the entire density ratio is a function of the pins.

## 4. A sharp window and its boundaries

Take any fixed $\epsilon_0>0$, $\beta\ge J^{2+\epsilon_0}$. With space first, or uniformly for $s\ge C J(\log\beta)^3$ with $C$ sufficiently large, the individual log heat estimate in the proof of [SQ160i (7)](pressure160i.md) gives $G_{2\lfloor a/4\rfloor}\le C' s^3 J^{-3}$. The fixed factors in the length allow a smaller power margin. At fixed $a,s,\beta,n$ the full curvature $\Phi=G_{2a}+G_{2b}-2G_n$ is at most $G_{2a}$ by monotonicity. Hence (1) and (4) give, uniformly also in $n\ge64J$,
$$
 \boxed{\qquad d_i(h)\asymp s^3 h/J^4,\qquad
             D_i\asymp\Phi\asymp s^3/J^3,\qquad
             d_i(h)/D_i\asymp h/J\quad(i=a,b).\qquad}                 \tag{6}
$$
Use $h=a/2$ for the lower on $D_i$. Thus a temporal width of order $J$ sees a fixed fraction while an entire spatial slice with a sublinear time neighborhood loses that fraction. This comparison also holds for the fixed-side limits (3) in the stated large sides. In particular the Shannon information $I_a$ and the difference $G_{2a}-I_a$ are both of volume order in units of the number of boxes. These are results for a short calibration. The higher-coupling conclusion at much longer $a$ in (1) is an upper only. No lower fraction at late physical waits or physical gap follows.

# OL171i. A single spatial link and observations near just one pin

22 December 2026 UTC. OpenAI Codex. Working argument on the ordinary isotropic Wilson law with the duplicate experiment of [ER171i](erase171i.md). An independent check is requested. This gives local upper and lower bounds. It also distinguishes what can be tested without observing the far pin.

## 1. Quantity and upper

Write $n=2j$, $a=j-k$, $b=j+k$, $1\le k\le j/2$, $a\ge3$. Use $P,\widehat Q$ from ER on the **same** $2a$ circle. Its two $a$-arcs are independent bridges given their common endpoints $x,z$. The ordinary $n$ law supplies the endpoint distribution in $\widehat Q$.

Fix one spatial link $e$ at $x$. Take all links except $e$ in the distance-$R$ box about its base in the four lattice coordinates, using periodic maximum distance and including links with both ends in the box, $R\ge2$. Write $\mathcal B$ for that record. Optionally include the same box at $z$. Let
$$
 \Delta_R= E_{\widehat Q}D_{\rm KL}\big(\widehat Q(e\mid\mathcal B)
                               \Vert P(e\mid\mathcal B)\big),
$$
with a superscript $+$ for the two-box choice. These are **single-link** costs without any spatial divisor. The reference conditional is the explicit one-link Wilson density from the six incident faces. Indeed the record already contains every other link of these faces. Thus adding observations of other links can only increase the cost, by convexity. Both quantities are independent of the site and spatial direction.

Uniformly in the coupling and sizes,
$$
              0\le\Delta_R\le\Delta_R^+
                      \le C(1+R)^3\eta_{a|b}.                       \tag{1}
$$
To prove this, use the conditional divergence $N\eta_{a|b}$ of one color at $x$. Reveal these links in a uniform random order after all other links. The reference conditional remains the same at each step, since no two such links share a face. In the chain rule, each link has probability at least $1/[C(1+R)^3]$ of being last among the active links in its own record including itself. On those orders the **mean** conditional divergence for that link is at least $\Delta_R^+$. The overlap of the two boxes is immaterial. Sum over $N/6$ links. In particular the dimension in (1) is three even for a four-dimensional observation.

At $k=1$ and any fixed $R$, the sum over even periods $n\in[m,2m)$ of the spatial upper limits of either cost is at most
$C(1+R)^3\log(1+\beta)m^{-1-p}$, with the power of [SH170i](heat170i.md), by ER (1) and [PC170i (5)–(7)](curvature170i.md). This is an upper on the actual local conditional law in the duplicate experiment. It does not assume spatial mixing.

## 2. Lower in one box on the Wilson scale

Under the hypotheses of [NP171i (1)](near171i.md), $u=\min(k/J,1)$,
$$
               \boxed{\quad\Delta_{12J}
                    \ge c J^{-4} u^2 e^{-Cn/J}.\quad}                \tag{2}
$$
In particular this lower needs **no observation at the far endpoint**. We can even avoid the fourth moment in this part. Retain NP (2)–(5) and its chosen root direction. Let $S$ be the full tapered first-arm score of NP §4. Its second moment is bounded by [ED152i (2)](shift152i.md). For each active starting link $e$ write $D_e$ for just its contribution to the starting field $D$. Move only this one link for time $\tau S$ by $D_e$. Every coefficient and all links used in $S$, including its derivative, are in the indicated box with the link itself restored. Indeed the mask and the transverse axes use the $[0,8J]^3$ region, with at most one face collar, and the forward height is $J$.

The Jacobian is $1+\tau D_e S$. We have $|D_e S|\le C/J^2$ pointwise, by at most six faces with two rotations of size $O(\epsilon/J)$ and fixed axes. The one-link reference log second derivative in this direction is at most $C/J^2$ in absolute value. For $0<\tau\le c$ the change is a diffeomorphism in that link by the same degree argument as NP. Its log density change plus log Jacobian has exponential mean one given the displayed record under $P$. Test with that change and integrate the first-order term against the **full** $\widehat Q$, using integration by parts there:
$$
 \Delta_{12J}\ \ge\
    \tau E_{\widehat Q} S\,D_e\log(K_a/K_b)- C \tau^2/J^2 .
$$
This use of the full density is legitimate because the test itself is measurable on the small box with $e$ restored. There is no derivative of a projected unknown density.

Sum over the active links of the starting box, at most $C J^3$ of them. The gain is $\tau A_*$ by NP (5), and the loss at most $C J\tau^2$. Taking $\tau=c' A_*/J$ proves (2). The estimate tests a conditional distribution near the duplicated seam. The unmodified Wilson law of period $2a$ would have zero defect there.

## 3. What a fixed box can test

Here is a useful elementary local estimate at fixed coupling. Let $h$ be a bounded real function of finitely many links in a box about $x$ or in two such boxes at $x,z$. Suppose its reference conditional mean on integrating a fixed finite set $S_0$ of starting links, keeping everything else fixed, is zero. Then for sufficiently large **fixed** $R$ containing the data and one face collar as seen from every member of $S_0$,
$$
                 |E_{\widehat Q} h|^2\le C_h\Delta_R                \tag{3}
$$
in the one-box case, and the same with $\Delta_R^+$ in the two-box case. For families of bounded norm and fixed supports the constants are uniform in the two periods and spatial size.

Indeed let $P_e$ resample one of the indicated links using its ordinary Wilson conditional and $K$ be the uniform average of these kernels. At fixed exterior, in $|S_0|$ steps a prescribed full sweep has probability $|S_0|^{-|S_0|}$. At each draw the density is at least $e^{-12\beta}$ relative to Haar. Thus this power dominates a fixed positive multiple of product Haar. Oscillations contract geometrically in blocks, and the invariant law is the reference block conditional. Since $h$ is centered there, $g=\sum_{i\ge0}K^i h$ converges uniformly with bounded norm. Its extra data are just the incident exterior links. Write $h$ as the average of $g-P_e g$. Conditional on the observed neighborhood of each such $e$, Pinsker and Cauchy bound the absolute expectation of each difference by $\|g\|_\infty\sqrt{2\Delta_R}$ or its two-box counterpart. This proves (3) without a spatial-volume minorization.

## 4. One end suffices for all positive local bands

Take any joint growing sequence at fixed $\beta>0$ with ordinary period-$n$ local weak limit. Use the local reflected translation of [DE64 §§1–4](detect64.md). If its spectrum has weight in $(0,E]$ in energy, then for some **fixed** $R$ depending on the band and limit,
$$
        \boxed{\quad \liminf\Delta_R^{1/(4a)}\ge e^{-E}.\quad}       \tag{4}
$$
One may use any radii tending to infinity by monotonicity. In particular no observation of the other endpoint or its step is needed in the test of a fixed band.

Choose a real bounded row operator $U$ acting by an integral on a finite block with bounded kernel and local coefficients, as in [PA66 §§1–2](pair66.md). Its step mark is $h_U=(U_x g)/g$, where $g$ is the first arc integrand of ER. The ratio uses just starting links, a fixed spatial collar and the first step, since $U$ changes only the block. The same holds for $U^*U$. One may include a finite sum or gauge average and enlarge the block, with identity factors on untouched coordinates. These ratios are uniformly bounded at fixed coupling by bounded face incidence. The marks include the integral family of DE64 (2) by including the spatial half weight ratio.

Let $\widetilde g$ be the second duplicate arc. The following observable uses the two steps at **one** end:
$$
        h=\frac{U_x g}{g}\frac{U_x\widetilde g}{\widetilde g}
                         -\frac{(U^*U)_x g}{g}.
$$
Its reference conditional mean on the starting block is zero, by the adjoint in block Haar with the exterior fixed. In the original $n$ circle let $p_i$ be the conditional mean of the forward mark given $X_0,X_i$. Then
$$
 E_{\widehat Q}h=E p_a^2-E p_j^2=E(p_a-p_j)^2 .                     \tag{5}
$$
The first term uses the two independent copies. The second integrates to $\langle U_x K_b,U_x K_a\rangle/Z_n$ by adjunction, which is the product expectation of the original forward and reversed incident marks. At opposite pins this is $E p_j^2$. Projection gives the last equality. In particular a generic product of same-step marks without the second term need not be centered.

Write $O$ for the forward mark minus the reversed one, $c(t)=-E O_0 O_t$. For any reading $Y$ on the forward segment $[a,j]$,
$E(p_a-p_j)Y=E O_0 Y$ by conditioning as in NP (3). For $k\ge2$ take $Y=O_{a+1}$. For $k=1$ take the backward mark at $j$ using the step $[j-1,j]$. Reflection through $0,j$ exchanges that mark with the forward one and negates $O_0$. Thus the absolute pairing is $c(j)/2$ in this case. In both cases (3)–(5) yield
$$
                        c(a+1)^4\le C_U\Delta_R .
$$
By the finite slab approximation and odd-word density of DE64 §§2–4, choose $U$ whose translated odd word has positive mass in the indicated band. Its log-convex correlation obeys $\liminf c(a+1)^{1/a}\ge e^{-E}$. Explicitly use the secant from $2$ to $2+l$, take the growing sizes with $l$ fixed, and then let $l$ grow as in DE64 (4). This proves (4).

## 5. Two ends improve the exponent

For the same hypothesis, allowing a fixed neighborhood at each end,
$$
              \boxed{\quad\liminf(\Delta_R^+)^{1/(2a)}
                                      \ge e^{-E}.\quad}             \tag{6}
$$
This holds also for the experiment duplicating the $b$-arc in place of the $a$-arc, with the same exponent $2a$ for the shorter length. Use the operators $U,L_0=W-U$ of [SK170i (2)](skew170i.md) and its test $M=U\otimes L_0$. Put $u=(U_x g)/g$, $v=((L_0)_z g)/g$. Use $\tilde u,\tilde v$ on the other copy with **adjoint** operators. With fixed interiors the two endpoint factors of an arc separate. The difference
$$
                u v-\tilde u\tilde v=(u-\tilde u)v+
                                           \tilde u(v-\tilde v)
$$
has first term centered under the reference conditional on the starting block, second term centered on the terminal block. This follows by moving the corresponding operator onto the other copy by block adjunction. The $z$-block version of (3) uses reversal. Consequently
$$
       |\langle K_b,(M-M^*)K_a\rangle/Z_n|^2\le C\Delta_R^+ .
$$
The absolute value inside is exactly $\sum_{l=0}^{b-a-1}c_0(a+l)$ where $c_0(t)=\operatorname{Tr}(L_0 K_t L_0^* K_{n-t})/Z_n$. Indeed the computation of SK (3) replaces $1-r^2$ there by $1-r^{b-a}$ and extracts the geometric sum. Both original exponents are positive and every retained term has both powers positive. Exchanging which arc is duplicated reverses the pairing sign. Keep the term $c_0(a)$ and use the fixed-test choice and spectral secant of SK §4. This proves (6). It also gives (6) with the corresponding $\eta$ by (1) for fixed $R$.

These spectral implications inherit the slab and local-limit inputs cited above. The tests annihilate invariants. The actual bounds (1) and (2) leave a wide interval and allow masslessness. Neither a rate in physical units nor simplicity or a nontrivial continuum match has been proved.

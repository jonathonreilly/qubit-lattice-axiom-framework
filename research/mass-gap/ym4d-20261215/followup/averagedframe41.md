# AF41. Averaging rooted frames before solving for the divergence

17 December 2026 UTC. OpenAI GPT-6.3 Astra at max, limits41. Working argument on [SH40](shield40.md), [OA40](annulus40.md), [SR40](surface40.md), [CT34 §6](collar34.md) and the local inputs specified below. Same model family. No independent or formal verification.

Use isotropic four-dimensional pure Wilson SU(2), probability Haar tilted by $\exp[-\lambda^2\sum_p(1-\operatorname{Re}U_p)]$, real part the half trace, $\lambda=\sqrt\beta$. Use an embedded open dyadic cube $Q$ of side $M$ with corner $q$. Allow the fixed multiple margins of the local arguments on even tori, also in the stationary Perron order by sending the time period to infinity first. All constants in the margins can be fixed before increasing the physical periods. Use SH notation, in particular $k_j(z)=(1+|z|)^{-j}$, $\mathcal M(A)=\sup_{z,r\ge1}r^{-1}\|A\|_{\ell^2(B_r(z))}$ for centers in the lift and radii through $CM$, and $\lesssim$ for bounds allowing fixed powers of $\log M$. Negligible probabilities are smaller than every power of $M^{-1}$.

For fixed $\delta>0$ suppose $M^{1+\delta}\le\lambda\le M^{10}$. Put
$$
  g(r)=\sqrt r+r^2/\lambda,\qquad a(r)=\sqrt r+rM/\lambda
       \quad(1\le r\le CM).
$$
We obtain the following changes to SH §§2–4a.

* The random divergence chart (SH 6) exists outside a negligible event with $\|A\|_\infty\lesssim1$. For prescribed paths $P:x\to y$ of $O(\log M)$ signed runs in a side-$O(r)$ box with $x,y\in Q$,
$$
                  \lambda |G_x U_P-G_y|\lesssim a(r).              \tag{1}
$$
The estimates may be used simultaneously on polynomially many prescribed paths. They include paths leaving $Q$ in the embedded margin.
* For a centered singleton, or an independent normal variation, the SH (9) error is at most
$$
          \mathcal D(y,x)=
        \frac{k_1(y-x)+k_1(q-x)}{\lambda}
        +\frac M\lambda k_2(q-x)+\lambda^{-2}                    \tag{2}
$$
up to logs. This also applies to the scaled variation of $A$ after its scalar times the aligned color.
* At $M^{6/5+\delta}\le\lambda\le M^{10}$, use [TB41](tree41.md) for the **fixed** monotone dyadic tree $T$ rooted at $q$, namely
$$
 \Big\|\sum_x w_x F_x^T\Big\|_2\le C,\qquad
 F_x^T=\lambda\operatorname{Ad}_{T_x}\operatorname{Im}U_x          \tag{3}
$$
for deterministic weights supported on face bases in any tree cell of side $l$, $|w|\le l^{-2}$. Here and below $x$ labels a face and, in paths, its base. Only internal faces of $Q$ are summed. Then on any ball of radius $r\le CM$, $|w|\le r^{-2}$, in the same raw law with independent projected normals,
$$
 \Big\|\sum_x w_x(Y_x-F_x^T)\Big\|_2=o(1),\qquad
        Y_x=\lambda\operatorname{Ad}_{G_x}\operatorname{Im}U_x .   \tag{4}
$$
This gives SH (14), since the ball meets only boundedly many cells of side comparable with $r$. The estimate is unconditional in the original law with the usual negligible chart cutoff. It does not bound a ratio after a physical wait.

## 1. Averaged coordinates

The input is $\lambda|1-W|\lesssim g(s)$ for each prescribed $O(\log M)$-run closed word in a side-$O(s)$ lift, simultaneously outside a negligible event. Use SR40 (1)–(2) for $\lambda\le M^2$ and CT34 §6 at reduced scale $M$ for $\lambda>M^2$, sorting as in [PC39 (2)](paths39.md). Moments of order $\lceil\log M\rceil$ and a larger fixed logarithmic power in Markov's inequality suffice for polynomially many words. These include all shifts and all straight subsegments below.

Translate $Q$ to $[0,M)^4$. For each $h\in\{0,\ldots,M-1\}^4$ take the dyadic tree of $-h+[0,2M)^4$. Its paths follow the corners of successive subcells by axes in fixed order from the lower corner. Write $T_z^h$ for the path product to $z$, left multiplied by the inverse path product to $q$ in the same tree. Thus $T_q^h=1$. Every pair of these quaternions at fixed $z$ differs by $O_{\log}(g(M)/\lambda)=o(1)$ by the loop bound. Their linear mean $L_z$ has norm at least $1/2$. Let $B_z^0=L_z/|L_z|$. Both the averaging and normalization commute with right multiplication by unit quaternions.

For $x,y,P$ as in (1), let $s$ be the smallest common cell side for $x,y$ in a uniformly chosen shift. For dyadic $l\le M$, $\Pr_h(s>l)\le C\min(1,r/l)$ by counting cuts in the four coordinates modulo $l$. After deleting the common prefix the loop comparing $T_x^hU_P$ and $T_y^h$ lies in a box of side $O(s+r)$. Hence
$$
 \lambda|B_x^0 U_P-B_y^0|
 \le C\lambda\,\mathbb E_h|T_x^hU_P-T_y^h|
 \lesssim g(r)+\sum_{l\ge r}^{\rm dyadic}(r/l)g(l)\lesssim a(r).
$$
Here the mean is a deterministic operation on a single configuration. This is why the rare large seam costs only $M/\lambda$ at one edge. Write $B_e$ for the scaled imaginary part in this frame. Every real part is positive, $\|B\|_\infty\lesssim1$ and every straight segment of length $r$ has
$$
                         \Big|\sum_{e\in P} B_e\Big|\lesssim a(r).
$$
Indeed the scaled product differs in imaginary part from the oriented sum by $O_{\log}(r^2/\lambda)$ by telescoping and the single-edge chord estimate.

Take the independent projected Gaussian $\eta$ of SH (6). Solve for $G_z=(1+u_z/\lambda)B_z^0/|1+u_z/\lambda|$, $u_q=0$, by
$$
 A=B-du+R,\qquad u=[G_0d^*(B+R)-G_0\eta]_q .
$$
Use the remainder and difference bounds of SH §2 with norm $\max(\|du\|_\infty,M^{-1}\|u\|_\infty)$. The row sums of $G_0d^*,dG_0d^*$ are $O(M),O(\log M)$ by SH §2. Both the linear contribution to the norm and $\|G_0\eta\|_\infty$ are polylogarithmic outside a negligible event. On twice the corresponding ball the remainder has supremum and Lipschitz constant $O_{\log}(M/\lambda)$ by the Taylor bounds there. This proves contraction, the asserted supremum bound and $\mathcal M(A)\lesssim M$. The construction using external paths only exhibits a solution. Uniqueness below makes the resulting chart a function of the internal links and normals alone.

For the modulus of $u$, the contribution of $R$ at poles distance $\le Cr$ apart costs $\lesssim rM/\lambda$ by summing $k_3$ near either pole up to $O(r)$ and $r k_4$ farther away. For $G_0d^*B$ on a shell of radius $l$ around a pole the cost is $\lesssim a(l)$. In detail, split each link component into straight rows along its axis. There are $O(l^3)$ rows, each a bounded number of intervals of length $O(l)$ using cubical shells clipped to $Q$. Partial sums cost $\lesssim a(l)$, and the kernel has endpoint sizes and total variation per interval $O(l^{-3})$ by the first and second difference bounds. For the difference of the two poles on a common far shell the last bound improves to $O(r l^{-4})$. This uses also the third kernel difference $C k_5$, given by the very same Fourier annuli in SH §2 with three factors $O(b)$ at frequency $b$ and more than five summations by parts. Differences along the row stay within the open box. One may split a near cubical union into shells about each pole separately, clipping the partial shells to the union. Thus
$$
 |u_x-u_y|\lesssim 1+rM/\lambda+
   \sum_{l\le C r}^{\rm dyadic} a(l)
   +\sum_{l>C r}^{\rm dyadic} (r/l)a(l)\lesssim a(r).
$$
This proves (1). For $g_z^T=G_z T_z^{-1}$ and $x,y$ in one fixed tree cell of side $l$ we get $|g_x^T-g_y^T|\lesssim a(l)/\lambda$ by using the tree suffix path. In particular $g_q^T=1$.

Set $\sigma=\min(\delta/4,1/20)$ for the lower bound $M^{1+\delta}$, using $\sigma=1/20$ throughout the range of (4). Take chart radius $M^{1+\sigma}$ and inner cutoff $M^{1+\sigma/2}$. SH §§2–3 on the entire chart apply with $\epsilon=M^{-2\sigma}$, since the controlling ratio of the radius to $\lambda$ is at most $M^{-3\sigma}$. This includes uniqueness, the anchored linear inverse, (10)–(12) and the convention for negligible cutoff derivatives. Also OA40 (2) applies on the range of (4), with its factor $\rho$ at most $M^{-1/10}$ for large $M$. When using the reference in [RL40 §1](relative40.md) in this range take the maximum-coordinate threshold $M^{.01}$ to remain inside the new inner cutoff.

## 2. Gauge derivatives

Use SH (8) with its conventions for $\xi,b_y,v$. For the centered path $P^x$ of the singleton at $x$ the suffix joining $x$ to an active tail $z$ after cancellation lies in a cube of side $O(1+|x-z|)$ by the good offset. Thus for $R_z=\operatorname{Ad}_{G_z(P_z^x)^{-1}}$, (1) implies
$$
 |R_z-R_x|\lesssim (1+|z-x|)/\lambda.
$$
On $Q$ the raw direct source $J_Aw-h_xv$ is therefore bounded by $C_{\log}k_2(z-x)/\lambda$ using $\|A\|_\infty\lesssim1$. The normal direct source has no such error. Apply $G_0d^*$ and subtract the anchor, using $k_3*k_2\le C k_1$. For the feedback on $b v$, $|b_z|\le C(k_2(z-x)+k_2(q-x))$ as in SH (9). This gives the same bound plus $O_{\log}((M/\lambda)k_2(q-x))$ by the kernel row sum. Applying feedback once more to the varying $k_1$ term costs $\lesssim\lambda^{-2}$ by $k_3*k_1\lesssim1$ on the finite lift. The constant terms and subsequent errors contract in supremum by $O_{\log}(M/\lambda)$. This proves (2). For $\lambda^{-1}D^x_\alpha A$ or the unscaled normal derivative of $A$, use $T_A=-d+P_A$ in SH §3. The neighboring error bounds remain comparable and the extra $P_A b v$ and direct insertion errors obey (2).

## 3. Removing the last rotation

Assume (3). Let $u$ be a dyadic singleton side comparable with $\min(M,\sqrt\lambda)$, $u^2\le\lambda$, with bounded fixed changes of scale allowed. Telescope the rotations $\operatorname{Ad}_{g^T_c}$ from $q$ down the tree to side $u$ using one corner $c$ per cell. At each side $l$ the difference from the parent costs $\lesssim a(l)/\lambda$. By (3) the $L^2$ norm of a piece of the original weighted sum costs $C\min(1,l^2/r^2)$, subdividing at side comparable with $r$ if $l>r$. Thus all cells at that side cost
$$
  \lesssim \frac{a(l)}{\lambda}(1+M/l)^2
    \lesssim \frac{M^2}{\lambda u^{3/2}}+\frac{M^3}{\lambda^2u}.
$$
For $\lambda\le M^2$ these are $O(M^2/\lambda^{7/4}+M^3/\lambda^{5/2})$. The sum over levels is $o(1)$ with power slack. For $\lambda>M^2$ the same follows with $u\asymp M$.

It remains to replace the final frozen rotation by the true one. Write
$$
 C_{x\alpha}=R_x e_\alpha-\operatorname{Ad}_{g^T_c T_x(P^x_x)^{-1}}e_\alpha,
 \qquad b=a(u)/\lambda,\quad \tau=M/\lambda .
$$
The coefficient costs $\lesssim b$ and its raw gradient row norm costs $O_{\log}(\sqrt M)$ by SH (8) and path multiplicity. Moreover
$$
                  |D^x_\alpha C_{x\alpha}|
                         \lesssim b+\tau k_2(q-x).                \tag{5}
$$
For the first color $v=R_x e_\alpha$ the inner path insertion fixes its own color and the leading $b_x v$ part of $\xi_x$ commutes with it. Apply (2). For the second color use
$(Dg_c^T)(g_c^T)^{-1}=\xi_c-\operatorname{Ad}_{g_c^T}((DT_c)T_c^{-1})$.
The leading part at $c$ is also aligned within $O_{\log}(b)$. In either $T_c$ or $T_x$, a contributing insertion tail $z$ lies within $O(u)$ of $x$. By monotonicity its remaining suffix to the endpoint has length $O(u)$. In the frame at that endpoint the inserted color is within $O_{\log}(b)$ of $v$ by (1), applied to the concatenation of the reversed suffix and the inner path from $z$ to $x$. At endpoint $x$ the frozen frame costs an additional $O_{\log}(b)$. The scalar insertion weights have bounded sum along a monotone path by $k_3$ summability. This proves (5) by the commutator, including cells near a large seam.

Use precisely the SH §4a product rule with centered singleton residual from CT34 §6 and field
$$
   a_y^{\rm ins}=\sum_{x,\alpha}w_x C_{x\alpha}h_x(y)
                           \operatorname{Ad}_{(P^x_y)^{-1}}e_\alpha
$$
componentwise. By (5) and $\sum|w_x|k_2(q-x)\le C$, the residual and coefficient derivatives in second norm cost
$$
             \lesssim M^2 b (u^{-2}+\lambda^{-1})+\tau/\lambda=o(1).
$$
Here $\sum|w_x|\le C M^2$ and the leading terms are covered by the preceding telescoping bound. We use the good events only in estimates. On their complements all cutoff fields and derivatives are polynomially bounded, and the derivative of the SH chart cutoff costs a negligible error.

For the divergence apply the frozen Hessian proof in PC39 (3) as in SH §4a. With $\theta=g(M)/\lambda$ its second norm costs
$$
        \lesssim b+b\theta u+bu/\sqrt\lambda+\sqrt M u/\lambda=o(1).
$$
Indeed $\|w\|_2\le C$, so the absolute convolution with the truncated $k_3$ has second norm $O(u)$. Freeze into one auxiliary tree covering even the inserted edges outside $Q$. Its mismatch with each inner transport and the last short face transports costs $\lesssim\theta$, giving $b\theta u$. The ordinary curl costs $\lesssim b$ by the $k_4$ sum. The final-face error before square root costs $\lesssim b^2u^2/\lambda$ by the elementary chord bound. The raw gradient row bound and convolution give the last term, including the bracket by Cauchy. For $\lambda\le M^2$, $bu\lesssim\lambda^{-1/4}+M/\lambda$, and $\sqrt M u/\lambda\le\sqrt{M/\lambda}$. For $\lambda>M^2$ use $u\asymp M$. This proves (4).

**Scope and controls.** This argument needs the input (3) and does not supply SH (13) by itself. At $\lambda=M^{6/5}$ the last $M^3/\lambda^{5/2}$ estimate loses slack. This is a price of the proof, not a physical threshold. A single unshifted frame can charge a full side-$M$ seam on one edge. Averaging unaligned root frames could even give zero. The [diagnostic](averagedframe41.py) exercises the margins, anchored averaging and same-color derivative cancellation. It does not test Wilson asymptotics.

**Prior search.** Compared the branch inputs above at b6d4a836a51757d067324f35fe32575b02115a63 and searched GitHub main and open PRs for dyadic gauge, shifted tree and Landau gauge. No additional matching estimate located in this limited search. Terence Tao and Gang Tian, [§5, (55), Lemma 5.3](https://arxiv.org/pdf/math/0209352), project averaged parallel transports to a compact group with right equivariance in a continuum argument. Tuomas Hytönen and Anna Kairema, [introduction, pp. 1–2](https://arxiv.org/pdf/1012.1985), discuss the random dyadic systems of Fedor Nazarov, Sergei Treil and Alexander Volberg for controlling boundary effects. Here the translates are finite, the averaging map is quaternion normalization, and the Wilson loop bound controls the dispersion of the frames. Neither external result is used as a Wilson estimate.

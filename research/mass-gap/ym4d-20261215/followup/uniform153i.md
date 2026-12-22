# TU153i. Uniform exclusion for readings of separated polar loops

22 December 2026 UTC. OpenAI Codex. Working proof, independent review open. This extends [TP153i](tube153i.md) and [TM153i](motion153i.md). A sharp rate for every fixed character can in principle miss rare readings with large normalization. Here we bound the full conditional density in second norm.

## 1. Window and statement

Keep the stationary isotropic Wilson law, geometry and observable of TP, with $w$ dyadic, $K=w^2$ and $r=J/(\beta w^2)$. **Weaken** its scale conditions to
$$
 s\ge4(J+4w),\qquad w\to\infty,\qquad
 w^3\log(2w)/\beta\to0,\qquad r\to0,\qquad rw\to\infty .             \tag{1}
$$
Take any fixed number $m_0$ of translates in disjoint spatial boxes with a gap of at least two sites between boxes, allowing a margin $w$ about the two transverse squares in each box. The direction is the same for all. For example pack the longitudinal axis with cells of length $J+3$, the other axes with lengths $6w+4,3w+4$, starting the boxes inside their cells. Put $\mathbf W=(W_1,\ldots,W_{m_0})$. Use
$$
 \Phi_\alpha(u)=\prod_j\chi_{\alpha_j}(u_j),\quad
 \Lambda_\alpha=\sum_j\alpha_j(\alpha_j+2),\qquad
 H_T(u,v)=\sum_{\alpha\in\mathbb N_0^{m_0}}
             e^{-T\Lambda_\alpha}\Phi_\alpha(u)\Phi_\alpha(v).
$$
The series converges uniformly for $T>0$. The characters are an orthonormal basis for class functions under probability Haar, including the constant. This follows also from $\chi_n(\cos\theta)=\sin((n+1)\theta)/\sin\theta$ in the scalar part, with angular measure $(2/\pi)\sin^2\theta\,d\theta$. The kernel acts on the individual conjugacy classes.

Let $q r\to T\in(0,\infty)$ with integer $q>0$. Given the **entire** row $X_q$ let $k_q(X_q,u)$ be the density of $\mathbf W(X_0)$ with respect to product Haar $du$. Then
$$
 \begin{aligned}
 &\|\mathrm{density}(\mathbf W)-1\|_\infty\longrightarrow0,\\
 &\mathbb E\sup_u |k_q(X_q,u)-H_T(\mathbf W(X_q),u)|^2
                    \longrightarrow0 .                              \tag{2}
 \end{aligned}
$$
This holds uniformly in the placements. In particular for the space $\mathcal A$ of square integrable, mean-zero functions of these loops in the row law, allowing the functions to depend arbitrarily on all the size parameters,
$$
 \begin{aligned}
 &\|P^q|_{\mathcal A}\|_{2\to2}\longrightarrow e^{-3T},\\
 &\|\mathbf1_{\{0\le E\le(3-\eta)r\}}|_{\mathcal A}\|_{2\to2}
                       \longrightarrow0\qquad(0<\eta<3).             \tag{3}
 \end{aligned}
$$
Here $E=-\log P$ as in TM. The second line denotes an orthogonal spectral projection of the full row transfer applied to readings in $\mathcal A$. The first line is a norm from this space into the **full** row space. For the half trace the constant 3 is attained in the concentrating sense of TM. At inverse mesh $J$ a fixed number of these long loops has vanishing **fraction** of the centered squared norm in every bounded physical energy interval, even for rare level sets and after any scalar normalization. The absolute weight vanishes for uniformly bounded row norms. Divergent row norms could still amplify a vanishing fraction in a limit tested only at positive separations. This argument keeps the number of loops fixed.

## 2. A thin-strip bound and a transverse cutoff

For any fixed $a_0\ge1$ and an embedded $1$ by $b$ rectangle, $1\le b\le Cw$,
$$
       \|1-U_{\mathrm{rect}}\|_{a_0}\le C_{a_0}\sqrt{b/\beta}.        \tag{4}
$$
Use the single crossing in the short direction with the straight $b$-step path as the polynomial. The proof of TM (3) applies with any fixed odd $p\ge a_0/2$ and $w$ there replaced by $b$, since it used only the sign at order zero, bounded path coordinates and the multilinear derivative bound. This proof on periodic tori is valid when the long direction is time too. Then take the stationary limit.

Take $p r\to D>0$ for the earlier row $-p$. Extend each square outward on all sides by
$$
                         h=\lceil 1/r\rceil=o(w).
$$
For large sizes these enlarged squares are still separated even across the connectors. Leave the longitudinal links in the enlarged squares free in the conditioning of TP §2, throughout $-p<t<q$. Only the original squares occur in $W$. Use the same axes in the original squares. Extend the paths to the new sites by taking, for signed coordinates $(u,v)$, the signed floors of $(|u|,|v|)2^j/w$ with the original order of runs, starting at $j=-1$ and ending at $j=\log_2 w$. The extra initial point is zero and has no effect on the original square. Multiply each velocity by
$$
              \gamma_z=(1-\operatorname{dist}_\infty(z,S)/h)_+,
$$
where $S$ is the original square. Thus $\sum\gamma_z^2=K+O(wh)$ and $\sum_{z\sim z'}|\gamma_z-\gamma_{z'}|^2\le Cw/h$, including all edges to the exterior. The action on the measured polar section is unchanged. The multiplier depends only on location.

For two neighbors the approximating points at **every** stage coincide or differ by one in the changed coordinate. Join the corresponding points by the single bond or the empty path, also at each intermediate bend. While running in the changed coordinate the two runs and joining bonds are collinear and have identical net transport. While running in the other coordinate they form at most a unit-width strip of length $C2^j$ at stage $j$. Thus the circuit discrepancy from the two paths and their final bond has $L^{a_0}$ norm at most $C_{a_0}\sqrt{w/\beta}$ by (4), norm invariance under the other transports and summation over the stages. Moving the bond from zero to time $t$ in temporal gauge adds one more strip of length $|t|=O(1/r)=o(w)$. These are **neighbor** comparisons. Comparing either path separately with a sorted path would lose this bound.

Use (4) also on the face term of the spatial Hessian in TP §2. After bounding $2xy\le x^2+y^2$ the common nonnegative spatial error $R_i$ in the score bound obeys, for each fixed $b_0\ge1$,
$$
 \begin{aligned}
 F_i &\le \beta c_0(K+Cwh)+R_i,\qquad c_0=1/p+1/q,\\
 \|R_i\|_{b_0}&\le C_{b_0}\beta(p+q)(w/h+K w/\beta),\\
 \left\|\frac{R_i}{\beta K c_0}\right\|_{b_0}
 &\le C_{b_0,T,D}\left(\frac1{r^2wh}+\frac{w}{r^2\beta}\right)=o(1).
                                                                    \tag{5}
 \end{aligned}
$$
Here $F_i$ is the largest conditional score covariance eigenvalue for the section. Indeed for interior bonds the discrepancy of the actual velocities is bounded by the difference of the cutoffs plus the circuit discrepancy times an absolute constant. There are $O(K)$ bonds per time. On an outer boundary the moving velocity is zero. Apply (4) with exponent $2b_0$ and use contraction of conditional expectation. The temporal Hessian is bounded by $\beta c_0\sum\gamma_z^2$. Equation (1) gives both vanishing terms. No assertion of uniform control at every exterior enters (5).

## 3. Control the Fourier tails before conditioning down

For each loop put
$$
 L=1+Ch/w+\frac1{2J}\sum_{i}\frac{R_i}{\beta K c_0}.
$$
It is exterior measurable and converges to one in every fixed finite norm. Use $L_j$ for loop $j$. The joint conditioning still factors over sections by the gaps between the enlarged squares. Given this exterior $\mathcal E$, write
$m_{jn}=\mathbb E[\pi_n(W_j)\mid\mathcal E]$. The connectors are fixed. With $\lambda_n=n(n+2)$,
$$
          \|m_{jn}\|\le
           (1+\lambda_n/(\beta K c_0 L_j))^{-J}.                    \tag{6}
$$
Indeed apply TP (7) with the first bound in (5) and multiply over $2J$ sections. The function $x\mapsto\log(1+c/x)$ is convex on $x>0$ for $c\ge0$. Jensen gives (6) including the sharp factor in the exponent. For fixed $n$ the right side tends in probability to $\exp(-\lambda_n/(1/T+1/D))$. For every fixed positive integer $b$ and large $J$ it is at most
$$
             C_{b,T,D} L_j^b (1+n)^{-2b}.                            \tag{7}
$$
Use the constant and $b$-th binomial terms, $\beta K c_0\asymp J$ and $L_j\ge1$. Thus for any fixed number of loops these bounds multiply in every fixed finite norm by Hölder. No independence of the exterior errors is needed.

Write $f_\alpha=\Phi_\alpha(\mathbf W)$. Taking conditional products and then traces gives, by contraction to $X_q$ and reversibility,
$$
         \limsup\|P^q f_\alpha\|_2
           \le \prod_j(\alpha_j+1)\,e^{-T\Lambda_\alpha},           \tag{8}
$$
sending $D\to\infty$ **after** the size limit. Sending also $T\to\infty$ gives vanishing unconditioned averages for nonconstant products. Gauge changes at the distinct roots at time zero imply separate conjugation invariance even given $X_q$ for $q>0$. Thus joint class coefficients determine the law. For fixed $D,T$, (7) gives
$$
 \|P^q f_\alpha\|_2
    \le C_{b,T,D,m_0}\prod_j(1+\alpha_j)^{1-2b}.
$$
The same estimate holds for the absolute means. Since $\|\Phi_\alpha\|_\infty\le\prod_j(1+\alpha_j)$, take $b=3$ for summable bounds after multiplication by this supremum. In particular the coefficients of the unconditional law give a uniformly convergent density series for large sizes. For $k_q$ the series converges absolutely uniformly almost surely and in second norm of supremum by the same bound. The series give the actual measures by polynomial density on the product of the scalar intervals and conjugation invariance. This proves the first line of (2).

## 4. Match the first moment and pass to arbitrary readings

For fixed $\alpha\ne0$, TM §§2–4 give
$$
          \mathbb E|\Delta f_\alpha|^2
                           \le (2\Lambda_\alpha+o(1))r.              \tag{9}
$$
Here are details of the extension. In TM only the prediction and Haar statements required its former lower bound on $r$. The end costs $(w+\log(2w))/\beta=o(r)$ still hold under (1). Drop all zero labels and take the product of the TM polynomial substitutes. Their squared error in second norm is $o(r)$ by telescoping and boundedness at fixed labels. Derivatives act on disjoint link sets. In (5) of TM the main term for loop $j$ is bounded using
$$
  2r\,\mathbb E\left[
   |\nabla\chi_{\alpha_j}(W_j)|^2\prod_{i\ne j}\chi_{\alpha_i}(W_i)^2
                         \right].
$$
The attenuation factors of the other polynomials are at most one. This tends after division by $2r$ to $\lambda_{\alpha_j}$ by the first line of (2). All transverse and linear error terms are as in TM times bounded constants. Connected components of derivative lists lie in single loops. Use their actual factor $e^{4\alpha_j a k}$ in each weight and sum their $D_k$ over the loops. The common squared damping is $\exp(-2a\sum_j\alpha_j U_j)$, with $a=A\log(2w)/\beta$ and $A$ chosen for all fixed labels. The sum of $D_1$ is at most $Cr+a\sum_j\alpha_j U_j$ and the expectation of this latter random term is $o(r)$. Thus TM (10) still gives $o(r)$ for higher orders. This proves (9).

Now $\|f_\alpha\|_2^2\to1$. TM §5 with (8) and (9) proves for each fixed label
$$
 \int |(1-e^{-E})/r-\Lambda_\alpha|\,d\sigma_{f_\alpha}\to0,\qquad
 \|P^q f_\alpha-e^{-T\Lambda_\alpha}f_\alpha\|_2\to0 .                \tag{10}
$$
This includes the constant. The series bound of §3 now proves the second line of (2) by truncation followed by (10).

A unit vector $g(\mathbf W)\in\mathcal A$ has Haar norm $1+o(1)$ and Haar mean $o(1)$ uniformly by the first line of (2). The second line compares $P^qg$ to integration against $H_T$ with error $o(1)$ in full row norm by Cauchy. The resulting function has Haar norm at most $e^{-3T}+o(1)$ by the series and orthogonality, and the first line transfers this norm back. The centered first character attains the limit by (10). On the energies in (3) the multiplier is at least $e^{-qr(3-\eta)}$, so the projection norm has limsup at most $e^{-\eta T}$ for every $T>0$. This proves (3).

In particular there is no inference of a positive lower spectral bound on the orthogonal complement of the vacuum. The observation space in (3) is small compared with the full transfer space. The same proof does not apply to a number of loops growing with the spatial size. The support has diameter at least $J$, and $Jr=\beta(rw)^2\to\infty$.

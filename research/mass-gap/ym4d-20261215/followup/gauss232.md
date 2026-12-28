# GP232. A signed Gaussian pair bound and transfer through two Wilson caps

28 December 2026 UTC. Same-lineage working argument. Section 1 is an exact Gaussian inequality. Section 2 uses the uniform conditional cap estimates in [the cap argument](cap232.md), [TG228 §§2–3](tangent228.md) and the rotation plane of [RP231](critical231c.md). Sections 3–5 sum the comparison with separate endpoint coefficients. No independent verification, empirical input or continuum gap is claimed.

## 1. The Gaussian inequality

Let $X,Y$ be standard real Gaussian vectors of the same finite dimension, with joint Gaussian law and cross covariance $D=\operatorname{diag}(d_j)$, $0\le d_j\le\rho<1$. Such coordinates can be obtained by separate whitening and orthogonal transformations. Write $A=I-D^2$, $Z_1=A^{-1/2}(X-DY)$, $Z_2=A^{-1/2}(Y-DX)$. For a real square-integrable function $f(X,Y)$ put
$$
 g_1=f-E(f\mid Y),\quad b_1=E(Z_1 g_1\mid Y),\quad
 n_1=\|g_1\|^2-\|b_1\|^2
$$
and interchange the variables for index two. Norms use the actual probability. Then
$$
 \boxed{\quad W=E[g_1 g_2+b_1^t D b_2]\ \ge\
                   -\tfrac{\rho^2}{2}(n_1+n_2).\quad}                 \tag{1}
$$
The means of the scores are included. For any strictly larger coefficient in place of $\rho^2$, equality holds only for affine $f$ up to null sets.

Decompose the Gaussian space by the Hermite degrees $k_j$ in the independent two-dimensional planes $(X_j,Y_j)$. The degree in a plane is total degree in two independent whitened normal coordinates there. Conditional projections preserve this decomposition, and the $j$-th innovation coefficient lowers $k_j$ by one on both sides. Thus all the displayed forms split by the same multi-index $k$. Degree zero costs nothing. Degree one gives $W=n_1=n_2=0$ by direct substitution.

Fix total degree at least two, first with all $d_j>0$. Write $H_k$ for the normalized product of probabilists' Hermites. Put
$$
 x=H_k(X),\quad y=H_k(Y),\quad p=\langle x,y\rangle=\prod_j d_j^{k_j},
 \qquad
 U_j=Z_{1j}H_{k-e_j}(Y),\quad V_j=Z_{2j}H_{k-e_j}(X),
$$
using only active indices $k_j\ge1$. View the two orthonormal lists as column maps $U,V$. Then
$$
 U^*y=V^*x=0,\quad U^*x=V^*y=l,\quad
 l_j=p\sqrt{k_j}\sqrt{1-d_j^2}/d_j,\qquad
 U^*V=ll^t/p-\operatorname{diag}(p/d_j^2).                            \tag{2}
$$
For example multiply the generating exponentials in $Y,X$ at arguments $s,t$ and take expectation to get $\exp(s^tDt)$. Inserting $Z_{1j},Z_{2h}$ together multiplies this by
$-\delta_{jh}d_j+\sqrt{1-d_j^2}\sqrt{1-d_h^2}\,t_j s_h$.
Read the coefficients of $s^{k-e_j}t^{k-e_h}$ with square-root factorial normalizations. On the diagonal the answer is $-p+(k_j-1)p(1-d_j^2)/d_j^2$, also when $k_j=1$. A single insertion gives $l$.

Write $f=ax+cy+r$ in this degree, $r\perp x,y$, and $u=\sqrt{1-p^2}a$, $v=\sqrt{1-p^2}c$. The marginal coefficients of the scores are $B_1=U^*f$, $B_2=V^*f$. Thus $\|g_1\|^2=u^2+\|r\|^2$ and similarly at two. The residual pairing is $\|r\|^2-puv$ and the score pairing is $p B_1^t B_2$ since $d_j\prod_i d_i^{k_i-\delta_{ij}}=p$. Therefore
$$
 W+\tfrac p2(n_1+n_2)
  =(1+p)\|r\|^2+\tfrac p2[(u-v)^2-|B_1-B_2|^2].                     \tag{3}
$$
Now $B_1-B_2=l(u-v)/\sqrt{1-p^2}+(U-V)^*r$. Give the input $(u-v,r)$ squared norm $(u-v)^2+2(1+p)\|r\|^2/p$. The matrix of this map times its adjoint is
$$
 \frac{ll^t}{1-p^2}+\frac p{1+p}
 \left[I-U^*V-\frac{ll^t}{1-p}\right]
       =\operatorname{diag}\left(\frac p{1+p}(1+p/d_j^2)\right)
       \le I.                                                       \tag{4}
$$
Indeed $(U-V)^*(x-y)=2l$ and the columns are orthogonal to $x+y$. The last inequality uses $p\le d_j$ for every active index. This proves (3) is nonnegative, and $p\le\rho^2$ gives (1). Allow zero correlations by continuity of each finite-degree calculation in a fixed whitened model $Y,Z_1$, with $X=DY+A^{1/2}Z_1$. Sum using completeness of Hermites and continuity of the original quadratic forms.

If the coefficient is strictly larger, equality forces both $n_i=0$. Thus $f$ is separately affine almost surely, hence a sum of affine terms and $X^t M Y$. To justify this, joint and product Gaussian null sets coincide. Take the affine-in-$X$ representation at a full-rank list of dimension plus one values of $X$ where the other representation also holds for almost every $Y$, by Fubini. Invert that finite system to see each coefficient is affine in $Y$. For the bilinear term, $g_1=(X-DY)^t M Y$, $g_2=X^t M(Y-DX)$. In the Gaussian fourth moment, the pairing of $X-DY$ with $Y-DX$ has covariance $-DA$ and cancels the score term. The remaining contribution is $\|A^{1/2}MA^{1/2}\|_{\rm F}^2$. It is strictly positive for $M\ne0$. Affine terms have no cross contribution by parity and degree.

## 2. A uniform estimate for the Wilson signed residual

Condition on a cofacial exterior as in TG228, with pair density proportional to $\exp(\beta\Phi)$ on two unit quaternion spheres, $\Phi=x\cdot y+a\cdot x+c\cdot y$. Assume maximizing strengths $\lambda,\mu\ge b>1$ and fix two sufficiently small chord caps about the maximizers. Write $C_0$ for their product. Below we use the cap estimates of [the cap argument](cap232.md) for fixed $b$ (in particular $1.19$). We require exponentially small full probability outside $C_0$, exponentially small conditional probability of leaving either cap given a point in the other, the scaled joint Gaussian limits with moments, and Hilbert–Schmidt convergence of the conjugated cap ratio kernel with any fixed polynomial weight in the scaled coordinates. The latter follows from its squared Gaussian majorant. The constants can depend on $b$ and the caps.

Use **full** pair expectation and RP231's $g_i,b_i,\phi_i,K_i$ in transported frames, omitting $q_i$. Put
$$
 \begin{split}
 &n_i=\|g_i\|^2-\|b_i\|^2,\quad m_i=E K_i,\quad M_i=K_i-m_i,\quad
 T_i=t_i(m_i),\quad p_i=g_i-T_i,\\
 &D_0=\sum_{\ell=i,j}\|g_\ell\|^2,\quad
 R_0=\sum_{\ell=i,j}E1_{C_0^c}|g_\ell|^2,\quad
 A_0=\sum_{\ell=i,j} E\|K_\ell\|_{\rm F}^2\le2D_0,\quad
 e=\frac{1-(x_*\cdot y_*)^2}{\beta}+\frac1{\beta^2}.
 \end{split}
$$
Here $t_i(M)=-\sqrt\beta\,\langle M x,a+y\rangle$ and similarly at $j$. For every fixed $\delta>0$ there are $c_0,c_1,C>0$ such that uniformly for large $\beta$
$$
 \begin{split}
 E[g_i g_j-\operatorname{Hess}_{ij}V[K_i x,K_j y]]
 &\ge -\tfrac12((\lambda\mu)^{-1}+\delta)(n_i+n_j)
      +c_0(\|p_i\|^2+\|p_j\|^2)\\
 &\hspace{8mm}-C(e A_0+R_0+e^{-c_1\beta}D_0).                       \tag{5}
 \end{split}
$$
No smallness of $R_0$ is inferred from the ordinary cap probability.

**Center before restricting.** On the full pair put $r_i=g_i-t_i(K_i)$. RP231 (4) holds exactly with this choice, by full Haar integration by parts. When $y$ lies in its cap, $s_i\ge b-\operatorname{radius}>1$ uniformly and $\phi_i>1$ at large coupling. On that entire $x$-fiber $r_i=g_i-Z_i\cdot b_i$, orthogonal to the constant and the three transverse scores. Off this set $\|r_i\|^2$ costs at most $C R_0$ there by conditional projection and the denominator $\max(1,\phi_i)$ in $K_i$. The same statements apply with the indices reversed. In particular
$$
     |E T_i r_j|\le C\sqrt{e A_0 n_j}+C e^{-c\beta}D_0 .             \tag{6}
$$
Indeed on $x$ in its cap use the full conditional law of $y$. The radial coefficient after removing constants and transverse terms is bounded by
$C\sqrt{\beta A_0}\sqrt{1-(x\cdot n_j(x))^2}$,
where $n_j(x)$ here denotes the **pole**, and the radial variance is $O(\beta^{-2})$. The pole is Lipschitz there, so averaging the squared sine costs $O(1-(x_*\cdot y_*)^2+\beta^{-1})$. On $x$ outside, $|T_i|\le C\sqrt{\beta A_0}$ and the ordinary probability is exponentially small. In the rest of this section use $\nu_i,\nu_j$ for the poles to distinguish them from the scalar errors $n_i,n_j$.

Use $\|\cdot\|_c$ and $E_c$ for the normalized cap pair. The off-cap squared norms of $p_i$ and $M_i$ in full measure cost at most $C(R_0+e^{-c\beta}D_0)$ in total. For $K_i$ first split off $y$ outside, where conditional projection bounds its second moment by twice the corresponding residual cost. For $y$ inside, $K_i$ is independent of $x$ given $y$, so the omitted conditional probability pays the exponential. This also bounds the omitted mixed Hessian of $M_i,M_j$. Conditional centering of $p_i$ in the cap changes it in cap norm by $O(e^{-c\beta}\sqrt{D_0})$, since the full conditional mean vanishes and the omitted integral is bounded by conditional Cauchy. The transverse score projection obeys the same omission bound, allowing a polynomial factor in $\beta$ absorbed by reducing $c$.

Here are the precise small errors needed below. On the caps let $w_i=M_i\nu_i$, $B_i=\phi_i\widetilde w_i$ in the three transported coordinates. Write $P=\|p_i\|^2+\|p_j\|^2$. Then
$$
 \begin{split}
 &\|B_i\|_c\le C\sqrt P,\qquad
 |E_c B_i|\le C\beta^{-1/2}\sqrt P+C\beta^{-1}\sqrt{A_0}
                         +Ce^{-c\beta}\sqrt{D_0},\\
 &\|M_i x-w_i\|_c\le C\beta^{-1/2}\sqrt P+C\beta^{-1}\sqrt{A_0},\\
 &\|\operatorname{Proj}_{\mathcal K_c}(p_i-p_j)\|_c
                       \le C\sqrt{eA_0}.                            \tag{7}
 \end{split}
$$
Here $\mathcal K_c$ is the orthogonal complement of both marginal spaces in the cap law. For the first bound $B_i$ is the full conditional first score of $p_i$ on $y$ inside. To see the next two, $K_i$ has zero compression to $\nu_i^\perp$, so $M_i$ is the skew plane determined by $w_i,\nu_i$ minus the compression of $m_i$ to $\nu_i^\perp$. The latter compression has cap second norm at most $C\beta^{-1/2}\sqrt{A_0}$. Indeed compress the full mean at $x_*$ first, using Cauchy and the second moment of the pole displacement on $y$ inside, with exponentially small ordinary tail on $y$ outside. Change back to the moving pole on the constant matrix. Thus $\|M_i\|_c\le C(\sqrt P+\beta^{-1/2}\sqrt{A_0})$. In the mean score replace the coefficient map by its value at the maximizing pole with $\phi_i=\sqrt\lambda$. Its operator variation has cap second norm $O(\beta^{-1/2})$ by the conditional pole formula. The constant map costs only the exponentially small change of the zero full mean. For $M_i(x-\nu_i)$ use the conditional squared displacement $O(\beta^{-1})$. Finally $g_i-g_j$ is additive in the two marginals and vanishes under the indicated projection. From $T_i$ only $-\sqrt\beta\langle m_i(x-x_*),y-y_*\rangle$ remains. Compress between the two tangent planes, with norm at most $C(\beta^{-1/2}+\sqrt{1-(x_*\cdot y_*)^2})\sqrt{A_0}$ by the preceding compression bound. The radial terms have one additional displacement factor. The cap moments through order six give the last bound of (7).

**Uniform coercivity.** Apply Young to (6) with an arbitrarily small part of $\delta$. It suffices to prove (5) for the centered pairing of $p_i,p_j$ less the Hessian pairing of $M_i,M_j$, with coefficient $(\lambda\mu)^{-1}+\delta/2$ on the non-score bill. If no such constants exist, take $\beta\to\infty$ with trial positive coefficient $1/k$ and error constant $k\to\infty$. Fix $c_1$ smaller than the exponential rates above. The centered pairing is bounded below by $-C(P+eA_0+R_0+e^{-c_1\beta}D_0)$ by (7), the off-cap bounds and the ambient mixed Hessian formula. A violating sequence thus has $P>0$ and after rescaling $P=1$,
$$
                eA_0+R_0+e^{-c_1\beta}D_0\to0.
$$
The non-score costs stay bounded by the strict coefficient. On the cap replace $p_i,p_j$ by their conditionally centered versions with vanishing errors. The projections on $\mathcal K_c$ differ by $o(1)$ by (7). As in TG228 (3), each centered version splits into $h_i^c a(x)$ or $h_j^c d(y)$ and that projection, where the cap marginal functions are centered and have bounded norms by the uniform strict correlation bound. Replace both projections by their common average $r$ at $o(1)$ cost. The pair now comes from $a(x)+d(y)+r$.

Use scaled charts conjugated by square roots of the corresponding densities, extended by zero as in TG228. Along a subsequence the poles, strengths and frames converge. Take weak limits of $a,d,r$ in these fixed Lebesgue spaces. The joint limit of $r$ remains orthogonal to both marginals. For clarity, the embedding of a marginal function into the joint chart multiplies by the square root of the opposite conditional density. This embedding and its adjoint converge strongly on fixed inputs by Gaussian convergence for fixed scaled conditioning argument, first on compactly supported bounded tests then by their uniform norm bounds. The same holds after multiplication by any one transverse score on its conditional fiber, by the uniform conditional second norm bound and Gaussian domination for compact conditioning arguments. Thus the centered residuals and score coefficients converge weakly to those of the limiting Gaussian reading. The cap transverse coefficients of $p_i$ differ from $B_i$ by $o(1)$ as above. Since $r_i=p_i-Z_i\cdot B_i$ on the caps and its full squared integral on the good fibers is bounded by $n_i$, weak lower semicontinuity bounds the limiting non-score cost by $\liminf(n_i+n_j)$ for the sum. The mean scores vanish by (7).

The mixed marginal contribution to $E_c p_i p_j$ converges by the norm convergence to a compact operator of $T_c(I-T_c^*T_c)$, where $T_c$ maps the centered first marginal to the second. The remaining contribution $\|r\|_c^2$ is weakly lower semicontinuous. For the negative Hessian pairing replace the velocities by $w_i,w_j$ using (7). Their coefficient pairing uses the cap ratio kernel times the matrix of the two moving tangent frames divided by $\phi_i\phi_j$. This kernel converges in Hilbert–Schmidt norm by boundedness of the multiplier and the Gaussian majorant. Its limiting multiplier is $C/\sqrt{\lambda\mu}$ for the tangent frame pairing matrix $C$. After separate orthogonal changes diagonalizing $C$, the limiting joint precision has diagonal blocks $\lambda I,\mu I$ and mixed block $-C$. Standardizing the marginal coordinates then gives exactly the canonical correlations $d_j$ equal to the singular values of $C/\sqrt{\lambda\mu}$ and precisely the innovations of §1. In particular $\rho=1/\sqrt{\lambda\mu}$ is admissible.

By (1) and the strict coefficient slack the limiting signed form with the non-score bill is nonnegative and can vanish only for an affine reading. The violating sequence has limsup at most zero. The vanishing mean scores force the affine reading to be constant. Thus the weak limits of the centered marginals and $r$ are zero, and necessarily $\|r\|_c^2\to0$ and $n_i+n_j\to0$, since both enter with positive coefficients and the compact pairings tend to zero. The score map on a marginal $a(x)$ has kernel $Z_i$ times the cap ratio kernel after conjugation and is norm convergent to a compact operator by the polynomial majorant. Subtraction of its conditional mean term costs $o(1)$ since the omitted tail is exponentially small. The common remainder tends to zero in norm. Thus both score coefficients tend to zero in norm. The off-cap bound now contradicts $P=1$. This proves (5).

## 3. Payment and limits

The $eA_0$ bill can also be paid by staple deficits and a second-order error. Apply the proof of [RP231 (11)](critical231c.md) on these caps with full means. In detail multiply $1-(x_*\cdot y_*)^2\le3(|x-y|^2+|x-x_*|^2+|y-y_*|^2)$ by $\|K_i\|_{\rm F}^2$. The first term is bounded in expectation by $C E[(6-s_i)|g_i|^2]+CA_0/\beta$ by conditioning on $y$ as there. For the displacements use the pair second moments on $m_i$, bounded displacements on $M_i$, and (7) with the off-cap bound for its second norm. Multiplication by $\beta^{-1}$ allows absorption of $CP/\beta$ into (5). This leaves $C\sum_{\ell=i,j}E[(6-s_\ell)|g_\ell|^2]/\beta+C D_0/\beta^2+C R_0$.

Thus where $\lambda\mu>18$ with a fixed strict margin, even all eighteen ordered neighbors can be paid from the diagonal non-score budget, with a sufficiently small fixed $\delta$ and comparable deterministic weights. Where $\lambda\mu\le18$ this counting argument is insufficient. At equal scalar correlation $d$ the choice $f=H_2(X)+H_2(Y)$ attains equality in (1) at $\rho=d$. There is no uniform improvement of that coefficient for arbitrary Gaussian readings. Applying (5) to the actual weak pairs requires the separate weighted cap and exterior estimates. Neither a slow-state exclusion nor a physical gap follows.

[Finite controls](gauss232.py) test the Gaussian identities and the sharp coefficient. They do not test the uniform cap limit. Reused the searches in TG228, CF229, RP231 and the cap argument. The Gaussian computation uses the Hermite generating function directly. No external theorem or formal standing is claimed.

## 4. Unequal prices and charging one endpoint at a time

In fact
$$
                   W\ge-\rho^2\sqrt{n_1 n_2}.                       \tag{8}
$$
To see this take $z>0$, $\alpha=\sqrt z$, $\gamma=1/\sqrt z$, $t=z+z^{-1}$. At each degree of total order at least two the identity replacing (3) is
$$
 W+\tfrac p2(z n_1+z^{-1}n_2)
    =(1+pt/2)\|r\|^2+\tfrac p2[(\alpha u-\gamma v)^2-
                                    |\alpha B_1-\gamma B_2|^2].
$$
The projection of $\alpha U-\gamma V$ on $\operatorname{span}(x,y)$ has column Gram $(t+2p)ll^t/(1-p^2)$ by inverting the two-by-two Gram matrix. Thus the map from $(\alpha u-\gamma v,r)$ with squared norm $(\alpha u-\gamma v)^2+(2+pt)\|r\|^2/p$ to $\alpha B_1-\gamma B_2$ has output Gram
$$
 \frac{ll^t}{1-p^2}+
 \frac p{2+pt}\left(t I-2U^*V-\frac{t+2p}{1-p^2}ll^t\right)
 =\operatorname{diag}\left(\frac{p(t+2p/d_j^2)}{2+pt}\right)\le I .
$$
Treat zeros by continuity as in §1. Sum first using $p\le\rho^2$ and then minimize over $z>0$, including the two one-sided limits if a cost is zero. The choice $f=aH_2(X)+cH_2(Y)$ in one coordinate with $a,c>0$ attains (8) at $\rho=d$.

For any fixed $0<\kappa<1$ the proof of (5) applies simultaneously on $\kappa\le z\le\kappa^{-1}$ with $z n_i+z^{-1}n_j$ in place of $n_i+n_j$. Indeed the Young cost in (6) can be taken at most $\delta\kappa(n_i+n_j)/4+C_{\delta,\kappa}e A_0$ in total, retaining the strict weighted coefficient $(\lambda\mu)^{-1}+\delta/2$ in the coercivity proof. The positive bill still controls $n_i+n_j$ at fixed $b,\delta,\kappa$. A sequence violating uniformity has a subsequence with convergent prices in this interval, so the weak lower bound goes through with their limiting values. Equality in the limit still forces both non-score costs to vanish, then the affine conclusion follows exactly as in §1. This gives common $c_0,c_1,C$ in (5) depending only on $b$, caps, $\delta,\kappa$, including the absorption in §3. No uniformity as $\kappa\downarrow0$ is asserted.

Thus one may choose $z=\mu/\lambda$ separately at each exterior since both strengths lie in $[b,6]$. The endpoint bills before multiplying by $q_iq_j$ are then
$$
     \tfrac12(\lambda^{-2}+\delta\mu/\lambda)n_i
         +\tfrac12(\mu^{-2}+\delta\lambda/\mu)n_j .                 \tag{9}
$$
At zero slack the $n_i$ coefficient is independent of the opposite strength. The maximizing strength at that link can depend on which pair was conditioned. To compare with actual $s_i$ use $|s_i-\lambda|\le|y-y_*|$ on the cap and the off-cap residual bill. These inequalities still require control on low-strength links.

## 5. Summation on the actual Wilson modes

Use the hypotheses of [CP232](cap232.md), in particular full free stars for links of positive weight, along with the notation of RP231 §1. Now $n_i$ in the coefficients below is replaced by the conditional function
$$
    \mathcal N_i=P_i|g_i|^2-|b_i|^2\ge0,\qquad
    N=\sum_i q_i^2 E\mathcal N_i.
$$
This function omits the link itself. For any fixed $\sigma>0$ there exist $C_\sigma,c_\sigma>0$ such that for all sufficiently large $\beta$ and all real square-integrable $f$,
$$
\begin{split}
 E\operatorname{Hess}V[v,v]+Y+\frac{X}{3\beta}
  +\sum_i q_i^2 E\left[
    \left(1-\sigma-\frac{18}{\max(1,s_i)^2}\right)\mathcal N_i\right]
 &\le \|H_q f\|^2+C_\sigma\left(\frac F\beta+
              \frac X{\beta^2}+\eta^2D+\|H f\|^2+e^{-c_\sigma\beta^{1/3}}D\right).
                                                                    \tag{10}
\end{split}
$$
In particular **there is no unestimated weak mixed term**. The displayed signed non-score coefficient can still be negative. This bound is an alternative to (and need not dominate) RP231.

For the proof take the cap radius in CP232 as small as necessary after fixing $\sigma$. Its proof of (3) works by decreasing the fixed force threshold so $10\sqrt 2 a$ lies below both the cap radius and $1/100$. Constants and the required neighborhood size may depend on $\sigma$. At every retained pair, **including** the strong pairs, use (9) and the §3 payment. The $n_i$ there equals the pair mean of $\mathcal N_i$. For $y$ in its cap one has $|s_i-\lambda|$ at most the radius, so $\lambda^{-2}\le\max(1,s_i)^{-2}+C\,\mathrm{radius}$. For $y$ outside its cap the integral of $\mathcal N_i$ is bounded by the off-cap cost at $i$, since the indicator omits $x$. Do the same at $j$. On a discarded exterior the whole pair bill is bounded by $C D_0$ by the mixed block norm and conditional score projection. By CP232 (3) all off-cap and discarded costs sum to at most $C_\sigma(\|H f\|^2+e^{-c_\sigma\beta^{1/3}}D)$.

In the ordered sum the two half bills combine to one endpoint bill per neighbor. For the non-score payment use $q_i q_j\le(1+\xi)q_i^2+C_\xi\eta^2$ with small fixed $\xi>0$. The inverse squares are at most one after the replacement. Take the radius, the positive slack in (9) and $\xi$ sufficiently small that the total extra coefficient from the eighteen neighbors is at most $\sigma/2$. The errors involving staple deficits and squared norms in §3 likewise cost $C_\sigma(F/\beta+X/\beta^2+\eta^2D)$. Add the nonneighbor squares $Y$ and the diagonal lower [RP231 (3)](critical231c.md). Absorb $N/(3\beta)$ into the remaining slack to prove (10).

**Scope of the improvement.** On WD229 with $X\ge c_*D>0$, $F=o(X)$, the right side is $o(X/\beta)$ at fixed $\sigma$. Thus the limsup after multiplying the sum of the Hessian, $Y$ and the signed non-score term by $\beta/X$ is at most $-1/3$. For example at $\sigma=1/25$ every coefficient at $s_i\ge9/2$ is at least $16/225$. It is now enough to control the possible negative payment on **its own** link with $s_i<9/2$ and the remaining signed Hessian. There is no charge against a large-staple link just because the other endpoint has a small staple. On the other hand the condition $F=o(X)$ alone gives only $o(X)$ for the cost at small staples by $0\le\mathcal N_i\le P_i|g_i|^2$. This can exceed the entire gain. As $\sigma$ decreases the sign threshold tends to $\sqrt{18}$, with no simultaneous uniformity in $\beta,\sigma$.

**Decision.** Test whether a fixed deficit that large can carry order $X/\beta$ of the conditional non-score cost on neighborhoods with vanishing force and at most one appreciably negative direction. Keep the full signed Hessian even if all those costs vanish. The Gaussian equality in §4 prevents a uniform improvement from each pair separately. The light linear Gaussian of PC227 has no non-score cost at all and violates the physical loss, so this part alone cannot decide the problem. The action and low-band assumptions are microscopic. For a physical conclusion [PC227 §§2–3](alternate227.md) still needs its interior estimate and pin coverage, followed by the normalized periodic transfer with outer time first and spatial volume large before refinement. No rate after arbitrary waits, simple vacuum or nontrivial matched construction follows from (10).

# IP103i. Wilson pressure beyond the inverse square root error

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument, independent review open. Based on [LA103i](layers103i.md) at fde89060d, [BS99](bisection99.md), [WP99](winding99.md) and [TP65](pressure65.md). No framework premises.

Take the ordinary isotropic four-dimensional pure SU(2) Wilson torus, probability Haar and action $\beta\sum_p(1-\operatorname{Re}U_p)$ with quaternion real part. Write $Z_{s,u}$ for its partition function at spatial side $s$ and period $u$. Use $p_u=\lim_s(s^3u)^{-1}\log Z_{s,u}$, $p_\infty=\lim_s s^{-3}\log\|T_s\|$ for the symmetric physical transfer, $a_\beta(u)=u(p_u-p_\infty)$ and $h_\beta(u)=2a_\beta(u)-a_\beta(2u)$. The last two are the spatial densities of the normalized log heat and $2\log Z_{s,u}-\log Z_{s,2u}$ respectively. Use $I,\omega,b,J$ of LA103i and set
$$
   \lambda=\sqrt\beta,\qquad
   \eta=\beta^{-6/11}J^2,\qquad \xi=\beta^{-5/11}J,\qquad
   f_u=-\log(1-e^{-u\omega}).
$$
For large $\beta$, uniformly in integer periods $u\ge4$, I obtain
$$
\begin{aligned}
 p_\infty&=3b-3I\omega+O(\eta),\\
 p_u&=3b-3I\omega+(6/u)I f_u+O(\eta+\xi/u),\\
 a_\beta(u)&=6I f_u+O(u\eta+\xi),\\
 h_\beta(u)&=6I\log\coth(u\omega/2)+O(u\eta+\xi).
\end{aligned}                                                       \tag{1}
$$
In particular, after space first, along $\beta,B\to\infty$ with $B=o(\beta^{3/22}J^{-1/2})$,
$$
              B^3 a_\beta(B)\to\pi^2/15,\qquad
              B^3 h_\beta(B)\to\pi^2/8 .                            \tag{2}
$$
This extends the growing-period coefficient window of WP99. For short periods one can still take the smaller of the errors here and there. The new term $\xi$ comes from the time boundary of the patches. No estimate here gives an exponential upper at arbitrarily large $B$ for one fixed $\beta$.

## 1. Comparison to be proved

Let $K$ be the largest power of two at most $\beta^{1/11}$, $N=K^5$, $L=N+1$. Use the exact spatial section of BS99 with these parameters. The arguments of BS99 only require the upper bound on $NJ^{3/2}/\lambda$ and $\log L=O(J)$. Use $n=(s/L)^3$, $\mathcal V=s^3u$, $k=\min(K,u)$. Let $J_I$ be the one-box Gaussian integral with identity temporal roots, including the factors $c_\beta$ on free segment sums and temporal deviations as in WP99 §1. I prove for $4\le u\le\beta^3$
$$
  \left|p_u-\frac{\log J_I}{L^3u}-\frac3L\sigma\right|
              \le C\left(\frac{J^2}{K^6}+\frac{J}{Nk}\right).      \tag{3}
$$

Use the patches of LA103i. There are $3\mathcal V/L$ crossing spatial links. Keep the crossing plaquettes corresponding to internal tangential edges of these patches. The number of uncovered crossing links is $O((\mathcal V/L)K/N)$ and the number of omitted crossing plaquettes is at most $C(\mathcal V/L)(K/N+1/k)$. Indeed strips of width $O(K)$ near other spatial cuts take care also of double cuts. Between patches there is one missing edge per line break, including the time break. The number of patches is at most $C\mathcal V/(L K^2 k)$. In particular $\sum_P M\sigma$ may be replaced by $3\mathcal V\sigma/L$ at the error of (3), since $|\sigma|\le CJ$.

## 2. Keeping entropy for the interface

Use the true law $\mathbb P$ of the section variables and the reference $\mathbb Q$ of WP99 §1. Given the temporal roots, the latter has independent internal Gaussians of energy $Q_0$ (sum of BS99 (4)) and independent Haar crossing links. The roots themselves have Haar reference. Split the Gaussian coordinates orthogonally in that energy as $z=y+x$, where $x$ consists of precisely the supported components of LA103i §2. The subspaces depend only on the roots. Write $D_0$ for the divergence on the roots and $y$, and $D_1$ for the remaining mean conditional divergence on $x$ and crossing links. Write $W$ for the sum of the nonnegative winding losses WP99 (4). The Haar sine densities on all internal free triples are at most one after extracting $c_\beta$. With $H_{\rm in}$ the internal action and $H_{\rm keep}$ the retained crossing action this gives
$$
 \log Z_{s,u}\le n\log J_I-D_0-D_1-EW
                  +E(Q_0-H_{\rm in})-E H_{\rm keep}.               \tag{4}
$$
Expectations without a subscript refer to $\mathbb P$. In the upper bound use $s\to\infty$ through multiples of $4L$ at each fixed $\beta,u$ so that the true moment bounds BS99 (1) hold with doubled constants. No conditioning of those bounds on a small-field event will be used.

I claim
$$
 E(Q_0-H_{\rm in})\le \tfrac12(D_0+EW)+C\mathcal V J^2/K^6.          \tag{5}
$$
For mixed faces use WP99 (5), with fourth-norm bounds $CJ$ for the two spatial readings and the temporal gradient, $C\sqrt N$ for the temporal average. The remainder costs $C(J^4+J^2N)/\beta$ per face. For spatial faces put $a_i$ in oriented order including inversion signs and $F=\sum a_i$. Their expansion is
$$
 \tfrac12|F|^2+\lambda^{-1}F\cdot\sum_{i<j}a_i\times a_j
                      +O((\textstyle\sum|a_i|)^4/\beta).
$$
Multiply the four exponentials through second order in the difference from one, using that the scalar part does not pair with $F$. Outside $\sum|a_i|\le\lambda$ the stated error dominates the exact action and the displayed polynomial as well. On all faces within $K+2$ spatial steps of any boundary use absolute cubic bounds. Their cost per site is at most
$C(K/N)(J^3+J^2\sqrt N)/\lambda$.
These errors fit (5).

On the other faces every linear reading in the cubic depends only on $y$, by LA103i §2. Here are details of the entropy argument with this deletion. Under the Gaussian on $y$ the joint law of those readings is unchanged. The covariance of the list of linear faces is a contraction (the full list has projection covariance). For a sum of trilinear terms $F\cdot(S\times d)$ with the WP99 mixed readings, adjoin two independent reference copies of $y$ given roots and rotate the three inputs in copy space by an orthogonal matrix with first column $(1,1,1)^t/\sqrt3$. Under the reference the outputs remain independent at fixed roots. Under the changed law the joint divergence including roots is $D_0$. Given the last two outputs and roots, the squared norm of the conditional mean of the first face list is at most twice its conditional divergence, by testing Gaussian linear exponentials. Cauchy and the fourth norms of the last two readings therefore bound the expectation of the rotated trilinear sum by $CJ\sqrt{N\mathcal V D_0}$. The fourth norms here are unconditional, using BS99 for the original list and the two Gaussian copies.

Multiplying by $3^{3/2}$ recovers the desired expectation less the three pair contractions, since distinct outputs have noise cross covariance minus one third of the conditional reference covariance. Contracting $S,d$ leaves a linear face test of norm at most $CJ\sqrt{N\mathcal V}$, paid by the same divergence bound. Contracting $F,d$ vanishes by simultaneous-time symmetry in WP99 §3. Contracting $F,S$ costs $CJ\sqrt{N\mathcal V EW/u}$ by WP99 (6), which bounds a sum of squares and so holds on the retained sublist. For spatial faces use $S=a_i,d=a_j$ for each pair and the spatial linear face $F$. Every same-time spatial covariance between edges is symmetric in colour, since the spatial modes are independent with real section coefficients and each individual same-time mode covariance is symmetric. All three contractions vanish. The rotated estimate costs $CJ^2\sqrt{\mathcal V D_0}$ for each of finitely many face types and pairs. Divide by $\lambda$ and apply Young's inequality. This proves (5) and **leaves $D_1$ intact**.

## 3. Upper bound with the actual temporal links

Use $g(v)=\exp(v/\lambda)$. On each patch first rotate the two boxes separately by the successive products of their temporal roots on that interval. In the convention $U_{zw}\mapsto h_z U_{zw}h_w^{-1}$ the frame at the next row is the present frame times the root link. All tangential internal links now have form $g(w)$ with $w$ the additive readings $A$ or $B$ of LA103i. On a temporal step write $v_*$ for the rotated temporal reading at one fixed spatial point of this side of the patch. Thus
$$
      \|v_*\|_4\le C\sqrt N,\qquad
      \|v_x-v_*\|_4\le CKJ
$$
by a path in the patch and BS99. Perform a second exact frame change on each side with row frames $h'_0=1$, $h'_{t+1}=h'_t g(v_*)$ in interval order. For the linear comparison replace $v_x$ by $v_x-v_*$ on each step and keep the rotated spatial readings. Denote these linear fields by $A',B'$. They differ from $A,B$ by exact gradients on the open graph.

For either side, if $U'$ is a transformed tangential link and $w'$ the corresponding linear reading, then
$$
 \|\lambda(U'-1)\|_4+\|w'\|_4\le CKJ,\qquad
 \|\lambda(U'-1)-w'\|_2\le C(K^2 J\sqrt N+K^2J^2)/\lambda .        \tag{6}
$$
Indeed the temporal product before conjugation is $g(v_x)g(v_*)^{-1}$. Its scaled chord is at most $|v_x-v_*|$ and the scaled error from the difference is at most $C|v_x-v_*|(|v_*|+|v_x-v_*|)/\lambda$. Integrate the derivative along the segment from $v_*$ to $v_x$, using the bounded second derivative of the unit quaternion exponential (also obtained by differentiating the unitary exponential integral). A spatial exponential has its ordinary squared error bound. The conjugation by $h'_t$ costs at most twice the scaled chord times $\sum_{j<t}|v_{*,j}|/\lambda$. Hölder gives (6). Removing only the common temporal reading avoids a squared error in two independently large temporal factors.

Write the transformed crossing link at vertex $z$ as $g(r_z)b_0$, where $b_0$ is its value at $o$, $r_o=0$ and the other logs are principal. Given all internal data the reference on $b_0$ is Haar and on the $r_z$ is the usual product of sine densities times $c_\beta$. This uses only endpoint translations, followed by translation by the one root. In the true law the scaled chord between two neighboring transformed crossing links is bounded by the two transformed tangential chords and the scaled plaquette chord, by the triangle inequality. The last has bounded fourth norm by [H17.3](heat17.md). A path of at most $4K$ edges and the angle to chord inequality give $\|r_z\|_4\le CK^2J$.

For $e=zw$, set $R_P=\operatorname{Ad}(b_0)$ and
$$
 Y_e=A'_e-R_P B'_e+r_w-r_z .
$$
The true action there is half the squared norm of
$\lambda(U'_e g(r_w)-g(r_z)b_0 V'_e b_0^{-1})$
where $U'_e,V'_e$ are the two tangential links. This scaled difference has bounded second norm. By (6), the quadratic exponential remainder for $r$ and Hölder for products, its difference from $Y_e$ has second norm at most
$$
      C(K^2 J\sqrt N+K^4 J^2)/\lambda\le C J/K .                  \tag{7}
$$
Hence replacing the retained actions by $\sum_e |Y_e|^2/2$ costs at most $C\mathcal V J/(NK)$ in expectation. All these estimates are under the true law including the crossing links.

Condition now on the roots and $y$ in (4). The entropy variational inequality bounds $-D_1-E\sum |Y_e|^2/2$ by the mean log conditional reference integral. Integrate first the $r$ with sine factors bounded by one and extend their charts to all of Euclidean space. This gives LA103i (2), since the primed gradients disappear. The root rotations $R_P$ in **this integral** come from independent Haar $b_0$ even given $x$. Hold them fixed while applying LA103i (3) to $x$, then integrate them. Unused crossing links have mass one. This proves the upper in (3) by (4)–(7). The primed frames can depend on the internal fields because the Haar translations were done conditionally before the integration.

## 4. Lower bound by a coupled trial

Use a finite side $s=4L\lceil\beta^4\rceil$. Its pressure differs from $p_u$ by at most $C\beta/s$, by comparing with a large multiple made of copies of this torus and changing only plaquettes at joins. This allows a single polynomial-size chart restriction, including for correlated boxes.

Start with the internal Gaussian at identity roots and add all seam energies LA103i (2) **before** integration, with $R_P=I$, $A,B$ unprimed and $r_o=0$. Include $c_\beta$ per unpinned triple $r_z$. The joint form is positive definite because the internal form is and $d_o$ is injective. By LA103i (4) the log integral is at least
$$
                   n\log J_I+\sum_P M(\sigma-CJ/k).              \tag{8}
$$
The marginal internal covariance is decreased, as seen by integrating $r$ in (2). The list of internal and retained linear faces together has projection covariance by the full-rank face map. In particular each scalar seam residual has variance at most one. Before further penalties $\|r_z\|_4\le CK(\sqrt N+J+1)$, by a path from $o$ using the residual and the two corresponding internal readings at each step.

Add half squares of these readings to the energy.

* On each side of each patch include one temporal deviation per internal time step at a fixed spatial anchor.
* On every omitted crossing plaquette include its internal spatial readings, temporal deviations and patch $r_z$ readings when present.

There are at most $C(\mathcal V/L)(K^{-2}+1/k+K/N)$ scalar penalties up to an absolute factor. Each original variance is bounded by a polynomial in $\beta$. The log price is at most $CJ$ per reading by the determinant lemma and Hadamard, including repetitions. The covariance can only decrease, and each penalized scalar now has variance at most one (the reading covariance changes from $H$ to $H(I+H)^{-1}$). In particular all temporal readings on retained tangential steps now have fourth norms at most $CKJ$ by summing spatial gradients from their anchors. The same residual and path argument now gives $\|r_z\|_4\le CK^2J$. These two improvements are needed only near the interfaces.

Restrict the Gaussian simultaneously to all free segment sums, temporal deviations and patch $r_z$ of norm at most $\lambda$. By BS99 the scalar variances are at most $C N^2 J^2,CN,CK^4J^2$ respectively. Thus the union bound on the polynomial number of coordinates loses probability at most $\beta^{-10}$ for large $\beta$ since $\beta/(N^2J^2)\ge K/J^2$. This costs at most $2\beta^{-10}$ in the log. The restriction preserves simultaneous sign symmetry and increases second and fourth moments by at most a factor two. The negative log of each sine factor on the chart is at most $C|z|^2/\beta$. By the segment length sum BS99 (2), its total mean over all triples is bounded by
$$
         C\mathcal V(J^2+N+K^4J^2/L)/\beta .
$$

Independently take temporal root links, one crossing root $b_0$ per patch and all uncovered crossing links within chord $\beta^{-2}$ of identity by restricted Haar. Use $g(r_z)b_0$ directly for the patch links in the box frames. The log price of the restrictions is at most $CJ$ per such link, within (3) by the counts in §1 and the number $nu$ of temporal roots. Replacing the small root factors by identity in a plaquette action changes it by $O(\beta^{-1})$ deterministically, by the product chord bound.

For internal plaquettes all cubic expectations vanish at identity roots by simultaneous sign symmetry. The same fourth-moment errors as in §2 apply since the Gaussian covariance has decreased. For retained seam plaquettes the scaled product difference differs from the linear seam residual in second norm by at most $C K^4 J^2/\lambda$, by the fourth norms after anchoring. The residual itself has bounded second norm. This gives mean action error at most $CJ/K$ per retained seam plaquette. On omitted plaquettes the mean action is bounded by a constant by the penalty on every participating reading and the small Haar restrictions. Jensen using this trial, with the added half squares dropped from the favorable side of the mean exponent, proves the lower in (3) from (8). In particular the chart and Haar price is paid even for the time step across the last interval.

## 5. Cancellation of the surface term and periods

In TP65 (5) the open spatial mode multiplicity at $p_j=\pi j/L$ is $n_j=(\#\{i:j_i>0\}-1)_+$, $0\le j_i<L$. Put $I_2$ for normalized integration of the other two coordinates and $\omega_a$ for the restriction at one coordinate equal to $a$. Then
$$
 L^{-3}\sum_j n_j\omega(p_j)=2I\omega-\frac3L I_2\omega_\pi
                                            +O(L^{-2}).            \tag{9}
$$
Indeed the multiplicity away from the origin is two minus the number of zero coordinates, and $\omega(0)=0$. In each coordinate the left sum is the trapezoidal sum plus the endpoint difference divided by $2L$. Its trapezoidal error is uniformly $O(L^{-2})$. To see this, write $w=2\sin(p/2)$ in that coordinate and $r=(c+w^2)^{1/2}$ for $c\ge0$ from the other two. The derivative of $2\operatorname{asinh}(r/2)$ is the product $(w/r)w'(1+r^2/4)^{-1/2}$ of bounded monotone factors, with one-sided values at zero. Its variation is uniformly bounded, which gives the error by summing the mesh width squared times the derivative variation on each interval. In the product sum the three $\omega_0$ contributions from twice the left sum cancel the three removed coordinate planes. This proves (9).

The temporal determinant identity of TP65 §2, or integrating $\log(2\cosh x-2\cos p)$ over $p\in[0,\pi]$ with normalized measure, gives
$I_2\omega_\pi=I\log(4+\mu)$.
For the integral identity factor out $e^x$ and integrate the convergent log series with $x=\omega_\pi>0$. Thus the $3/L$ term from (1) of LA103i cancels both the missing link density in $3(1-1/L)b$ and the correction from $-3/2$ times (9). The remaining thermal sum $L^{-3}\sum_{j:n_j>0}n_j f_u(p_j)$ is $2I f_u+O(J/L)$ uniformly by monotonicity and capping at $C\log L$ as in LA103i §4. Equations (3) and TP65 (5) give the $p_u$ formula for $4\le u\le\beta^3$.

Use $u=\lfloor\beta^3\rfloor$ and $0\le p_u-p_\infty\le C(1+\beta)/u$ from TP65 (3) for $p_\infty$, then use the latter bound for all longer periods. The two thermal formulas follow by subtraction. For (2), $B^4\eta\to0$ implies $B^3\xi\to0$ and the radial calculation of WP99 §5 applies to the same limiting integrals.

**Scope.** The boundary cancellation controls the spatial-first pressure itself. It does not transfer the full product divergence bound of WP99 at the improved order. The price $O(J/N)$ of resolving the spatial cut can remain in that divergence. The errors in (1) still allow a residual at each fixed coupling and the leading term in (2) is massless. There is no conclusion here on a fixed physical unit, a continuum vacuum or total matching.

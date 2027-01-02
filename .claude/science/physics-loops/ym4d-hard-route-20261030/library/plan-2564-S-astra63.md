# Expert prompt · David Brydges

*My proposed prompt in his spirit, with no claim of attribution or endorsement.*

> Start with the exact dual problem for the full field-dependent work ratio. Find the cheapest way a disturbance can cross every interval, including directions the loads cannot see. A fixed-source calculation loses the adaptive loads, a semiclassical picture alone loses the probability quantifiers, and a worst-case triangle inequality in the proposed lift may charge for directions that cannot transmit. Test an exact obstruction first. Prove a uniform comparison or exhibit a family that breaks it.

**ARGUED · question and owner needs.** No purchase, account or owner action. Keep the Clay goal with identification of the theory and the spectrum in the same vacuum representation. The short sentence alone omits that identification. I see a potential excess demand in (S). It can see auxiliary one-forms that a time difference of a gauge-invariant local observable never excites. That matters for interpreting a failure. I would still test (S) on defining SU(2) because a pass would suffice under the stated imports. I ask how much work the worst adaptive load actually loses at the cuts, including the price of having only one measured direction. No inference to other groups by inclusion.

**CITED · scope.** Write L for `.claude/science/physics-loops/ym4d-hard-route-20261030`, P for L/library/next-plan-2564-astra63.md, C0 for L/library/next-plan-2564-astra63-check.md and Icheck for L/library/plan-2564-section-I-astra63-check.md. I use P:47–86 literally, with P:17–21,324–367 only for the intended application. CHECKED by Opus 5.6 at C0:114–230,371–398 are the P estimates at the stated scopes and the two allowed margins. Icheck:28–49,139–157,271–296 explains the missing relative estimate in the proposed instanton obstruction. I use no such obstruction. PROVED here means a written argument by this author awaiting C. The stop rule is P:144–152.

**PROVED in writing · main result (23), open verdict.** Fix any physical r and list length m. Set \(b_0=\lceil T/\lfloor P/r\rfloor\rceil\), about the number of lattice spacings per cell. Uniformly in the temporal links, the worst work ratio is strictly greater than one on the tail. An invariant load reading its own holonomies gains at least \((C b_0^3/\beta)^{-2b_0}\) relative to its single-window optimum. The logarithm of the **total** worst ratio is at most \(4\lfloor m/2\rfloor b_0\log b_0+O_m(b_0)\), with the sharper bound in (16), (23). The proof uses the mixed entries of the curl to propagate a bound from a row with zero components even where the temporal plaquette's mixed Hessian loses rank. Equation (25) forces positive transmission across every edge of some entire overlap for any ratio above one. The guaranteed gain tends to zero and the upper bound diverges. **S remains open**, with the deficit in §7.

## 1. Challenge set before the estimate

**ARGUED · preset.** Demand that an argument recover the correct direction of both work bounds when a pin load itself reads both loops. It must also survive the following test. If a proposed small cost of cutting follows just from fast motion of the measuring axis, put arbitrarily fast directions transverse to a massless line. Reject that inference if the scalar ratio still reaches the massless threshold. Discard any estimate that charges a factor proportional to the number of spatial vertices or differentiates the load without controlling the resulting cost.

**PROVED · actual adaptive test.** Put \(b=-2\operatorname{Im}H\times\operatorname{Im}K\) as in P:171. On one link at one pin take \(f=b\cdot v\), with v the unit axis of the transported residual circle at the tail (P:380). This is invariant and reads its own two loops. With every h the vector functional has coefficient \(bb^t v\), nonzero by full support and the two disjoint paths. Testing against the smooth field supported there with component v gives positive work by scaling. The denominator contains just that pin's window. Domain inclusion gives ratio **at least** one, with zero control from above by this test. In particular the necessary \(K\ge1\) remains even with this adaptive restriction.

**PROVED · challenge, outside the Wilson law.** Take the equally spaced Dirichlet chain of P:164–169 with three real components and coefficients allowed to read an independent Haar pair of SU(2) variables at every row. Integrate the chain energy over those variables and add \(M\) times the sum of squared full Haar gradients of every coefficient. On every row take the same measurement b on its own pair. Use load \(s_i(b_i\cdot v)\) on pins and zero elsewhere, for a fixed unit v and the positive sine vector s of P:164. This form splits orthogonally into constants and their mean-zero complement, including on each window. The invisible fields have cost at least \(c M\) per squared norm. Indeed each component vector with \(b\cdot w=0\) has \(\alpha|\bar w|^2=\|b\cdot(\bar w-w)\|^2\le4\|w-\bar w\|^2\), where the bar and the norms in this inequality use its pair alone, \(\alpha>0\) by P:204–208. Use the fixed compact pair's Poincaré inequality, integrate the remaining variables and sum.

The constant projection of the vector load is \(\alpha s_i v\). Its two works have ratio \(T_m=(1-\cos(\pi/(m+1)))^{-1}\) by the sine calculation. Both constant works are positive. On mean-zero fields each work is nonnegative and bounded **above** by the squared load norm divided by \(M\) times the Haar spectral gap (i.e. denominator \(M\lambda_{\rm Haar}\)), by Cauchy–Schwarz. These error bounds apply also to the sum, since each pin occurs just once. Hence the actual scalar ratio in this example tends to \(T_m\) for \(M\to\infty\) at fixed chain. The Poincaré constant follows by compactness and connectedness, or by iterating the single-pair variance bound. The fast measuring directions by themselves fail the preset test. No adverse conclusion on Wilson follows.


## 2. Propagating the missing component

**PROVED · notation and identities.** I use a one-sided calculation starting with a row on which the form vanishes. It will run from both ends of the union. This works on every sufficiently fine member of every specified family and at **every h**. Work at fixed stage first. Take temporal gauge on and one step beyond the strip, by successive changes of spatial frames at vertices along each time line. Put the seam elsewhere, possible by P:74. The metric, weighted adjunction, component supports and the scalar work problem are unchanged by these isometries (the loops and the tangent coefficient conjugate together). The temporal potential for a neighboring pair of spatial links at the same spatial position and direction is now
\[
                     \beta(1-Y\cdot U)
\]
in ambient unit quaternion coordinates. The remaining seam elsewhere still has bounded derivatives of the same orders. All differentiations below are in the spatial variables of the original common law, in these coordinates.

Use the global orthonormal frame \(X_i\) of multiplications \(\dot U=E_a U\) with \(E_a\) the three imaginary units, i indexing link and color. Use real coefficients in this frame. Put
\[
 D_i=\beta^{-1/2}X_i,\quad D_i^*=-D_i+D_i V,\quad
 H=\sum_i D_i^*D_i,\quad {\cal D}w=\beta^{-1/2}(\delta_h w,dw),\quad
 E=\|{\cal D}w\|.
\]
Here \(D_i V\) means multiplication by the derivative. \(H\) acts entry by entry, irrespective of the row a coefficient belongs to. Denote by \(L={\cal D}^*{\cal D}\) the one-form operator. In the frame it has the following properties.

* \(L_{pp}=H+M_p D+N_p\) on row p. Here \(M_p D\) is a bounded constant matrix contraction with first derivatives at the component's own link, with coefficients \(O(1/\sqrt\beta)\). \(N_p\) is bounded, acts by multiplication and has boundedly many entries in each row and column, with all bounds independent of stage. These claims follow from the polarized P:175–196. In \(\beta^{-1}\nabla^*\nabla\) replace each normalized derivative by \(D_i+\Gamma_i/\sqrt\beta\), where the constant skew connection acts only on the link of i. The zero-order terms from this replacement involve \(\Gamma_i X_i V/\beta\) and \(\Gamma_i^*\Gamma_i/\beta\). Add Ricci and the same-row Hessian divided by \(\beta\). Thus the variable multipliers are sums of boundedly many bounded-degree polynomials of links in bounded neighborhoods with bounded coefficients. This also proves, for \(\beta\ge1\),
\[
                  \|Dw\|^2\le C_0(E^2+\|w\|^2).                 \tag{1}
\]
* The only remaining blocks couple to the two neighbors. For an oriented step from p to t and corresponding links Y and U write
\[
 A_{ab}=(E_aY)\cdot(E_bU),\qquad c_b=Y\cdot(E_bU).
\]
Then \(L_{pt}=-A\) by the mixed second derivative. Throughout, A and c act separately at each spatial link. Two identities fixed by the sphere geometry are
\[
             A^t A+cc^t=1,\qquad X_{Y,1}A_{1b}=-c_b.             \tag{2}
\]
Indeed \(Y,E_1Y,E_2Y,E_3Y\) are an ambient orthonormal basis, and \(E_1^2=-1\). Either direction of sweep is allowed. In particular (2) never divides by a plaquette cosine.

For a smooth array F of tests on row t put \(u=w_t,\ v=w_p\) and set \(q=c^t F\) separately at each position. The superscript t here denotes transpose. The mixed entry \(e_{1b}=D_{Y,1}u_b-D_{U,b}v_1\) is a component of the normalized curl, up to ordering, since these links are distinct. With inner products including summation over positions, (2) gives the exact identity
\[
\begin{split}
 \langle u,F\rangle
   &=\langle Au,G\rangle
       +\sqrt\beta\left\langle v_1,\sum_b D_{U,b}^*(A_{1b}q)\right\rangle
       +\sqrt\beta\sum_b\langle e_{1b}, A_{1b}q\rangle,\\
 G &= A F-\sqrt\beta\,{\bf e}_1 D_{Y,1}^* q.                     \tag{3}
\end{split}
\]
Here \({\bf e}_1\) is the first color basis column. In fact
\(c^t u=-\sqrt\beta\,D_{Y,1}(Au)_1+\sqrt\beta\sum_b A_{1b}(D_{U,b}v_1+e_{1b})\).
This is the place where a bound on the divergence alone would be inadequate.

For s the row just before p, test \(L\) on the array supported at p with value G there (denoted \([G]_p\)). Then
\[
 \langle Au,G\rangle
   =\langle v,L_{pp}G\rangle+\langle w_s,L_{sp}G\rangle
                         -\langle{\cal D}w,{\cal D}[G]_p\rangle. \tag{4}
\]
All test derivatives in (3)–(4) are on the **known** side. The last terms cost at most \(E\) times the corresponding test norms. The two preceding rows vanish at the start of each sweep. There is no cutoff on the dependence of w on the initial, preceding or any other rows. These formulas hold weakly by smooth approximation.


## 3. A bound on how fast a soft field can grow from a zero row

**PROVED.** The estimates below use constants C independent of h, the number of links, interval sizes, period and \(\beta\ge1\), allowed to increase. They are for arrays with squared summation over all component indices. In particular the argument does not bound the entire field by counting a three-dimensional layer of separate observability estimates.

### 3.1 A single step

Keep w supported in the union, but take
\[
     z={\bf1}_{[0,1]}(L)w,\qquad W=\|w\|,\qquad n_j=\|z_j\|.
\]
The projection here is on the **full circle**, no change of the law or boundary operator. At this finite stage all its outputs are smooth by ellipticity and compactness, P:198–200. By the spectral theorem
\[
       \|w-z\|\le E,\quad\|Lz\|\le E,\quad\|{\cal D}z\|\le E,\quad
       \|z\|\le W.                                                 \tag{5}
\]
In particular \(n_j\le E\) on every exterior row. The projection is an estimation device. We will put back the entire error.

With t,p,s consecutive as in §2, take \(u=z_t,\ v=z_p\) and put
\(b_p=E+n_s+n_p+\|Hv\|\). Then
\[
                  n_t\le C\sqrt\beta\, b_p .                       \tag{6}
\]
Indeed \(\|D v\|^2=\langle v,Hv\rangle\) so \(\|D v\|\le b_p\). The p equation for \(Lz\) gives \(\|Au\|\le C b_p\) by the diagonal formula and \(\|L_{ps}\|\le1\). In addition the mixed curl gives
\(\|D_p u\|\le E+\|D v\|\), where the subscript means all derivatives in that row. This includes the derivative selected at the corresponding link.

Pair the unintegrated expression for \(c^t u\) below (3), applied to z, with \(q=c^t u\). Integrate by parts only on the derivative of \(Au\). The selected adjoint obeys
\[
       \|D_{Y,1}^* q\|^2=\|D_{Y,1} q\|^2+
                         \langle q,(D_{Y,1}^2 V)q\rangle
                \le C(n_t^2+b_p^2).
\]
This is summed over positions, separately matched to their Y. It uses \([D_i,D_i^*]=D_i^2 V\), the bounded individual normalized action Hessian along a geodesic, the bounded derivatives of c and the mixed curl estimate. Thus
\[
 n_t^2=\|Au\|^2+\|q\|^2
 \le C b_p^2+C\sqrt\beta\, b_p(n_t+b_p)+C\sqrt\beta\,n_t b_p .
\]
Absorption proves (6). Without the curl estimate the derivative on q could be arbitrarily expensive. Without the adjoint step it would be tempting to use an inverse of A which need not exist.

### 3.2 High moments, with constants independent of spatial volume

**PROVED.** For any integer \(k\ge2\), define
\[
        R=B\left(\sqrt{k}+
             \frac{k}{\sqrt\beta\,\log(2+k/\beta)}\right).
\]
For a sufficiently large absolute B, every z in the indicated spectral space of L satisfies
\[
                  \|H^k z\|\le (C R^2)^k\|z\|.                     \tag{7}
\]
The logarithm in R is useful here since there can be order \(1/a\) consecutive steps. I include the full estimate.

Let \(D^j F\) denote the array of all ordered derivatives of length j with the sum of squared norms. On the full circle write \(L=H+M D+N\) in the same frame as in §2. M is constant with bounded contraction norm, and N includes the off-row terms too. Each entry of N is a bounded sum of bounded-degree polynomials in quaternion slots with bounded coefficients. Both row and column incidence are bounded. This description includes the seam. On scalar coefficients one has
\[
                 [H,D_i]=\sum_l C_{il}D_l                         \tag{8}
\]
with a matrix of the very same local type. In fact the sum of unweighted squares commutes by bi-invariance, and the drift commutator gives \(-D_iD_lV\) and a same-link bracket times \(D_l V\). The bracket has constant coefficients of order \(1/\sqrt\beta\), so no positive power of \(\beta\) occurs.

For either matrix the tensor of b derivatives of any entry has pointwise norm at most \(C(C/\sqrt\beta)^b\). Every derivative inserts a unit generator into one of boundedly many linear slots and only boundedly many indices can contribute at each differentiation. By bounded row and column incidence this is also a bound, with changed C, for the map with the derivative indices added to its output. This follows by Cauchy–Schwarz in the bounded row sum and then summation using the column bound. It holds with arbitrary passive indices. In particular in the following two estimates there is no count of the possible locations of a plaquette.
\[
\begin{split}
 \|D^j(N F)\| &\le C\sum_{b=0}^j {j\choose b}(C/\sqrt\beta)^b
                                            \|D^{j-b}F\|,\\
 \|[H,D^j] F\| &\le Cj\sum_{b=0}^{j-1}{j\choose b}(C/\sqrt\beta)^b
                                            \|D^{j-b}F\|.          \tag{9}
\end{split}
\]
For the second expand at each of the j positions using (8), preserving the order of the other derivatives. The replaced derivative retains one derivative on F. Only the preceding derivatives can hit the matrix. The estimate for \(j=0\) is zero for that commutator.

For \(j\le 2k\) the weighted sums with terms \(R^{-b}\) cost at most \(\exp(C k/(R\sqrt\beta))\). For any fixed constants needed here one can ensure
\[
     C(1+2k)\exp(C k/(R\sqrt\beta))\le R^2/4                      \tag{10}
\]
by choosing B large. Indeed the exponential is at most \((2+k/\beta)^{1/2}\) then, and \(\sqrt{2+x}/(1+x/\log^2(2+x))\) is bounded for \(x\ge0\) by continuity and its limit at infinity.

Normalize \(\|z\|=1\). Inductively for all such low L vectors \(\|D^j z\|\le R^j\), through \(j=2k\). For the next derivative use
\[
 \|D^{j+1}z\|^2
   =\langle D^j z, D^j(Lz-M D z-Nz)+[H,D^j]z\rangle .
\]
Since \(Lz\) stays in the same space with norm at most one, the induction bound applies to it. By (9), after increasing B in (10) the right side is bounded by \(R^{2j}R^2/4+C R^j\|D^{j+1}z\|\). The last term is absorbed by Young's inequality, increasing B once more. This proves the induction. In particular this step does not identify scalar H frequencies of z with the spectrum of L.

For completeness, for every tensor Z with a derivative index to contract,
\[
            \|D^*\!\cdot Z\|\le C(\|D Z\|+\|Z\|).
\]
In the square of \(\sum_iD_i^*Z_i\), move \(D_l\) through \(D_i^*\). The swapped term is at most \(\|DZ\|^2\), the multiplication \(D_l D_i V\) costs \(C\|Z\|^2\) by the same incidence estimate, and the bracket costs \(C\|Z\|\|DZ\|/\sqrt\beta\) since both indices must be on the same link. Apply this to \(Z=D D^j F\). Commuting H by (9), for \(0\le b\le 2k-2\),
\[
 \max_{j\le b} R^{-j}\|D^j H F\|
       \le C R^2 \max_{j\le b+2} R^{-j}\|D^j F\|.
\]
The constant in this display is independent of k, by (10). Use it k times, starting with the \(2k\) derivative bounds on z. This proves (7).

### 3.3 From the two exterior rows to an arbitrary depth

**PROVED.** Set \(X=W+E\). Assume \(E>0\), since otherwise w vanishes by P:200. For \(e=E/X,\ x_i=n_i/X,\ \theta=1-1/k\), interpolation by Hölder on the scalar H spectral measure of the p row gives
\[
 \|H z_p\|\le n_p^\theta\|H^k z_p\|^{1/k}
        \le C R^2 X x_p^\theta .
\]
Row selection commutes with H on frame coefficients. Consequently (6) implies
\[
    x_t\le Q_0\max(e,x_p,x_s)^\theta,\qquad
                        Q_0=C\sqrt\beta\,R^2\ge2 .                \tag{11}
\]
This is valid even if one of the preceding rows vanishes. For \(\ell\) the number of steps from the nearer omitted endpoint of the union, \(x_t\le Q_0^\ell e^{\theta^\ell}\) by induction from both ends. Here \(e^{\theta^\ell}\) denotes a power of \(E/X\). The initial two rows on either side both have \(x\le e\).

Let the number of rows of the union be \(L_0\), and \(d=\lceil L_0/2\rceil\). By (5) and the support of w, \(W\le E+\|z|_{I(J)}\|\) with the restriction only on component indices. Hence
\[
 1\le 2e+\|z|_{I(J)}\|/X\le (2+\sqrt{L_0}) Q_0^d e^{\theta^d}.
\]
Putting back \(w-z\) thus gives the following complete bound, including a bound for every intervening row.
\[
 \frac{\|w_t\|}{E}\le
  1+Q_0^\ell\left[(2+\sqrt{L_0})Q_0^d\right]^{(1-\theta^\ell)/\theta^d}.
                                                                    \tag{12}
\]
No lower bound on E was assumed.

**PROVED · specialization to P:47–51,74.** Fix r and m and let \(k=\lceil d\log(2+d)\rceil\), at least two on the tail. At each fixed sufficiently large P,
\(d\sim (m+1)P/(2na)\), \(\beta/\log d\to\kappa>0\). Then
\(\log(2+k/\beta)\sim\log d\) and \(Q_0\le C d^2/\sqrt\beta\). Also \(1-\theta^\ell\le\ell/k\) and \(\theta^d\ge1-d/k\), which is at least \(1/2\) eventually. Since \(\log Q_0=O(\log d)\), the square bracket to its indicated power in (12) costs at most \(\exp(C\ell)\). We obtain
\[
                \|w_t\|\le E\,D^\ell,\qquad
                 D=C_5 d^2/\sqrt\beta\ \ge2 .                     \tag{13}
\]
Here D without an argument in a numerical power or a scalar bound denotes the factor in (13). \(D F\) and \(D^j F\) still denote normalized derivatives. The constants can be chosen independent of the period on the ordered tails. In these deductions “eventually” may depend on the fixed period. The unconditional floor that follows by summing the squares in (13) is \({\cal Q}(w)\ge cD^{-2d}\|w\|^2\). For the work we can use a smaller depth.


## 4. Entering the actual worst ratio

**PROVED.** Unwrap any J, relabeling so its open union is \((s_0,s_{m+1})\) with interior pins \(s_1,\ldots,s_m\) and the original spacings. For each \(1\le i<m\) cut just after \(s_i\) or just before \(s_{i+1}\), choosing the former if \(s_i-s_0\le s_{m+1}-s_{i+1}\) and the latter otherwise. Ties can go either way. The resulting m pieces belong to their respective windows and sum exactly to w. Indeed each contains its pin, may take either entire incident open cell or neither, and never includes a second pin. Write
\[
     p_i=\min(s_i-s_0,s_{m+1}-s_{i+1}),\qquad
     p_*=\max_{1\le i<m}p_i\le \lfloor m/2\rfloor\lceil T/n\rceil .
\]
At the ith cut the two depths are at most \(p_i\) and \(p_i+1\), in some order. By (4) of P:175–196 and the explicit mixed block, the sum of the squared form costs of the pieces exceeds \({\cal Q}(w)\) by **at most**
\(2\sum_{\text{cuts }(j,j+1)}\|w_j\|\|w_{j+1}\|\). Each \(p_i\) can occur at most twice, since the first distance is strictly increasing and the second strictly decreasing. Equation (13) and a geometric sum now give
\[
        \sum_i{\cal Q}(w^{(i)})\le
               \left(1+\frac{4D^{2p_*+1}}{1-D^{-2}}\right){\cal Q}(w).
                                                                    \tag{14}
\]
For a possibly tighter nonasymptotic reading use (12) on both sides of each cut in the preceding sum, before the geometric bound.

Let \(K_{\rm all}(J,h)\) be the least nonnegative work constant on that union. Take w to be the Riesz optimizer of the numerator, so
\({\cal Q}(w)={\cal R}_{I(J)}(f)=\langle f,Bw\rangle\) by P:249–254. Then
\[
 {\cal R}_{I(J)}(f)^2
   \le\left(\sum_i{\cal R}_{I_i}(f)\right)\sum_i{\cal Q}(w^{(i)}).
\]
This uses ordinary Cauchy–Schwarz after restricting **the same** functional. Thus including the zero-denominator case
\[
 \boxed{\quad 1\ \le\ K_{\rm all}(J,h)\
     \le\ K_{\rm up}(J):=1+\frac{4D^{2p_*+1}}{1-D^{-2}} .\quad}     \tag{15}
\]
The upper bound holds even for arbitrary vector loads. The lower bound from §1 holds even for the invariant subclass. Neither direction uses the measure of an exceptional set. In particular the upper bound covers loads concentrated on sets of tiny conditional probability, and requires no comparison with a change of h.

**PROVED · size.** The centers are rounded, so \(p_*=\lfloor m/2\rfloor T/n+O(1)\), by using the middle cut for the lower bound and the two rounded differences for the upper. At fixed m,r and P the logarithm of the right side is
\[
        4\lfloor m/2\rfloor\,\frac{P}{na}\log(1/a)
        -\lfloor m/2\rfloor\,\frac{P}{na}\log\log(1/a)
        +O_{m,r,P}(1/a).                                         \tag{16}
\]
In particular a bound for the trajectory itself is
\[
 \limsup_{P\to\infty}\limsup_{a\to0}
 \frac{a}{\log(1/a)}
       \log\sup_{J,h}K_{\rm all}(J,h)
       \ \le\ 4\lfloor m/2\rfloor r .
\]
This is a bound on allowed growth. It supplies no growing lower bound. For comparison, applying only the absolute floor after (13) to P:373–378 would put d in place of \(p_*\) in the dominant cost. The endpoint choice in (14) saves a positive fraction of the leading logarithm for each fixed m.


## 5. A mandatory gain for an actual invariant load

**PROVED.** I now bound the other side of the **same** worst ratio. Unlike in the challenge, use the Wilson law throughout. Put \(b_0=\lceil T/n\rceil\). For a fixed constant \(C_6\) large enough, on the same ordered tails and for every h and J,
\[
 \boxed{\quad K_{\rm all}(J,h)\ \ge\
       1+\left(C_6 b_0^3/\beta\right)^{-2b_0} .\quad}              \tag{17}
\]
The same lower bound holds for the worst invariant ratio. This uses actual work that the small interval **cannot** realize, although its guaranteed relative size tends to zero. In particular it excludes \(K=1\) in the work line itself, even with the allowed exceptional probability. It does not exclude \(1+\epsilon\) for any fixed \(\epsilon>0\).

### 5.1 Start with the exact single-window maximizer

Take the adaptive load of §1 at an interior pin \(s_i,\ 1<i<m\), with the same unit axis v. Write \(g=b(b\cdot v)\) on that link, zero elsewhere, for its vector coefficient and \(I=I_i\). The denominator for this f is the single work \(R_I\). Its exact maximizer y solves \(L_I y=g\) with \(L_I\) the principal component block on I. Outside components are zero, and scalar derivatives still use the full configuration. This is a smooth elliptic system at the finite stage by P:175–200 and the diagonal formula. Denote \(Y_0=\|y\|\). Then
\[
             c\le R_I=\langle g,y\rangle\le C Y_0.                \tag{18}
\]
Indeed the one-component constant trial field v has bounded Q by the frame formula. Its pairing with g is \(\int (b\cdot v)^2\), uniformly bounded below by P:241–245 (also C0:125–126,138–149), since its norm is one. Optimize its scalar multiple. The upper bound uses \(|b|\le2\). This uniform lower bound strengthens the full-support argument in §1.

Take \(k=\lceil b_0\log(2+b_0)\rceil\) and R as in §3.2. The conclusions
\[
 \|D^j y\|\le R^j Y_0\quad(0\le j\le2k),\qquad
 \|H^k y\|\le(C R^2)^k Y_0                                         \tag{19}
\]
hold after increasing B. To check the forcing term, in the temporal gauge each path is a product of unit factors, and each link occurs only once in the pair. The coefficient g has a fixed number of holonomy factors, allowing repetitions from the two copies of b. For any sequence of j differentiated slots each differentiated copy of a quaternion product has bounded norm, with at most \(C^j\) assignments among the fixed copies. Inverses insert signed generators on the other side. There are at most \(C l\) possible nonzero indices per differentiation. Hence \(\|D^j g\|\le C(C\sqrt{l/\beta})^j\). This is at most \(C'R^jY_0\) by (18), \(l=\lceil(1+\beta)^2\rceil\), and \(R\gtrsim b_0/\sqrt\beta\) on the prescribed tails. In the induction of §3.2 replace \(D^j Lz\) by \(D^j g\), using the restricted matrices M,N, still of bounded incidence. This proves (19), including the assertion about H by the identical contraction estimate. It is important here that no spectral assumption on y is required.

### 5.2 Returning through a possibly singular temporal coupling

**PROVED.** The curl of y need not be small enough for (6) to give a lower bound on the gain. Instead, for any smooth row u and corresponding preceding row of link variables Y, I use
\[
             \|u\|^2\le C\sqrt\beta\,\|Au\|(\|u\|+\|Du\|).         \tag{20}
\]
For one link put \(a_0=Y\cdot U\). By (2), \(|c|^2=1-a_0^2\), so \(|Au|\ge|a_0||u|\). In the Y variable,
\(\sum_a(X_{Y,a}a_0)^2=1-a_0^2\) and \(\sum_a X_{Y,a}^2a_0=-3a_0\). Integrate the sum of the derivatives of \(a_0(X_{Y,a}a_0)|u|^2\) against the weighted law. The differentiated first two factors give \((1-4a_0^2)|u|^2\). The other terms are bounded in the integral by
\[
       \sum_a \|a_0 u\|\left(2\|X_{Y,a}u\|
                                      +\|(X_{Y,a}V)u\|\right).
\]
For each selected X the score norm is at most \(C\sqrt\beta\|u\|+2\|Xu\|\). Indeed integrate \(X((XV)|u|^2)\) and use \(|X^2V|\le C\beta\) as in P:224. Move the \(4a_0^2\) term to the other side and sum over positions by Cauchy–Schwarz. This proves (20), with all weights allowed to follow the singular set.

For a sweep inwards in I from either side, let \(u=y_t\), \(x_t=\|y_t\|/Y_0\). On each side record the exterior force \(A y_{\rm first}\) on the immediately omitted endpoint. Let \(\rho\) be the **larger** of the two force norms divided by \(Y_0\), so \(0\le\rho\le1\). This time both endpoints are themselves in the union \(I(J)\). Interpolating (19) as in §3.3, with the half power also,
\[
 \|Hu\|\le C R^2 Y_0 x_t^{1-1/k},\qquad
 \|Du\|\le C R Y_0 x_t^{1-1/(2k)}.
\]
By (20),
\[
                x_t^{1+1/(2k)}\le C\sqrt\beta R\,\|Au\|/Y_0.
\]
For the first row the last normalized force is at most \(\rho\). For every subsequent row **through and including the source pin**, the preceding row p is unforced. Its equation gives
\(\|Au\|/Y_0\le C R^2\max(x_p,x_s)^{1-1/k}\) with an absent s counted as zero. The source equation is never used as a homogeneous equation. Thus, writing
\[
       \eta=\frac{2k-2}{2k+1},\quad Q_1=C\sqrt\beta R^3\ge2,
\]
a row \(h'\) steps from the starting omitted endpoint has \(x_t\le Q_1^{h'}\rho^{\eta^{h'}}\) through the pin. For the first step use \(1/(1+1/(2k))\ge\eta\) and \(\rho\le1\). All rows are reached in at most \(b_0\) steps. Squaring and summing, or just bounding the largest component row, gives
\[
      1\le\sqrt{2b_0}\,Q_1^{b_0}\rho^{\eta^{b_0}},
      \qquad
      \rho\ge (C b_0^3/\beta)^{-b_0}.                             \tag{21}
\]
For the second inequality \(Q_1\le C b_0^3/\beta\) and
\(1-\eta^{b_0}\le 3 b_0/(2k+1)=O(1/\log b_0)\). The exponent correction in the logarithm costs \(O(b_0)\), absorbed in C. This is one reason to retain high moments with uniform constants in (7).

### 5.3 Convert the force into additional scalar work

**PROVED.** Choose the endpoint attaining \(\rho\). Let F there be \(A y_{\rm first}\), with the sign so \(\langle y,F\rangle_{\cal Q}=-\|F\|^2\), and zero elsewhere. This identity follows from the mixed block since the other neighbor outside I has zero component. F is orthogonal to g in ordinary \(L^2\). Moreover
\[
       {\cal Q}(F)\le C R^2 Y_0^2\,\rho^{2-1/k}.                   \tag{22}
\]
In detail, \(\|D^j F\|\le C R^j\exp(Ck/(R\sqrt\beta))Y_0\) for \(j\le 2k\) by the first estimate in (9) with multiplier A. The H contraction after (10) therefore gives \(\|H^k F\|\le(C R^2)^kY_0\) by increasing C (the single exponential is bounded by a constant to power k). Interpolate for \(\|DF\|\) as above using \(\|F\|=\rho Y_0\). The upper Bochner bound by \(C(\|DF\|^2+\|F\|^2)\) gives (22).

The trial \(y+\lambda F\) is allowed on the union. Optimizing the real \(\lambda\) gives additional work at least \(\|F\|^4/{\cal Q}(F)\). By (18), (21) and (22),
\[
 \frac{{\cal R}_{I(J)}(f)}{\sum_{j\in J}{\cal R}_{I_j}(f)}-1
       \ \ge\ \frac{\|F\|^4}{{\cal Q}(F)R_I}
       \ \ge\ c R^{-2}Y_0 \rho^{2+1/k}
       \ \ge\ (C_6 b_0^3/\beta)^{-2b_0}.
\]
In the last step \(Y_0\ge c\), \((b_0/k)\log(C b_0^3/\beta)=O(1)\) and any polynomial loss is absorbed by increasing \(C_6\). This proves (17). In particular both single-window work bounds in this argument are on its **optimum**. Using trials in both the numerator and the denominator in the last quotient would be invalid.


## 6. Last saving and the first unpaid part

**PROVED · use the signed bilinear form at the cut.** In (14) the actual cross charge divided by 2 at a cut is
\[
              c_j=\langle w_j,A_{j,j+1}w_{j+1}\rangle ,
\]
using the convention of (2). If approached from the other end transpose the matrix and reverse the indices. Use the order p,t starting from the end chosen for the cut, and let \(p_i\) be as in §4. In the proof of (6), \(\|A z_t\|\le C b_p\) **before** paying \(\sqrt\beta\). By (5), (12)–(13), \(n_p,n_s\le C E D^{p_i}\) and
\[
       \|H z_p\|\le C R^2 (E D^{p_i})^{1-1/k} X^{1/k}
                        \le C R^2 E D^{p_i}.
\]
In fact \(\log(X/E)=O(d\log d)\) by the inequality preceding (12), so \((X/E)^{1/k}\) is bounded. Restoring \(w-z\) costs at most E in the projected component norm. Consequently
\[
       |c_j|\le C R^2 D^{2p_i} E^2,\qquad R^2\le C d^2/\beta .
\]
This saves a factor of order \(\sqrt\beta\) in the excess bound compared with (15) for the same D. By the same geometric sum, the two sides together give
\[
\boxed{\displaystyle
  1+(C_6 b_0^3/\beta)^{-2b_0}
    \le K_{\rm inv}(J,h)\le K_{\rm all}(J,h)
    \le 1+\min\left\{\frac{4D}{1-D^{-2}},\frac{C_7 d^2}{\beta}\right\}D^{2p_*}
    =:K_+(J).}                                                     \tag{23}
\]
Here inv denotes the circle-invariant subclass. Equation (16) still gives the two leading orders. The lower end of (23) minus one has logarithm
\(-6(P/(na))\log(1/a)+2(P/(na))\log\log(1/a)+O_{r,P}(1/a)\).
Equations (16), (17) and (23) concern the specified law with all other variables integrated, with the same conditional law on the two sides. All the constants in (23) can be fixed independently of the cutoff. No fixed constant for the **right side as a whole** is obtained.

**PROVED · what a large ratio would have to pay.** The crude use of a single cut can be replaced for each optimizer by a simultaneous bound along the entire cell. With \(E^2={\cal R}_{I(J)}(f)>0\), put
\[
       h_i=\left(\sum_{j=s_i}^{s_{i+1}-1}\frac{1}{(c_j)_+}\right)^{-1},
       \qquad 1/0=+\infty,\quad 1/(+\infty)=0.
\]
These \(h_i\) are numbers unrelated to the temporal background h. Writing \({\cal K}(f)\) for the ratio,
\[
      {\cal K}(f)-1\ \le\ \frac{\pi^2}{2E^2}\sum_{i=1}^{m-1} h_i.  \tag{24}
\]
To see this, between pins i and \(i+1\) use the coordinates
\((\cos^2 t,\sin^2 t,\sqrt2\sin t\cos t)\) of P:373–378, the third one shared as an extra coordinate. From 0 to \(\pi/2\) give the jth edge increment \((\pi/2) h_i/c_j\) if all \(c_j>0\). Otherwise take the whole turn at an edge with \(c_j\le0\). End cells use the sole parent with weight one. The vector has norm one and squared speed two. In the sum of energies **including** the extra coordinate, diagonal terms are unchanged and the excess is exactly the sum of \(c_j\) times the squared chord for each edge. Drop the nonnegative extra energy, bound the chord by arc length, and pair as in §4. This proves (24), including when many charges are negative. Each split was made with deterministic numbers after taking the integrals for that very w. There is no differentiation of a configuration-dependent partition.

Thus if \({\cal K}(f)>K>1\), there is one internal cell, of length b in lattice edges, with **all** charges positive and
\[
 \begin{split}
 h_i&>H_*:=\frac{2(K-1)E^2}{\pi^2(m-1)},\\
 \sum_{j\in S} c_j&>|S|^2 H_*
       \quad\text{for every nonempty subset S of its edges}.
 \end{split}                                                       \tag{25}
\]
The second line is Cauchy–Schwarz on S. In particular at least half its edges have \(c_j>bH_*/2\), and the full charge sum is \(>b^2H_*\). This is necessary for the actual ratio, even on fields concentrating in configuration space. A large ordinary norm buried in isolated rows cannot by itself cause failure. The mixed derivative argument bounds transmission from both ends, but the remaining bound on even the smallest positive charge along this cell can be as large as the excess in (23) times \(E^2\). I get no cutoff-independent upper bound of the needed size for (24). A large right side in (24) would not prove a violation, since the splitting was a particular choice.


**PROVED · a nonvacuous use of (25).** With the actual load from §5 put
\(\Delta=(C_6 b_0^3/\beta)^{-2b_0}\). The same proof gives some full internal cell satisfying (25) with non-strict inequalities and \(K-1=\Delta\), by (17). Its total signed charge divided by the union work is at least \(2 b^2\Delta/(\pi^2(m-1))\). This too is a vanishing guarantee. The result does not require any favorable probability of smooth background fields.

### 6.1 Visibility of the unpaid term

**PROVED · direct check on the load giving (17).** For this paragraph choose the axis v by the normalized imaginary temporal holonomy based at the pin vertex. Put it zero on the central exception, of marginal probability zero by absolute continuity and the Haar product law before tilting. This convention makes the load gauge invariant as a function of the full configuration. It is used only for this observation. The bound (17) itself uses a unit axis also at exceptional h. With g from §5 set \(G=\delta_h g\). This is a gauge-invariant function of h and the pin and its two neighboring spatial rows. Indeed weighted adjunction is equivariant under the isometries taking one temporal background into another. At every nonexceptional h, \(\|G\|>0\). Where \(g_e\ne0\), the dependence of G on the corresponding spatial link one row later is a nonconstant linear functional of its quaternion through the derivative of the temporal plaquette. No other term of G contains that link, and the conditional density has full support.

Use the mark \(Z_0=\beta^{-1/2}\delta_h dG\) and its difference from a translate with the three rows of the translated \(dG\) outside the union, possible by P:74. The translate acts on the whole formula including h. The mark may use the full temporal lines. It is bounded at each fixed stage, with no uniform bound asserted. Its difference has zero conditional mean. Test the union optimizer w and the single-window optimizer y against the difference, as in P:298–301. For either \(u=w,y\),
\[
  \beta^{-1/2}\langle Z_0-\tau Z_0,\delta_h u\rangle
    =\langle dG,u\rangle_{\cal Q}
    =\langle dG,g\rangle
    =\|G\|^2>0 .
\]
Here \(d^2=0\), the translated gradient is separated in components by at least one unused row, and \(dG\) belongs to both support spaces on the tail. Thus a gauge-invariant nonstationary mark sees both responses. **It is exactly blind to their difference**, although \(\|w-y\|_{\cal Q}^2={\cal R}_{I(J)}(f)-R_I>0\) by orthogonal projection and (17). This is why seeing a response alone does not settle the physical interpretation of the gain.

**PROVED · finite-stage sense in which it can be seen.** Here is a precise scope. For any fixed \(K_1>K_2>1\), if an invariant load has ratio \(>K_1\), an invariant load with ratio \(>K_2\) can be chosen whose unit Q response has conditional overlap bounded below with a bounded gauge-invariant nonstationary mark. All constants in this assertion are uniform on the tails at fixed r,m. This is an assertion about possible offending loads. The overlap may come entirely from an added component. There is no claim that the component responsible for large gain couples to continuum stress.

Take F to be the real normalized trace of a square spatial loop at an interior pin, with leg length \(s=\lceil\beta^{3/2}\rceil\). Its \(M=4s\) edges are distinct eventually. Shift it to a row outside the union and use \(Z=F-\tau F\). It is bounded by two and has zero conditional mean by P:320–322. Let \(u_Z\) denote the Q representative restricted to the union as in P:298–307. Then \(\|u_Z\|_{\cal Q}\le2\), and
\[
 \|dF\|^2\ge c M,\qquad
 \|dF\|_{\cal Q}\le C M/\sqrt\beta,\qquad
 \langle u_Z,dF\rangle_{\cal Q}=\|dF\|^2/\sqrt\beta .
\]
Indeed each differentiated edge contributes the squared imaginary length of the holonomy by the unit-sphere metric. Its expectation tends to a strictly positive Haar value by the one-leg argument of P:218–231,239 with s in place of l (\(s/\beta\to\infty\)). The second bound follows by the upper Bochner estimate, since the Hessian has squared norm at most \(C M^2\) by differentiating pairs of slots, and \(M\ge\beta\). The last equality uses disjoint differentiated components. In particular this time difference has positive variance.

In the union let N be the invisible subspace and \(P_N\) its Q projection. On its unit sphere the linear functional of Z has size at most
\[
        \beta^{-1/2}\|dF\|\sup_{n\in N,\ \|n\|_{\cal Q}=1}\|n\|
                \ \le\ C\sqrt{M/l}=o(1)                          \tag{26}
\]
by P:233–239. The shifted derivative has no component there. Project \(dF/\|dF\|_{\cal Q}\) off N. By (26) this retains overlap at least a fixed \(c_0>0\) with \(u_Z\). The projection commutes with the residual circles by P:380. Since the Q-adjoint of B has dense range in \(N^\perp\) (the orthogonal complement of its range is the kernel of B), approximate there by scalar Riesz fields, averaging the loads over the circles. Normalize to obtain an actual invariant scalar response p of Q norm one with \(\langle u_Z,p\rangle_{\cal Q}\ge c_0/2\).

For the unit offending response w, set \(w'=w\pm\epsilon p\) with the sign increasing the absolute overlap. The sum of squared window projections of a unit field is at most two, by the two parities of the open list (P:249–254). Hence the ratio of the perturbed load is at least
\[
              \frac{(1-\epsilon)^2}
                   {(1/\sqrt{K_1}+\sqrt2\,\epsilon)^2}.
\]
Choose \(0<\epsilon<1\) small enough to keep this above \(K_2\). The normalized overlap is at least \(\epsilon c_0/(2(1+\epsilon))\), and the perturbed field necessarily satisfies (25) with \(K_2\). Arbitrary proximity to a finite supremum allows only a correspondingly small guaranteed overlap by this method. For one given optimizer the pairing is exactly \(\beta^{-1/2}\langle Z,\delta_h w\rangle\), which could vanish, for example on a coclosed field. What is **open** is whether a physical mark detects the amplifying part itself. Even the loop just used has physical diameter tending to zero. This distinguishes the visibility assertion from a fixed-scale spectral conclusion.


## 7. Decision in the requested units

**PROVED · deficit to both cleared thresholds.** Put
\[
 T_m=\frac1{1-\cos(\pi/(m+1))},\qquad
 K_{\mathrm{loose}}=\frac{T_m-2}5,\qquad
 K_{\mathrm{sharp}}=\frac{(\sqrt{6T_m-2}-2)^2}{18}.
\]
The last formula follows by setting \(x=\sqrt{2K}\), since \(K+(1+\sqrt{2K})^2=1+2x+3x^2/2\). These are strict ceilings, with \(K_{\mathrm{sharp}}\) for P's (12), both as cleared at C0:212–229,384–391. Use \(K_{\rm best}(h)=\max_J K_{\rm all}(J,h)\) and \(U=\max_J K_+(J)\). The guaranteed fraction of the union work recovered by the sum of window works for **every** load is at least \(1/U\). There is also an actual adapted load with fraction at most \(1/(1+\Delta)\). For either ceiling \(K_c\),
\[
 1+\Delta-K_c\le K_{\rm best}(h)-K_c\le U-K_c,\qquad
 \text{unpaid fraction in the upper-bound proof}
        =\left(\frac1{K_c}-\frac1U\right)_+ .
\]
Here the fraction refers to the required sum divided by the union work. The pass requires strict excess above \(1/K_c\), common over the windows and loads. In the original slack units the guaranteed lower bounds on slack from (23) are
\[
      1-\frac{2+5U}{T_m},\qquad
      1-\frac{1+3U+2\sqrt{2U}}{T_m}.
\]
Both go to minus infinity already in the inner limit. This is a failure of the **estimate**. The upper bounds on slack obtained by replacing U with \(1+\Delta\) remain positive eventually for every \(m\ge5\). For example \(T_5=4+2\sqrt3\), and even \(K=109/100\) fits the loose ceiling since \(69^2<3\cdot40^2\). The lower bound therefore does not refute the choices that matter. For \(m=3,4\) the cleared ceilings are below one, as in C0. Nothing here changes either required margin.

**PROVED and CHECKED at source · loads and quantifiers.** No invariant load was omitted in (23). The zero denominator was handled in §4. For the complementary circle characters P:380–405, CHECKED at C0:193–201, gives the much smaller upper bound \(1+C\beta P a/r^2\) for their whole work ratio. The two works add separately under this orthogonal splitting, so the combined quotient is a denominator-weighted average on the nonzero parts. Thus one can use the larger of that upper bound and the invariant upper bound, and one must allow the entire denominator to be invariant. In particular there is no guaranteed positive fraction on the cheaper characters. For fixed r,m, all the work bounds in (23) hold simultaneously on the entire space of h for sufficiently fine stages at each sufficiently large P. They use the matching only as specified at P:47–51. They apply to any of those witnesses conditionally on its premises. They do not select or verify a witness. First the mesh tends to zero at fixed P, then \(P/n\to r\) as the periods diverge. There is no joint thermodynamic limit claim. In particular even a lower bound with no bad h costs nothing against fixed K above one if its excess goes to zero.

**ARGUED · stop, P:144–152.** The loss in the direct propagation proof is in estimating \(\|H z_p\|\) relative to the size on the preceding row in (6). Interpolation needs a moment of order \(d\log d\) to keep the repeated exponent loss bounded on the logarithmic scale. It still permits an amplification of order \(d^2/\sqrt\beta\) per step. Using the projection at the last cut saves one factor of order \(\sqrt\beta\), and distributing the turn in (24) uses all the intervening rows. If their positive charges increase geometrically from an end, their reciprocal sum can still be controlled by just the end term. For example for numbers \(c_j=c_0 R_0^j\), \(R_0>1\), the reciprocal sum from zero to \(b-1\) is \(c_0^{-1}(1-R_0^{-b})/(1-R_0^{-1})\). This is an accounting check only. There is no proof of that profile on Wilson. I cannot cut the price of the remaining positive cells to a constant, or prove a surviving violation. In the opposite direction the mandatory force argument gets through every step but can lose order \(b_0^3/\beta\) at each. Its gain in (17) can disappear. I stop at exhaustion of these estimates. I have no method turning these bounds into the missing strict comparison, and no further change of variables is being offered as a reduction.

**ARGUED · physical scope.** The Abelian commutator gives zero in (2) of P. Neither the adaptive lower bound nor (26)'s use of the invisible estimate then works. A stationary label cancels in Z. A surviving nonstationary mode meeting the detector and phase premises would still have to obey P's conditional implication if S passed. Omitting degrees of freedom from the spatial cost or from the detector invalidates that application. No assertion about the full physical spectrum, phase construction, other groups, or movement of an endpoint follows here. Under P:146,150–152 the disposition is one C of this open return. I identify no K1 against S and request no repair or further ordinary author run.


## 8. Kernel scope and execution

**CHECKED by the author.** The files in `ym4d-S-2567/` are the sole supporting files. The checkpoint gives the three staged source hashes, unchanged on closing verification. I used the staged texts, with no external research, numerics, base replay, other unchecked arguments as premises, records edited, commit, publication, dispatch or account action. I did not run the outside thread. Some large initial source displays were truncated. I obtained the portions needed for the proof and verdicts by narrower reads. No missing text from a truncated display is a premise.

**CHECKED by the Lean 4.36.0 kernel on this machine.** `Strip.lean` checks finite identities and arithmetic only. The first three theorems give the four-square coordinate identity, the second generator turn and the product-rule algebra of (2)–(3). The square identities and absorption cover the scalar algebra of the derivative and score estimates. `power_deficit` proves the Bernoulli bound after clearing denominators for arbitrary natural step count, including the exponents used in (12) and (21). The next three cover the middle index, the indicated right half of a pin region and the paired-square identity. The left half follows by reversing order. The next four check the exponent subtraction, the quadratic gain identity, the two cost polynomials and the example with \(m=5\) after reducing to integer comparisons. The final four check the partition polynomials, the weighted chord identity, the complementary half count and the difference of squares for the visibility comparison. Theorems on integer polynomials are arithmetic receipts. The extension of identities to real variables uses their polynomial expansions, and the real inequalities are argued in the text. Neither the differential identities, Hilbert space estimates, conditional integrals, spectral calculus, limits nor (23) as an analytic theorem were verified in Lean.

**CHECKED by the author · process.** `preflight.js` was run through the tool runtime before each job. `preflight.tsv` records trial, process inventory exit, inventory length, Lean matches, memory exit, free percentage and disposition. Each showed zero other Lean processes and 70 percent free memory before running

```text
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Strip.lean
```

The first build failed on the unavailable tactic `by_contra`. Its error-generated placeholder makes that build unusable. I discarded it, replacing the tactic with a case split. The second build succeeded. The third adds the four checks for §6 and is the definitive source. No source placeholder or native decision procedure was used. Verbatim logs follow, including all axiom prints.

**FAILED · discarded · ym4d-S-2567/strip-1.log**

```text
'Strip.ambient_frame' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.second_turn' depends on axioms: [propext]
'Strip.missing_slot' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.derivative_square' depends on axioms: [propext, Classical.choice, Quot.sound]
Strip.lean:40:3: error: unknown tactic
Strip.lean:39:41: error: unsolved goals
x y : Int
hx : 0 ≤ x
hy : 0 ≤ y
h : 4 * x ^ 2 ≤ y ^ 2 + 2 * y * x
⊢ x ≤ y
'Strip.absorption' depends on axioms: [sorryAx]
'Strip.sphere_score' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.power_deficit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.cut_depth' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.pin_region' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.cut_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.force_exponents' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.work_gain' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.margin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.five' does not depend on any axioms
```

**CHECKED · before §6 additions · ym4d-S-2567/strip-2.log**

```text
'Strip.ambient_frame' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.second_turn' depends on axioms: [propext]
'Strip.missing_slot' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.derivative_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.absorption' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.sphere_score' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.power_deficit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.cut_depth' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.pin_region' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.cut_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.force_exponents' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.work_gain' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.margin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.five' does not depend on any axioms
```

**CHECKED · final · ym4d-S-2567/strip-3.log**

```text
'Strip.ambient_frame' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.second_turn' depends on axioms: [propext]
'Strip.missing_slot' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.derivative_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.absorption' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.sphere_score' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.power_deficit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.cut_depth' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.pin_region' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.cut_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.force_exponents' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.work_gain' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.margin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.five' does not depend on any axioms
'Strip.partition' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.chord' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.half_edges' depends on axioms: [propext, Quot.sound]
'Strip.visibility' depends on axioms: [propext, Classical.choice, Quot.sound]
```

RESULT: PROVED in writing pending C — (23) bounds the entire worst Wilson work ratio for all h, with a strictly positive but vanishing guaranteed gain for a circle-invariant load that follows its holonomies. Equation (25) quantifies a necessary contribution across a full overlap. Lean checked the stated finite arithmetic only. FAILED to prove or refute (S). The first unproved step is a mesh-independent bound below a cleared ceiling on the invariant work ratio at one fixed physical width and length with the common good-set probability, or a violation surviving all those choices. No mass gap or endpoint change.

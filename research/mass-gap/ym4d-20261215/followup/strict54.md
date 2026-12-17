# ST54. A missing axial light ray and the lower edge

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-strict54 with review by strictcrit54 and lead54. Same-family exploratory mathematics. Independent review and formal verification remain open.

## 1. A test on a bounded interval away from zero

Use the **same** continuum law, strictly buffered local words, signed permutations, joint spectral measures and completions as in [MA54 §5](match54.md). The inputs below are its axial representations, componentwise bound and Euclidean cone, the spatial density estimate [CC50 §1](cone50.md) and, for sharpness of the implication, the threshold support assertion in [MAT50 §6](mat50.md). These arguments use the scalar continuation hypotheses supplied in MA54. They do not require a stationary-cube heat estimate. The proof also applies in any one conditioned phase retaining these inputs. A missing ray here means an open support hole about a nonzero point of the ray. The exact ray has zero spectral projection even in the massless control.

Write $\Pi$ for the joint spectral resolution in the time completion. Let $\mu$ be the lower edge on the orthogonal complement of the **entire** kernel, with empty infimum $+\infty$. For one component $j$, any $0<A<B<\infty$ and $0\le c<1$ put
$$
           T_j=T_j(A,B,c)=\{A\le E<B,\ |p_j|>cE\}.
$$
Then the proposed sharp equivalence is
$$
              \Pi(T_j)=0\quad\Longleftrightarrow\quad
                      \mu\ge B\sqrt{1-c^2}.                         \tag{1}
$$
By the signed permutations it suffices to exclude just the part $p_j>cE$. In particular $\mu=0$ forces every nonzero axial light ray into the joint support, by shrinking the windows about any prescribed point and using $|p|_2\le E$. One can take $A$ arbitrarily close to $B$. No uniform fraction bound all the way down to zero is assumed.

For a positive edge, (1) follows from the invariant mass bound and full lower surface of MAT50. Indeed a point of positive energy $E<B$ must have $|p_j|/E\le\sqrt{1-\mu^2/E^2}$ there. If $0<\mu<B\sqrt{1-c^2}$, take $E$ strictly between $\max(A,\mu/\sqrt{1-c^2})$ and $B$ and momentum $\sqrt{E^2-\mu^2}\,e_j$ on that surface. It lies in the interior of the tube, so a neighborhood has nonzero projection. A point of support on the boundary of a Borel set need not give that set any mass. Thus the issue is the implication from a hole to **some** positive edge. At zero edge the infima of tilted functionals in MAT50 alone can all be zero at the origin.

## 2. Crossed measures and a quantitative return test

Fix a regular bounded local future word $F$ of supremum at most one. For the raw displacement correlation of $\theta\overline F$ and $F$, remove the constant $b_0=\nu_F^{\rm all}\{E=0\}$. In positive time this gives
$$
  C_0(\tau,x)=\int_{E>0} e^{-\tau E+i x\cdot p}\,d\nu_F^{\rm all},
                 \qquad \tau>0 .
$$
Use only axes 1 and 2 for the spatial circle. For $i=1,2$ let $j$ denote the other axis in this pair. For $\sigma=\pm1$ use the signed $i$ axis as time. Taking fixed shifts into opposite halves as in MAT50 (6), the same subtracted scalar on its axial domain is
$$
 C_{i,\sigma}(z)=\int_{E>0}
          e^{-(\sigma z_i-d)E+i\sum_{\ell\ne i} z_\ell p_\ell}
                     d\omega_{i,\sigma}(E,p).                       \tag{2}
$$
Take one $d\ge1$ sufficiently large for all four choices. The two shifted readings defining each cross measure are fixed bounded local vectors $u_{i,\sigma},v_{i,\sigma}$ of norms at most one. For example translate the first mark by $-\sigma d e_i/2$ and the second by $\sigma d e_i/2$, reflecting and conjugating the first for the bra. All tangential shifts stay in the integral. Total variation is at most one, by Cauchy on disjoint spectral pieces. The zero constant in every chart equals $b_0$ by taking simultaneous real displacement $\tau=\sigma z_i\to\infty$ with the other components zero in both full representations. The cone kills tangential momentum at zero, and bounded convergence removes the positive part. On common domains full representations agree by real uniqueness as in MAT50 §3. This argument does not take a spectral projection of a local reading and then presume that it is still local.

No vanishing is needed for the following estimate. In each chart use its indicated tangential component $j$. Put
$$
 \begin{split}
   \beta_F&=\max_{i,\sigma}|\omega_{i,\sigma}|(T_j),\\
   \beta_F(r)&=\max_{i,\sigma}
      \int_{T_j}\exp[-r(E-|p_j|)/(2\sqrt2)]\,d|\omega_{i,\sigma}|.
 \end{split}
$$
These are absolute masses. Each unweighted term is at most
$\|\Pi_i(T_j)u_{i,\sigma}\|\ \|\Pi_i(T_j)v_{i,\sigma}\|$ in the corresponding completion. These are the same four fixed pairs at every radius and time. For readings of supremum at most $M>0$, apply the statement to $F/M$, so the masses in it are divided by $M^2$ and the final bound is multiplied by $M^2$.

Choose $K_F\ge1$ so that
$$
             \beta_F(r)\le \min(\beta_F,K_F/r).                      \tag{3}
$$
Indeed on $T_j$, $|p_\perp|^2\le 2B(E-|p_j|)$ for the two other tangential components. Use cross variation bounded by the average of the two diagonal measures. By CC50 (1) both spatial marginals restricted to $E\ge A$ have density at most $C_0(d'+A^{-1})^3$, taking $d'$ sufficient for those shifted words. Integration over $|p_j|\le B$ against $\exp[-r|p_\perp|^2/(4\sqrt2 B)]$ costs $8\sqrt2\pi B^2/r$. The density input also implies zero variation on $E=|p_j|>0$, by taking a countable union of positive-energy bands.

There are $k,\alpha>0$ depending only on $A,B,c$ and $C_F<\infty$ depending also on the fixed support shifts, such that for $R=\tau/2\ge1$,
$$
 \begin{split}
 e^{-h\tau}\nu_F^{\rm all}\{0<E\le h\}
  &\le C_0(\tau,0)\\
  &\le C_F\left[e^{-kR}
        + b_R^\alpha\left(1+\alpha^{-1}
                      +\log_+\frac{K_F}{R\beta_F}\right)\right],
 \qquad b_R=\min(\beta_F,K_F/R),\quad h>0 .                           \tag{4}
 \end{split}
$$
At $\beta_F=0$ the whole second term is zero. The proof gives the stronger error $C_F[\beta_F(R)^\alpha+\int_R^\infty\beta_F(r)^\alpha\,dr/r]$ in its place, with constants adjustable. In particular the exponential rate when the four tubes are empty is independent of the word. The symbols $C_0(\tau,0)$ and the absolute density constant of CC50 are unrelated.

## 3. Holomorphic comparison on the circle

Set $z_0=\tau$, $z_1=s$, $z_2=is$, $z_3=0$ and write $s=re^{i\varphi}$, $z_\ell=X_\ell+iY_\ell$. Use the axis with larger $|X_i|$ and sign $\sigma=\operatorname{sgn}X_i$. On each of the four resulting closed sectors,
$$
       ar=|X_i|=|Y_j|\ge r/\sqrt2,\qquad |Y_i|\le ar .
$$
At a boundary both choices have the same $a$. In (2) retain only
$$
                0<E<B,\qquad (E,p)\notin T_j .
$$
Call the result $L_{i,\sigma}$. This is entire in the displacement by the bounded spectral support. At the given circle points it is bounded by $e^{dB}$. In the interior of a sector the usual full spatial domain may fail even for arbitrarily large $r$.

We show the following two estimates with common constants.

* On a sector boundary of radius $r$ the two adjacent $L$ values differ by at most $C_F(e^{-kr}+\beta_F(r)^\alpha)$.
* On the inner circle $r=R$ the active $L$ differs from $C_0(\tau,x)$ by the same bound there.

For either difference replace $X_\ell+iY_\ell$ by $X_\ell+i\lambda Y_\ell$ for $\ell=1,2$. Use the analytic disc
$$
 f(\zeta)=\frac{2i q\zeta}{1-q\zeta},\qquad
 \lambda=1-\varepsilon f(\zeta),\qquad
 N=\frac{2q}{1-q},\qquad 0<q<1,\quad
 0\le\varepsilon\le\varepsilon_0=\frac{1-c}{4N}.
$$
At zero this is the desired point. The full time integral when used is holomorphic and bounded by one throughout the closed disc and a neighborhood, since $(5/4)\sqrt2 R<\tau$. Write $f=t+iu$, $m=t-|u|$, $m_\pm=\max(\pm m,0)$ and $L=\varepsilon ar$. The signed real normal and the absolute imaginary tangential coordinate satisfy
$$
 \begin{split}
 n&=\sigma\Re z_i(\lambda)=ar+\varepsilon u\sigma Y_i,\quad
 y=|\Im z_j(\lambda)|=(1-\varepsilon t)ar\ge3ar/4,\\
 n-y&\ge Lm,\qquad n-cy\ge (1-c)ar/2.
 \end{split}
$$
The second inequality uses $|\varepsilon f|\le(1-c)/4$. These bounds hold for each active chart, and for both at the boundaries.

Let $D$ denote the indicated difference on this disc. For $m\le0$, the retained $E<A$ part costs at most $e^{dB+A Lm_-}$ and the retained $A\le E<B$ part costs at most $e^{dB}$ by the second inequality. For $m>0$ and $Lm>d$, compare via the full representations. Each high tail $E\ge B$ costs at most $e^{dB-B Lm}$. The deleted part in the tube costs at most
$$
         e^{dB-A Lm}\,\beta_F(r)
$$
by retaining $y(E-|p_j|)$ in the exponent. For $0<Lm\le d$ the crude bounded estimate is absorbed by increasing the constant. Thus on the circle $|\zeta|=1$,
$$
 |D|\le C_F \exp(A Lm_- - B Lm_+)
           \left(1+\beta_F(r)\exp((B-A)Lm_+)\right).              \tag{5}
$$
Choose
$$
 L=\min\left(\varepsilon_0 ar,\
       \frac{\log(1/\beta_F(r))}{(B-A)N}\right),
$$
using $+\infty$ for the second entry at zero. This is one fixed disc for the comparison. The parenthesis in (5) is at most two.

Write $\langle\cdot\rangle$ for circular mean. The imaginary part $u$ on the circle is the Poisson kernel minus one, so $\langle |u|\rangle\le2$. The real part is $-2q\sin\theta/(1-2q\cos\theta+q^2)$ at $\zeta=e^{i\theta}$. Integrating on half circles gives
$$
       \langle t_+\rangle=\langle t_-\rangle=
                    \pi^{-1}\log\frac{1+q}{1-q}.
$$
Since $A m_- - B m_+$ is decreasing with slopes of magnitude at most $B$, its mean is at most $-\kappa$, where
$$
       \kappa=(B-A)\pi^{-1}\log\frac{1+q}{1-q}-2B .
$$
Fix $q<1$ sufficiently close to one for $\kappa>0$. This choice permits an arbitrarily narrow interval. The submean inequality for the logarithm gives $|D(0)|\le 2 C_F e^{-\kappa L}$. The two claimed estimates follow with
$$
           k=\kappa\varepsilon_0/\sqrt2,\qquad
           \alpha=\kappa/((B-A)N).
$$
These rates can be very small. No uniform estimate as $A\uparrow B$ or $c\uparrow1$ was used.

## 4. Removing the outer circle

Integrate $L_{i,\sigma}(s)\,ds/(2\pi i s)$ on each sector of the annulus $R\le|s|\le S$ with its positive boundary orientation. The integral on each sector vanishes. On shared radii only the differences remain, bounded in sum by
$$
        C_F \int_R^S(e^{-kr}+\beta_F(r)^\alpha)\,\frac{dr}{r}.
$$
For **fixed** $\tau$ send $S\to\infty$. On its arcs the retained integrand before $ds/s$ has absolute spectral multiplier bounded by $e^{dB}e^{-aS(E-|p_j|)}$. The exceptional positive set $E=|p_j|$ is null by §2. Dominated convergence makes the outer contribution vanish. For the inner circle replace the four pieces by the time integral with the second estimate of §3. The full time integral is analytic throughout $|s|\le R$ by the componentwise cone, so its average is $C_0(\tau,0)$. This proves (4) by (3), splitting the radial integral at $K_F/\beta_F$ when it exceeds $R$.

Now assume the hole in (1). Signed permutations on the same law carry it to all four tests on **their entire spaces**. Consequently every $\beta_F=0$. For $0<h<k/2$ let $\tau\to\infty$ in (4). The corresponding spectral projection kills all regular local future words, hence the whole completion. Thus $\mu\ge k/2>0$. Section 1 sharpens this to (1). A one-component bound below $B$ gives (1) by restriction to any such interval. The limits take place after refinement and then at fixed $A,B,c,F$, with the outer radius taken to infinity before the physical delay. No uniform cutoff contour is asserted.

## 5. The same word on both sides

One can remove the crossed measures from the test using only 24 rotations. Let $\mathcal G$ be the determinant-one signed permutations of axes $0,1,2$, fixing axis 3. Average a raw word over $\mathcal G$ about the origin to obtain $G$, supported strictly inside $(-s,s)^3$ in these coordinates. Use $s\ge1$, $F=U_0(s)G$ and $d=2s$. In (2) the two vectors are precisely
$$
       [U_{\sigma i}(s)U_0(-s)G]_{i,\sigma},\qquad
       [U_{\sigma i}(s)U_0(s)G]_{i,\sigma},
$$
since $\theta_i\theta_0 G=G$. Here $U_{\sigma i}(s)$ translates along $\sigma e_i$. Hence the cross measure differs from the diagonal measure of $[U_{\sigma i}(s)G]_{i,\sigma}$ by the factor $e^{2is p_0}$ of modulus one. A rotation in $\mathcal G$ sends $\sigma e_i$ to $e_0$ and $e_j$ to $e_1$, choosing the sign on the remaining axis for determinant one. It preserves the raw law and $G$, and intertwines the reflected spaces. Thus
$$
 \boxed{\quad \beta_F=\nu_F^{\rm all}(T_1),\qquad
   \beta_F(r)=\int_{T_1} e^{-r(E-|p_1|)/(2\sqrt2)}\,d\nu_F^{\rm all}.\quad}    \tag{6}
$$
Equation (4) now compares low returns of a single word with its own tube mass. For **each** such word separately, (1) for $j=1$ or $2$ holds with its own positive threshold and its own measure, by (4) and MAT50 §6. This includes an infinite threshold for the zero positive part. One sign of $p_1$ suffices since the two spatial signs can be reversed simultaneously. To use axis 3 relabel before averaging.

These averages detect every joint band on the positive space. Adapt the translation argument of [OD53 §4](odd53.md). For any bounded local $G_0$ choose $s$ as above with slack. Choose $h,x>0$ dyadic so small that $U(-nh e_0+mx e_1)G_0$ still fits for $0\le n\le5$, $0\le m\le3$, and $xB\le\pi/2$. Write $\Phi_{nm}$ for the 24 vectors obtained by averaging each such translate and buffering by $s$. Use the polynomials with commuting spectral coefficients
$$
 \begin{split}
 Q(z)&=(z-e^{-hH})\prod_{\ell=1,2}
             (z^2-2\cos(hP_\ell)z+1)=\sum_n q_n z^n,\\
 W(z)&=(z-e^{-ixP_1})(z^2-2\cos(xP_2)z+1)=\sum_m w_m z^m.
 \end{split}
$$
On any bounded positive-energy band, with the restriction understood on both sides,
$$
   24\sum_{n,m}q_n w_m\Phi_{nm}
       =Q(e^{hH})W(e^{ixP_1})[U_0(s)G_0]_0 .                        \tag{7}
$$
Indeed a backwards time translation between buffered words can be inverted on this band. The $n$ multipliers before summation are powers of one of $e^{\pm hH},e^{\pm ihP_1},e^{\pm ihP_2}$ according to $g e_0$. Only $g e_0=e_0$ survives $Q$. The remaining four rotations send $e_1$ to one of $\pm e_1,\pm e_2$. Only the identity contributes after $W$. Coincident phases may annul its coefficient as well, but only on countably many spatial planes excluded by CC50 §1. The first factor is at least $2(hE)^5$ for $E>0$, as follows by taking the distance from $e^{hE}$ to each root.

For exact absence, (7) on each bounded positive band therefore transfers vanishing on any Borel subset from all 24 averages to the original buffered vector. Forward translation into that position is injective there. Moreover on $T_1$ with $c>1/\sqrt2$ there is a **uniform** estimate, for every $w\ge0$,
$$
 \|\Pi(T_1)e^{-wH}[U_0(s)G_0]_0\|
 \le \frac{1536}{(hA)^5(2xA/\pi)^3c(2c^2-1)}
       \max_{n,m}\|\Pi(T_1)e^{-wH}\Phi_{nm}\| .                     \tag{8}
$$
Indeed $\sum_n\|q_n\|\le32$, $\sum_m\|w_m\|\le8$. The three chord lengths in $|W(e^{ixp_1})|$ multiply to at least $2(2x/\pi)^3|p_1|\,|p_1^2-p_2^2|$ since all phase differences have absolute argument at most $\pi$. Use $|p_1|>cE$ and $p_2^2\le E^2-p_1^2$. This gives (8), without taking an inverse near a nodal plane. We have not claimed a uniform bound in (8) as $A\downarrow0$.

## 6. A three-reading test at one physical length

Fix **any** physical length $\ell>0$. For each regular buffered word let $G(t,x)=\mathbb E[(\theta\overline F)U_{(t,x)} F]$, including the full zero projection. Vary the word over the regular algebra, including finite linear combinations, with nonzero reflected norm. Put
$$
 \begin{split}
 D_\ell&=\sup_F
 \frac{G(\ell,0)-\operatorname{Re}G(\ell,\ell e_1)}
      {G(0,0)},\\
 M(u)&=\max_{0\le y\le\pi}
               e^{-\sqrt{y^2+u^2}}(1-\cos y),\qquad M(+\infty)=0 .
 \end{split}
$$
Then
$$
   \boxed{\quad D_\ell=M(\ell\mu),\qquad
       \mu>0\ \Longleftrightarrow\ D_\ell<e^{-\pi/2}.\quad}        \tag{9}
$$
This tests three **unsubtracted** real-displacement pairings. The denominator is exactly the squared reflected norm. The numerator is half the squared norm of $e^{-\ell H/2}(1-e^{i\ell P_1})[F]$. Density therefore gives the supremum of the continuous joint multiplier
$$
                         e^{-\ell E}(1-\cos(\ell p_1))
$$
on the joint support. Indeed localize spectrally in any sufficiently small neighborhood of a support point, take a unit vector in that range and approximate it by the regular algebra. This proves the lower comparison even if the point itself has zero projection.

At zero energy the multiplier vanishes. On positive support, $E\ge\sqrt{\mu^2+p_1^2}$ by MA54 and MAT50. Fold $\ell|p_1|$ to the smallest nonnegative angle $y$ with the same cosine, decreasing the minimum energy required. This proves the upper bound. For positive finite $\mu$, the axial points on the lower surface give equality. For $\mu=0$, (1) supplies every axial light ray. The all-static case gives zero directly. At $u=0$, the derivative of the objective is $e^{-y}(\sin y+\cos y-1)$, positive before $\pi/2$ in the open interval and negative after. The maximum is $e^{-\pi/2}$ at momentum $\pi/(2\ell)$. Thus a gapless sector must saturate the test at **nonzero** energy. For finite nonnegative $u$, $M$ is continuous and strictly decreasing since at the maximizing positive $y$ of the larger argument the value strictly increases on reducing that argument. It tends to zero.

For the matched Wilson limit a sufficient raw input is therefore a constant $0<\rho<e^{-\pi/2}$ with
$$
 \mathbb E[(\theta\overline F)U_{(\ell,0)}F]
 -\operatorname{Re}\mathbb E[(\theta\overline F)U_{(\ell,\ell e_1)}F]
          \ \le\ \rho\,\mathbb E[(\theta\overline F) F]              \tag{10}
$$
for all such words. One may prove (10) with a vanishing additive error per fixed word along the same refinement, using the matched Grams and rounding the three offsets. The same $\rho$ must work for the whole algebra. This asks for no convergence speed or time-dependent wait. It would give $\mu\ge M^{-1}(\rho)/\ell$. The sup in (9) involves arbitrary combinations even if measurements are given on individual generators. A bound keeping the massless constant itself is insufficient.

## 7. Controls and the remaining Wilson estimate

A free scalar of mass $M=B\sqrt{1-c^2}$ attains equality by $E^2-|p|^2=M^2$ on the one-particle support. Positive sums of such momenta have invariant mass at least $M$, so the other sectors respect the exclusion. For a massless scalar every such tube has positive one-particle weight for suitable compact future smearing. For example take a positive smooth bump small enough that its spatial transform stays nonzero for $|p|\le B$, and a nonnegative time bump with strictly positive Laplace transform. This gives weight on both caps under $d^3p/(2|p|)$. The axial ray itself has zero measure. The low return is of order $\tau^{-2}$ by radial rescaling. Bounded truncations approximate these probes in raw and reflected norm. A countable massive sum with masses decreasing to zero and arbitrarily small positive weights also hits each tube by its sufficiently light terms. A single test confined to a heavy summand can miss the chosen tube whenever the heavy mass is at least $B\sqrt{1-c^2}$. Conversely, a heavy shell itself hits a tube when $B>M/\sqrt{1-c^2}$ for its mass $M$. Occupation of a single tube does not show a zero edge. The extremum in (9) tests arbitrarily small hidden contributions by allowing all linear combinations and normalization by their own reflected norms. A second invariant from a shared static sign is unaffected by (1) or (4).

For the Wilson law of MA54, (4) with (6) gives an absolute low-energy test without assuming a decay rate. At fixed window a tiny but nonzero mass leaves an error. The estimate does not turn small observed masses into exact absence. One possible Wilson input would be vanishing of the diagonal tube masses on the averages of §5 for a single common window. That assertion and the alternative strict estimate (10) remain open, as do matching to the required Yang–Mills theory and identification of the full invariant space outside the indicated phases. No physical gap is inferred here.

**Readings.** [Input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/6c99a4d5118861822a0bf7469c99fa92b0541c31), [prior handoff](sources53.md), MAT50 §§3–6, CC50 §§1–2, OD53 §4 and the MA54 working text. Default-branch searches for “strict infrared cone”, “null circle” and “first mass hyperboloid” returned no files. Searches of open PRs for “strict infrared cone” and “mass hyperboloid” returned no matches. For comparison see Jacques Bros and Henri Epstein, [Microcausality and energy-positivity in all frames imply Lorentz invariance of dispersion laws](https://arxiv.org/pdf/hep-th/0204118#page=13), Property C, pp. 13–18. Their momentum-space continuation uses microcausality. The present argument uses scalar Euclidean displacement functions, bounded local vectors and four truncated spatial representations. No Lorentz action or microcausal field is assumed. No novelty or audit claim.

[Finite checks](strict54.py) · [output](STRICT54.txt). The quadrature and finite supports check constants, angular phases and failure modes. They do not test continuum Wilson dynamics or certify the contour argument.

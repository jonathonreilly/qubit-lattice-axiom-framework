# CC245. One local Wilson cube sum detects every bounded positive band of the local linear span

28 December 2026 UTC. Use [SD244 §§1–3](scalar244.md) including [CC243](critic243.md) and [MT200 §§1–4](match200.md). These are working inputs. Use the unselected isotropic four-dimensional pure Wilson SU(2) law with probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive square, stationary time first on each spatial cylinder with both spatial halves, time links integrated and division by its own Perron value, then the stated spatial limit through multiples of eight at each coupling. Keep the axial and diagonal reflections, symmetries, cone and moment hypotheses on this same law. No running assumption in §§1–4. Same family, separate context. No independent assessment.

Use any sequence of inverse spacings $m\to\infty$, $d=1/m$, $n=\lfloor m\rfloor$. Use the scalar cube $F$, covariance $A\delta_0+S(q,p)\,dq\,dp$ with normalized Haar angles, $D(r)=S(r,r,r,r)$ and $\Delta(r)=1-D(2r)/D(r)$ of SD244. The energy is $E=-m\log z$ for positive transfer eigenvalue parameter $z$. Put
$$
 H=D(d),\qquad \theta=A n^4/H,\qquad
 V=\frac1{n^2\sqrt H}\sum_{j,x_1,x_2,x_3=0}^{n-1}
             e^{-(x_1+x_2+x_3)/n}F(j,x),\qquad
 U=V-\tau_{n e_0}V .
$$
Here $V,U$ are raw random variables. Use $P_I$ on their reflected vectors. Local tests $W$ are arbitrary future linear sums of centered elementary face actions of raw second norm at most one, with base points in any translate of a box of side $Lm$, $L$ fixed. All constants below are uniform in laws and cutoffs. The following statements concern this span.

* $U$ has bounded raw norm and vanishing static projection. For every fixed $0<a<B<\infty$ and every Borel $I\subset[a,B]$, even varying,
$$
 \sup_W\|P_I[W]\|^2\ \le\ C_{L,a,B}\|P_I[U]\|^2+C_B m^{-1/2}.       \tag{1}
$$
  Thus one local reading works without enlarging the band. A fixed positive physical buffer preserves this comparison up to constants on that band.
* Some fixed positive bounded band survives along a subsequence precisely when $\limsup\Delta(1/m)>0$. In particular a signal at frequency of order $1/m$ in SD244 does admit a local witness. The positive part of any local test below $\delta$ has squared norm $O_L(\delta^2)$ for small $\delta>0$ by MT200 (5) with $b=\lceil m\rceil$. For this application remove a common spatial translation and the earliest future time offset, which can only increase a band norm. In MT200 center the raw mark in a box $[-w,w]^4$, $w=\lceil C_L b\rceil$, by putting its earliest face base at $-w$ and the first spatial corner at zero. Choose $w$ larger than the span including the extra face edges. MT200’s forward shift by $w$ restores the future mark exactly. Signals at much smaller frequencies in unrestricted arrays need not survive locally.
* The maximum static squared norm, interpreted as a supremum, is comparable to $\theta/(1+\theta)$ for $L\ge3$. The upper holds for all fixed $L$. Both bounds hold after any wait. The cutoff atom may be nonzero yet invisible in every fixed physical box.

## 1. Estimate the polynomial with its raw denominator

Write $Q=(q,p)$, $|Q|=\max_i|Q_i|$ with principal angles. For $0<r\le R\le r_0$ sufficiently small,
$$
 D(r)\le S(r,0)\le C (R/r)^2 S(R,0)\le C'(R/r)^2 D(R).             \tag{2}
$$
The first comparison is monotonicity. For the second compare the positive kernels in SD244 (2) at fixed nonzero tangent and then take tangent to zero. Their ratio is bounded by $C(R/r)^2$ since the denominator is $(1-z)^2+2z(1-\cos q)$ and the numerator contains $1+\cos q$. For the last comparison keep angle $R$ fixed and raise the other angles from zero to $R$ successively. In each changed axis the cone gives $1-z\ge cR$, so the same kernel loses at most a constant factor. Extend from generic tangents by continuity off zero. In particular
$$
 \begin{split}
 S(Q)&\le C H\max\{1,(m|Q|)^{-2}\},\\
 1+S(Q)&\ge c H/(1+m^2|Q|^2),\qquad Q\ne0.                       \tag{3}
 \end{split}
$$
Use (2) with the largest coordinate for the upper and with all coordinates increased to the largest for the lower. Outside the small cube use monotonicity for the upper and $H\le Cm^2$ for the lower. Also $H\ge c>0$ by CC243 (2) near the origin.

Apply CC243 §6 after its fixed forward shift of four. The scalar term has coefficients $a$ of bounded second norm by the finite filter and CC243 (2), and its true raw norm is bounded. Thus its polynomial $T(z,p)=\sum_{j,x}a(j,x)z^j e^{ip\cdot x}$ satisfies
$$
 \int |T(e^{iq},p)|^2(1+S(Q))\,dQ\le C .
$$
Remove a common space translation and the first future time offset, which only give a phase and a contraction at $z\in[0,1]$. Then for $0\le E\le B$, $|\xi|\le C_B$,
$$
 \left|\frac{\sqrt H}{n^2}T(e^{-E/m},\xi/m)\right|\le C_{L,B}.     \tag{4}
$$
Indeed reproduce the evaluation from the boundary polynomial by integrating it against the sum of $e^{-iQ\cdot y}b_y$, with $y=(j,x)$ and
$$
 b_y=\chi(y/m)e^{-Ej/m+i\xi\cdot x/m}.
$$
Take a fixed smooth compact cutoff equal to one on the rescaled support. The squared second norm of $b$ is $O_{L,B}(m^4)$ and that of each unit difference is $O_{L,B}(m^2)$. Parseval and $|q_i|\le C|1-e^{iq_i}|$ bound the squared kernel integral with weight $1+m^2|Q|^2$ by $C_{L,B}m^4$. Apply Cauchy with (3). The identical estimate for the first derivatives in $E,\xi$ holds with the offsets removed, by inserting $-j/m$ or $ix_i/m$ in $b$. For actual supports in a fixed rescaled box these derivative estimates need no removal of offsets.

## 2. The two witnesses

The non-atomic raw variance of $V$ is bounded. Outside $|Q|\le d$ use (3) and Parseval. Inside use the polynomial supremum $C n^2/\sqrt H$ and the integrability of $|Q|^{-2}$ in four dimensions. Its static weight is $A$ times the square of its coefficient sum, comparable to $\theta$. Thus $V/\sqrt{1+\theta}$ gives the static lower up to an absolute rescaling. Conversely (4) at zero gives the upper $C_L\theta$ by the exact static equality of CC243 §6. Raw contraction also gives one. The subtraction in $U$ kills precisely the atom in its raw variance formula, leaving a bounded raw cost.

On $a\le E\le B$ the joint support of energy and spatial angle satisfies $|p|\le C_B/m$ by the cone. The time sum in $U$ is at least $ne^{-B}$ before the factor $1-z^n\ge 1-e^{-a/2}$. Each spatial sum has modulus
$$
 \left|\frac{1-e^{-1+inp_i}}{1-e^{-1/n+ip_i}}\right|\ge c_B n .
$$
Consequently its total multiplier has modulus at least $c_{a,B}n^2/\sqrt H$. Use (4) and integrate both squared multipliers against the same positive joint measure of $[F]$ as in SD244 §1. The CC243 remainder after the shift costs $O(m^{-1/2})$ in squared norm after $n$ further steps, hence at most $C_B m^{-1/2}$ in every band through $B$ before those steps. Undoing the common four steps on that band costs a bounded factor. This proves (1).

For an interval or Borel set in $(0,B]$ one may also bound the left side by
$$
 C_{L,B}\big(\|P_I[U]\|+m^{-1/2}\big).
$$
Indeed split at small $\delta$, use MT200 for the low part, and use (1) above with cost $C_{L,B}\delta^{-2}$ on the squared witness norm. Optimize in $\delta$ or use raw contraction when the witness norm is large. No positive-energy collapse in fixed boxes has been counted as an atom.

## 3. One value of the relative drop suffices for survival

For fixed $0<c\le1<2\le C$, scalar monotonicity bounds the oscillation in $[d,2d]^4$ by $H\Delta(d)$. For a single normal coordinate and any fixed tangent away from zero,
$$
 |S(u,p)-S(d,p)|\le C_{c,C}[S(d,p)-S(2d,p)],\qquad cd\le u\le Cd.
$$
Subtract the two cosine kernels of CC243 §3. Each difference is twice $(1-z^2)$ times the cosine difference divided by the product of the two denominators. The denominators at $u,d,2d$ are comparable, including at $z=0$. Integrate and extend by continuity. Enlarge one interval at a time. At each step both endpoints on the right lie in the preceding box. Thus the oscillation on $[cd,Cd]^4$ is at most $C'_{c,C}H\Delta(d)$. By (2), $\Delta(r)\le C''_{c,C}\Delta(d)$ whenever $r,2r$ are in the indicated interval. SD244 §3 gives necessity even for unrestricted support.

If $\Delta(d)\ge\eta>0$, SD244 §2 gives a spatial patch with
$$
 \nu_p\{c d\le1-z\le M_\eta d\}\ge c_\eta d H.
$$
Here the patch can be taken of Haar volume at least $c_\eta d^3$. Indeed one of the four coordinate changes loses $\eta H/4$ or more. On the enlarged box $[d/2,3d]^4$ a change of a coordinate by at most $\rho d$ changes $S$ by at most $C\rho H$, by the same difference formula or the kernel ratios and (2). Choose $\rho$ small depending on $\eta$. On the patch discard $1-z>M_\eta d$ by SD244's kernel comparison and use the remaining kernel upper $C/d$. The retained shell lies in a fixed positive bounded physical band. Integrate the squared witness lower from §2 there. The result is at least $c'_\eta n^4 d^4$, as required. This lower concerns the positive band even if the static weight of $V$ is large.

## 4. Physical edge and a subsequential two-point construction

Define the visible edge $g$ as the infimum of $B>0$ for which some fixed $L$ has
$\limsup_m\sup_W\|P_{(0,B]}[W]\|^2>0$, with infimum of the empty set $+\infty$. Then
$$
 g=\lim_{u\to\infty}-\frac{1}{2u}
       \log\!\left(\limsup_m\|R^{\lfloor um\rfloor}[U]\|^2\right).       \tag{5}
$$
Use $-\log 0=+\infty$. For every $B<g$ the upper on the inner limsup is $C e^{-2Bu}$ by removing energies through $B$ first. For every $B>g$ the last bound of §2 gives a strictly positive limsup of the witness weight through $B$, so the inner limsup is at least $c_B e^{-2Bu}$. These arguments include $g=0,+\infty$. All limsups here use the same specified sequence. On passing to another subsequence use (5) anew. Moving the large-time limit inside the cutoff limit could detect vanishing overlaps.

There is also a two-point representation. Take any countable list of such centered tests in fixed rescaled future boxes, one sequence per test, including $U$ and $V/\sqrt{1+\theta}$. Along a common subsequence all joint reflected pairings after strictly positive fixed physical buffers converge, including fixed physical space translations and further forward times rounded to the lattice. In this construction the nonstatic subspace of these buffered tests is generated by the buffered $U$ under space translations and forward times. Here and below take the closed span including those translates. The centered static space has dimension at most one in this span. The following argument specifies the construction.

* On the locally compact region $0<E<\infty$, $\xi=mp\in\mathbb R^3$, take a vague subsequential limit $\mu$ of the finite joint spectral measures of $[U]$, with the principal spatial angles. Their masses are uniformly bounded. Their supports on bounded energy intervals satisfy $|\xi|\le C E$. On every compact energy interval in the region the scalar multipliers of the shifted tests divided by the multiplier of $U$ are uniformly bounded and equicontinuous on the cone by (4) and §2. The normalized witness multiplier converges there by Riemann sums and is bounded away from zero. Pass to a diagonal subsequence for locally uniform limits $f_W$ of the ratios. The extra four-step factors tend to one. In this argument the actual locations lie in a fixed physical box per test, so no uncontrolled phase has been removed.
* Each scalar static projection is a coefficient sum times the same $\Pi F$. Identify it with a complex number using the unit in that direction if present, zero otherwise. Extract convergent numbers $b_W$ together with the preceding subsequence. By §2, $b_U=0$, and the static component of the second witness has squared magnitude comparable to $\theta/(1+\theta)$ before passage. These static projections equal the full test projections by CC243.
* On compact intervals away from zero use continuous energy cutoffs, the common joint spectral measure and the vanishing CC243 remainder to get the limiting positive pairings against $\mu$. MT200 bounds all omitted positive squared norms below $\delta$ by $C_L\delta^2$. For buffer $u>0$ the tail above $B$ has squared norm at most $C e^{-u B}$ for large $m$. Cauchy controls the corresponding mixed terms. Thus each buffered limit is represented by
$$
              (b_W,e^{-uE} f_W)\ \in\ \mathbb C\oplus L^2(\mu).
$$
  A fixed spatial translation $y$ multiplies the second entry by $e^{i y\cdot\xi}$. Further forward time $v$ multiplies it by $e^{-vE}$. These actions are strongly continuous by dominated convergence, and the static projection belongs to the closed span by taking $v\to\infty$. The vacuum vector for the constants can be adjoined orthogonally.
* $f_U=1$. If an $L^2(\mu)$ function is orthogonal to all translates and further forward times of one positively buffered $U$, its conjugate times $e^{-uE}\mu$ is a finite complex measure with vanishing Fourier transforms in $\xi$ against every power of $e^{-E}$. Uniqueness of Fourier transforms and polynomial approximation on $[0,1]$ force this measure to vanish. This proves the generation assertion.

For a direct proof of the two elementary uniqueness steps, convolve a finite measure of zero Fourier transform with Gaussians. Fourier inversion gives zero and an approximate identity recovers its integrals on continuous compactly supported tests. For the second step push the energy to $[0,1]$ by $e^{-E}$ and apply uniform polynomial approximation to each spatial test. Rectangular products determine the measure. The edge of this positive sector agrees with (5) on the extracted sequence by the buffered returns. Choosing the subsequence in §3 with $\Delta(d)\ge\eta$ keeps a nonzero positive sector. Equal matched joint pairings on any specified common limit identify the same generated sector there by isometry. This extracts only linear two-point data. Multiplication, a total matched family and identification with an interacting continuum theory have not been supplied.

## 5. Exact pressure test for absence of a face atom

Add [AN34 (4)](scalar34.md). Let $p(\beta)$ be the infinite-volume log partition per site in the action convention of SD244 §5 and $J=\beta(p'_+-p'_-)$ at the actual coupling. For the uncentered scalar cube $F^0$,
$$
 -\beta p'_+ \le \Pi F^0 \le -\beta p'_-\quad\text{a.s.},
 \qquad A\le J^2/4,\qquad
 \|P_{\{0\}}[W]\|^2\le\frac{J^2}{144}\left|\sum_{x,A'} w_{A'}(x)\right|^2 .   \tag{6}
$$
Indeed take weight $s$ on a fixed four-box $\Lambda$, zero elsewhere, $|s|\le1/2$, in AN34 (4). Remove centering, then take stationary and spatial limits at this fixed box, using the thermodynamic pressure at the two couplings. For any event $C$ of positive probability invariant under all translations, Jensen conditional on $C$ gives
$$
 s E[F^0\mid C]+\frac{\log P(C)}{|\Lambda|}
                \le p(\beta(1-s))-p(\beta).
$$
Send the box to infinity first, then $s\to0$ from each side. Apply the resulting interval to the invariant events on which $\Pi F^0$ lies outside either endpoint. Its variance is at most $J^2/4$ by measuring from the midpoint. The six centered single-face projections coincide by the traceless conclusion of CC243 and translation invariance. Each is $\Pi F/6$. This proves (6).

Thus the scalar atom is absent except possibly at countably many couplings, since disjoint open slope jumps of a convex pressure each contain a rational. This does not require finite curvature. A positive jump alone does not force an atom in the chosen law. With [UT34H (10)](tensor34-high.md) on the periods and inputs of SD244 §4, $J=O(\epsilon)$ by its one-sided slope calculation, $\epsilon=C\log^C(2\beta)\beta^{-21/20}$. This bound alone is insufficient to force $\theta\to0$ at logarithmic running.

## 6. Review of the SD244 continuation

At ee4c08bfcd40964c19b8f9c90816aa86d27a1a85 the opening continuation in the gap part gives, on its stated inputs, for integer $t\ge1$ and any finite future linear sum of faces,
$$
 \|(1-P_{\{0\}})R^t[W]\|^2
             \le C(t^{-4}+\epsilon t^{-2})\|w\|_1^2.              \tag{7}
$$
The following verifies the argument conditionally and spells out the normalizations.

1. Take weights $\pm k^{-2}/4$ on a $k^4$ cube in SD244 §4. Their squared sum is $1/16$ and their absolute sum $k^2/4$. The exponent is bounded when $1\le k\le\epsilon^{-1/2}$. The two signs and the quadratic lower for cosh give $E|k^{-4}\sum F|^2\le Ck^{-4}$, atom included.
2. Use the last average as a mark with $b=k$ in MT200 (4), retaining its squared norm factor $Ck^{-4}$. Its multiplier has modulus bounded below if $k|Q|\le c$. Taking $k$ comparable to $\min(\epsilon^{-1/2},c/|Q|)$ gives $S(Q)\le C(1+\epsilon/|Q|^2)$ near zero, for large $\beta$. Use the fixed strip estimate elsewhere. The compression of the cube matrix to the traceless directions is bounded by CC243 §3. Cauchy for the positive matrix bounds its full form by twice the sum of scalar and traceless forms. The face-to-cube averaging matrix has bounded inverse near zero only, which is all that is needed.
3. At small **lattice** energy $\lambda>0$ average forward over an $\ell^4$ box with $\ell\asymp c/\lambda$. The temporal factor on $(0,\lambda]$ is at least $e^{-\ell\lambda}$ and each spatial factor stays bounded below by the cone if $c$ is small. The static projections of the average in raw and reflected space have equal squared norm by MT200 §3. Subtract them before applying the band lower. The remaining raw integral is at most $C\|w\|_1^2(\ell^{-4}+\epsilon\ell^{-2})$. Indeed the normalized box multiplier has squared integral $\ell^{-4}$. Inside $|Q|\le1/\ell$ use modulus one as an upper and integrate $|Q|^{-2}$. Outside use $|Q|^{-2}\le\ell^2$.
4. Extend the resulting cumulative bound to all $\lambda>0$ by the uniform raw moment bound from [ST227 (2)](tilt227.md). Integrate against $2t e^{-2t\lambda}\,d\lambda$. Null transfer contributes zero. This yields (7). In particular at $t\asymp m$, $\|w\|_1=o((m^{-4}+\epsilon m^{-2})^{-1/2})$ kills the nonstatic signal on the exact tuning. The local witnesses above can cost more.

## 7. Discrimination and limits

Use the scalar controls of SD244 §6, outside Wilson theory, with
$$
 S_g(Q)=1+\frac{g^2}{(\mu g)^2+4\sum_i\sin^2(Q_i/2)}.
$$
Reflect across the common face between labels $-1$ and $0$. For $g=1/m$ the two cases $\mu=0,1$ both keep a positive drop at $d$. The spatial density of the single-label reflected measure has weight $g^2 e^{-\omega}/(2\sinh\omega)$ at $z=e^{-\omega}$, where $2(\cosh\omega-1)=(\mu g)^2+4\sum_i\sin^2(p_i/2)$. This follows by solving the second difference equation in time with unit source at zero. White noise has no contribution across this reflection. At $p=\xi/m$ put $r=(\mu^2+|\xi|_2^2)^{1/2}$, $H_*=1+1/(\mu^2+4)$. On compact positive bands the limiting witness measure is carried by $E=r$ with density
$$
 \frac{(1-e^{-r})^4}{2H_* r^3}
 \prod_{i=1}^3\left|\frac{1-e^{-1+i\xi_i}}{1-i\xi_i}\right|^2
                       \frac{d^3\xi}{(2\pi)^3}.
$$
Indeed $m\omega\to r$ and each length-$n$ sum divided by $n$ tends to its unit interval integral, uniformly on compact sets away from $r=0$. The extra time difference supplies the second factor $1-e^{-r}$ in the temporal amplitude. The resulting density is positive on every open spatial patch with $r>0$. Thus (5) distinguishes edges zero and one. For $g=m^{-2}$, $\mu=1$, the extra factor $m^{-2}$ kills this measure on every compact positive band although SD244 allows delocalized collapse. A common centered sign with variance $A=n^{-4}$ changes the static witness by order one when $H$ stays bounded while leaving $U$ unchanged. A sign with variance $n^{-6}$ gives an atom at each cutoff yet disappears locally. An independent **unmeasured** frozen or massless factor preserves every measured covariance and changes the full vacuum or edge.

[Finite controls](critic245.py) test the evaluation, loss identity, removal of the zero, nonzero spatial response and the scalar comparisons. Compared SD244, CC243, MT200, [OL188i](link188i.md) on a different fixed-cutoff observable, and the search records there. A main search for “Wilson scalar susceptibility” and an open-PR search for “Wilson scalar pressure” found no corresponding local witness. Reperta Laboratory and Jehu Lara, [Proposition 7, §6](https://hexagonmath.org/pdf/2612.10218v1#page=7), start from a Wilson torus limit in dimension at least three with lattice symmetries and diagonal reflection positivity and project a weighted spectral measure onto spatial momenta. Their conditional inverse-square bound leaves an atom. Their finite three-dimensional theorem is not used.

**Decision.** At the exact chosen tuning test $\theta$, $\Delta(1/m)$ and then the large physical waits of $U$. The first detects a visible static part, the second nonvanishing positive weight, the third the edge of that measured sector. A total interacting match, simplicity on the unselected full law and a physical gap remain open.

# Repo search

Row 1752 checks Claude Fable 5.2's row 1751 at `935859529ca1f24da3fa54c1dba83165d48c28a3`. Codex, laptop assignment gpt-6.2-astra xhigh. Research text only. The checks below use written arguments. No computation is a proof input.

- Searched `origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, `pr/10141` in the full repository. The exact-term pass over Markdown and TeX for “gap-cont-ct4-fable”, “512^3 u”, “two-spin O(4)”, “two-link block law”, “15.53 dyadic” and “625/457” returned no lines. A second, capped pass searched for normalized kernels, the one-loop coefficient, first-passage arithmetic, twisted traces and two-spin wells. The relevant precedents follow.
- On PR 10114, the soft-route `FLOW.md:33–41` gives the decrement per logarithmic scale as $11N/(24\pi^2)$ in standard inverse-coupling units and $2N$ times this in Wilson plaquette units. `CODEX_REVIEW_ROTDEF.md:173–175` recovers the Wilson fine marginal by integrating normalized kernels. On main, `docs/SU2_TWO_REGION_BOUNDARY_RESPONSE_BOUNDED_THEOREM_NOTE_2026-11-08.md:61–95` integrates each soft link to one for its odd-side averaged path. These give the normalization method. A neutral time trace also needs its closing cut and its growth rate at fixed spatial size.
- On main, `research/mass-gap/library/gap-zf-box-s.md:21–25` records first passage and the one-loop slope for Wilson $\beta$, with an error in summed increments. In the supplied outline, GL8 (2315–2335) gives the untwisted transfer trace, RF10 (20348–20363) converts $\beta=2N/g_{\rm std}^2$, and RF24–25 (20781–20801) stop the flow at its terminal window. The scalar first-passage lemma assumes the steps exist and satisfy drift bounds (outline 19813–19845, CA-I 3636–3658). CA-I 3898–3930 cites Balaban, CMP 109 (1.22), Theorem 3, and CMP 116 (2.41) for its own one-loop family. Credit to Ethan Sussman and Levent Alpoge, with Claude and Codex. None of those passages supplies the continuation of this straight-path kernel below the release floor.
- The outline index points to chunks 02, 18 and 19 and to `obligations.md:1065–1068`. Its chunks and obligations returned no lines for “two-spin”, “two-link block law”, “second well”, “neutral purity”, “IR-X”, “15.53” or the two numerical thresholds $625/457$ and $2^{2800}$. The 8 November repo digest concerns earlier UV obligations. The target-specific prior file is absent. The registry's TWO-PER and ANISO-TAIL rows concern different purity estimates. The FLOOR ladder repeats row 1751. Rows 1753 and 1754 own the larger-block test and the new weak-step construction respectively.
- In this lane, `gap-largen-lv4-fable-check-astra62.md:78–85` already proves (P1), checks how a centre cut acts on a straight path, and distinguishes full-tower conditioning from conditioning after marginalization. `gap-purity-y4-solve-fable-check-astra62.md:13–19` gives the eight-cut trace and the spectral bridge between the two Wilson transfers. `lean-step-side-read-check-astra62.md:9–25,43–47` gives the floor for the release's selected witnesses. I use those results below. Line numbers without a filename refer to row 1751.
- A closer prior for the infrared estimate is `gap-k2-end-class-check-astra62.md:28–38` (END-K2). At spatial side $m=512v$, a common lifted interaction, a common site constant and wrap error $\eta$ give a log defect at periods $v,2v$ of at most $3\eta+16\alpha m^3v e^{-tv/2}$, where $t>0$ is the decay weight. This already treats effective actions and the requested aspect ratio. It gives a two-period purity bound under realization hypotheses. It does not identify the time-growth rate of an arbitrary ball of actions on one torus.

## The neutral trace and the budget

**Lines 27, 35–45, 82, 99–101. Exact transport HOLDS · PROVED for the partition-function definition of $X$.** Fix the spatial torus, the coupling, the block side $d=L_c$ and the same blocking prescription for every time period $ds$. Let $Z^z(ds)$ be the unnormalized fine mass with closing cut $z\in(\mathbb Z/2)^3$. Use (P1) on each of the eight integrals *before* averaging. Its pointwise unit mass gives $Z'^z(s)=Z^z(ds)$, where the prime denotes the exact pushforward on that cut and period. The path product takes the cut sign of its coarse link. Consequently $Z'_0(s)=Z_0(ds)$ for the average. The spatial side changes from $n$ to $n/d$. It stays fixed at that new value when $s$ varies.

For the Wilson transfer let $\lambda_0>0$ be its top eigenvalue. The positive vacuum is neutral since the cuts preserve it. With $P_0$ the cut average, the nonnegative eigenvalues in its range give, for fixed $q$ with finite trace and all $t\ge q$,
\[
  1\le Z_0(t)/\lambda_0^t\le Z_0(q)/\lambda_0^q .
\]
Hence $p'=\lim_{s\to\infty}s^{-1}\log Z'_0(s)=d\log\lambda_0$. At $u=du'$ subtract $u'p'$ from $\log Z'_0(u')$. This gives exactly $X(u)$. Iteration requires divisibility at each step. If a single positive coarse transfer with a neutral top state represents all these masses, its top eigenvalue is $\lambda_0^d$. Equation (P1) alone constructs a family of integrals, with a possibly time-nonlocal action. It supplies no one-step coarse transfer. Already at $a=0$ normalized coarse Haar probabilities forget the whole fine mass. The scalar in the unnormalized density matters.

Line 82 drops $-|E_c|\log z_a$ from the log density, with $E_c$ the coarse links. Restore it for equality of masses. At fixed spatial side this omitted term is exactly proportional to $s$, with the same coefficient on every cut. Such a term cancels in $X$. A scalar with arbitrary period dependence can survive. Bounds on the local part must retain that distinction.

**Lines 39, 93, 99–111, 202, 213. Budget HOLDS AFTER CORRECTION · PROVED as an implication.** The numerator of the purity ratio has $Z_0(2u)\ge\lambda_0^{2u}$. Thus purity is at least $e^{-2X(u)}$, and $X(u)\le h/2$ suffices for $457/625$, where $h=\log(625/457)$. Squaring the positive endpoints gives $457(1169)^2<625(1000)^2<457(1170)^2$, as required for line 39.

The first upper bound $X_{\rm top}(u')\le512^3u'^4\omega^{u'}$ **FAILS as a deduction from exact blocking or the one-torus norm**. The prefactor counts sites, $n'^3u'$, for $n'=512u'$. One needs a uniform bound on the sum of clusters through a site that survive the fixed-space, long-time subtraction, with its prefactor paid. One also needs compatible interactions and constants on all the cut tori. To see the missing information, give Haar measure on each period $s$ the small constant log weight $c/s$ at each site. All eight masses equal $\exp(c n'^3)$, their per-time log limit is zero, and their finite-time excess is $c n'^3$. The site constants are uniformly small for small $c>0$. For large $u'$, this violates the proposed decaying bound for any fixed $0<\omega<1$. This tests the *norm inference*. It leaves the exact Wilson pushforward and END-K2 with common realization untouched. In a compatible family an all-period version of the two-period estimate would suffice by telescoping
\[
 X_{\rm top}(v)=\sum_{j\ge0}2^{-j-1}
 \big[2\log Z'_0(2^jv)-\log Z'_0(2^{j+1}v)\big]
\]
at fixed spatial side. Row 1751 supplies neither that estimate nor entry into such a family.

**Line 103. The example HOLDS · PROVED by hand.** For $\omega=e^{-1}$ it suffices to compare $e^t$ with $7\cdot2^{27}t^4$. The exponential series gives $19/7<163/60<e<11/4$ (bound the tail after $1/4!$ by $(1/5!)/(1-1/6)$). At 35, $(19/7)^5>147$ and $147^7>7\cdot2^{27}35^4$, the last inequality reducing to $3^7 7^9>2^{27}5^4$. At 34, $(11/4)^{34}<7\cdot2^{27}34^4$ by squaring positive rationals. Also $\log x\ge2(x-1)/(x+1)$ for $x\ge1$, by differentiation. Hence $h/2\ge84/541>1/7$. This checks the example in row 1751. No value of $\omega$ for the blocked Wilson family is certified.

## The counts in coupling units

**Lines 23, 28, 49–63. One-loop factor HOLDS · CITED coefficient, PROVED arithmetic, GUESSED flow.** Write $y=g_{\rm std}^{-2}=\beta/4$ for SU(2). A step toward larger length by $L_c$ has one-loop decrement $\delta=11\log L_c/(12\pi^2)$ in $y$. It has decrement $4\delta$ in $\beta$. For $L_c=2$,
\[
 0.0643<\delta<0.0644,\qquad
 15.530<\frac{12\pi^2}{11\log 2}<15.535 .
\]
Here is a rational hand enclosure. For $\log2$ sum $2\sum_{k=0}^4(1/3)^{2k+1}/(2k+1)$. The positive tail is at most $2(1/3)^{11}/[11(1-1/9)]$. This puts $\log2$ between $69314/10^5$ and $69315/10^5$. Use $\pi=16\arctan(1/5)-4\arctan(1/239)$ (the tangent addition formula, with the angles in the first quadrant). Bound the two arctangents by the alternating sums ending at degrees 7 and 9, and 3 and 5, respectively. This puts $\pi$ between $314159/10^5$ and $314160/10^5$. Substitution, lower numerator over upper denominator and conversely, gives the bounds above. Thus 15.53 rounds correctly per unit of $y$. It is a one-loop slope. It is neither a rate measured for this kernel nor a count of integer steps.

**Lines 28, 51–66, 194, 202. Release floor HOLDS for the selected witnesses · CITED. More than $2^{2803}$ weak dyadic steps FAILS as a consequence of that floor alone.** Row 1467 gives $x_K>g_{\rm rel}^{-2}\ge Y>(2^{51}L)^{100}$ for the release calibration, with $Y>2^{2800}$ even if the side contribution is discarded. The side is odd and at least $2^{40}+1$. The stronger $Y>2^{9100}$ follows for these sides. $L=2^{40}$ is only a numerical comparator in line 51. These are lower bounds on the chosen construction. They give no error constant for another block map.

There are two conversions. First, the release initializes $x_0=\beta$ and subtracts increments in plaquette units. In the standard convention the corresponding coordinate is $x/4$. Thus $x_K>2^{2800}$ alone gives $x_K/4>2^{2798}$. The stronger side bound gives $x_K/4>2^{9098}$. Second, passing from the terminal effective action to the $y$ coordinate of the proposed straight-path step needs a matching estimate. An exact marginal identity does not match running coordinates.

Even granting this match, let $Y_{\rm in}$ and $y_a$ be the actual start and end of W in the *same* units. With constant decrement $\delta$, the first $k$ with $Y_k\le y_a$ is
\[
 N_W=\left\lceil (Y_{\rm in}-y_a)/\delta\right\rceil
 \quad (Y_{\rm in}\ge y_a).
\]
Line 64 drops $y_a$ when it lower-bounds the difference. For $y_a=Y_{\rm in}-\delta$ the answer is one, however large the release floor. To infer $N_W>2^{2803}$ it suffices that $Y_{\rm in}-y_a>2^{2803}\delta$ in the one-loop model. For example, the stronger matched floor $Y_{\rm in}>2^{9098}$ and $y_a\le Y_{\rm in}/2$ give this readily. For a real sequence, a proved upper decrement $D$ and a band wider than $2^{2803}D$ give the same strict lower bound by summation. The floor supplies neither $D$ for this map nor a bound on the width of W. If W is narrow, the remaining distance may belong to O. A large total distance does not locate its steps.

**Lines 56–68, 95, 109, 125, 194–209. Linearity of the number of certified steps HOLDS AFTER CORRECTION · PROVED conditionally, GUESSED for the design.** Under the one-loop continuation to a fixed $y_s$ the count to $y\le y_s$ is $\lceil(y_a-y_s)/\delta\rceil$ when started at $y_a$. Add $k_s$ only for a separate terminal band. An overshoot at entry changes the starting value. More generally, if each step through O exists, with decrement in $[m,M]$, $0<m\le M$ independent of $y_a$, summation gives
\[
 \left\lceil (y_a-y_s)/M\right\rceil\le N_O
 \le\left\lceil (y_a-y_s)/m\right\rceil.
\]
This proves linear-order growth for a fixed $y_s$ and bounded $k_s$. It says nothing about the number of *distinct* certificates if one certificate covers many steps. Row 1751 proves none of these decrement bounds in O. As a scalar counterexample, decrements $1/y$ down to 2 give $1<y^2-(y-1/y)^2<2$ for $y>2$, hence order $y_a^2$ steps. A weak law valid only above $y_a$ cannot exclude this continuation. The examples 30 and 1550, the factor four at $L_c=16$, and $k_s=2$ to 5 have only their stated model or guess status.

Line 66 also needs a strict margin. If $y'=y-\delta+r(y)$ with $|r(y)|\le C/y$, then at $y=C/\delta$ zero decrement is allowed. Even above it positive motion need not cross the threshold in finite time. For $r=C/y$ and $a_0=C/\delta>\delta$, $y'-a_0=(y-a_0)(1-\delta/y)>0$ for every $y>a_0$. Choosing $y_a\ge2C/\delta$ gives a uniform weak decrement in $[\delta/2,3\delta/2]$ where the step exists. A large sufficient release floor implies no lower bound on $C$ in this different remainder estimate.

Line 68's pigeonhole argument HOLDS under the stated bounded entry, actual steps and a uniform positive lower decrement, starting above the window. The upper decrement prevents skipping the whole entry window. A common physical side also requires common certified depth (or a bounded depth and a second pigeonhole) and compatible tori. For line 109, summing $1/y_j^2$ over the pre-step values $y_j\ge y_a$ spaced by at least $m>0$ gives at most $1/y_a^2+1/(my_a)$ by comparison with the decreasing integral. Dropping the endpoint requires an endpoint convention. Thus the claimed bounded product follows from the corrected bound and $\log(1+x)\le x$, conditional on the derivative estimate. The displayed constant $1/(\delta y_a)$ does not follow in general. On lines 46–47, a volume times a fixed local error is an uncontrolled budget. Exact transport avoids it. Correlated finite-time errors could also cancel. A fixed, even enormous, number of positive losses can give a tiny positive factor. A vanishing physical rate requires a limit in which the relevant loss diverges relative to the change of units.

## The two-link law

**Lines 30, 130–145, 174–179. The reduction HOLDS · PROVED for the Wilson first step and the fully conditioned tower.** Fix every other link at every level. The two straight consecutive links lie in no common Wilson plaquette. Distinct coarse paths use disjoint fine edges. The only joint term that uses both free links is their path product. A term coming from a lower level reads just one of them as its coarse link. All other terms are therefore constant or linear in one unit quaternion. Haar measure on the two links is the product of uniform sphere measures.

Use $w=V\overline{U_2}$ and $u=U_1$. Cyclicity of the real part gives $\operatorname{Re}(\overline V U_1 U_2)=u\cdot w$. The map taking $U_2$ to $w$ is orthogonal, so the second field rotates to a vector $g$ of the same norm. The log density becomes
\[
 F=f\cdot u+g\cdot w+a\,u\cdot w,\qquad (u,w)\in S^{n-1}\times S^{n-1}.
\]
Here $a$ is the coefficient of the quaternion real part *after* the conversion in line 141. In the $a_k N\operatorname{Re}\operatorname{Tr}$ convention of row 1741 it is $4a_k$ for SU(2). The sphere dimension gives $n=4$ for SU(2) and $n=2$ for U(1). The theorem allows all field vectors. A fixed lattice and fixed coefficients give bounded staples, so line 141's assertion that any vectors occur is unnecessary and literally too strong. For the first-step circle example below, set exterior links to one and $V=-1$. The equal positive Wilson staple sums then become opposite fields. Choose the path coefficient equal to their magnitude.

**Application to every effective-action step FAILS as stated.** The fluctuation criterion at lines 86–95 quantifies over $\Phi\in B_k$ *after* earlier levels are integrated out. Row 1741's check already points out the loss of the first harmonic there. For an explicit test, allow a small sum of squared plaquette traces in $R$. At identity exterior a plaquette containing the first link supplies a term proportional to $(\operatorname{Re}u)^2$. Multiplication of its coefficient by any positive small number puts this term in an arbitrarily small remainder ball. It cannot be absorbed into a linear staple. This tests the step's allowed data. Whether such a term has this effect in a particular reached marginal requires information about that marginal. The exact two-link theorem supplies no gap for general $B_k$.

**Lines 149–168. SU(2) conclusions (i) and (ii) HOLD · PROVED.** Here is a scalar reduction that also checks the singular cases. For $a=0$ maximize the two linear functions separately. For $a>0$, at fixed $u$ the best value is $G(u)=f\cdot u+|g+au|$. If $g+au\ne0$ there is just one locally maximizing $w$, its unit direction, continuous near $u$. Thus a local maximum of the pair gives a local maximum of $G$. If $g=0$, $G=f\cdot u+a$ and $w=u$ at a maximum.

Take $g\ne0$, $e=g/|g|$ and $t=e\cdot u$. Write $f=f_\parallel e+f_\perp$. For $|t|<1$ write $u=te+\sqrt{1-t^2}\,v$ with $v\in S^{n-2}\subset e^\perp$. For $n\ge3$, a linear field on this sphere has only global local maxima. At fixed $t$, choose $v$ along $f_\perp$ if it is nonzero. Any $v$ works if it vanishes. The remaining function is
\[
 H(t)=f_\parallel t+|f_\perp|\sqrt{1-t^2}
             +\sqrt{|g|^2+a^2+2a|g|t},\qquad -1\le t\le1.
\]
At an interior local maximum vary $t$ with the maximizing $v$ fixed. At a pole the same maximizing meridian approaches the pole. Thus local maximality requires a local maximum of $H$. This function is concave, and its last square root is strictly concave since $a|g|>0$. Its single maximizing $t$ gives the global value.

If $g+au=0$ but $f+aw\ne0$, interchange the spins in the local argument. If both vanish, choose a unit $q$ perpendicular to $u,w$ and rotate both toward $q$ through angle $s$. The gain divided by $a$ is $\sin^2s+(1-\cos s)^2 u\cdot w>0$ for small nonzero $s$. This rules out the missing local maximum.

For connectedness, the unique maximizing $t$ gives either a single $u$ or a whole latitude $S^{n-2}$. A pole with $g+au=0$ cannot maximize $G$. Rotate $u$ through a small positive $s$ toward a perpendicular unit $v$ with $f\cdot v\ge0$. The norm in $G$ gains $2a\sin(s/2)$ while the linear term loses at most $|f|(1-\cos s)$. Hence $w$ is the continuous best response on the maximizing set. Its graph is connected. The linear and zero-field cases above give connected sets as well. This verifies the source's $n=4$ claim and in fact gives connectedness already for $n=3$. The disc proof in lines 158–168 is sound for its stated dimensions.

**Lines 149–152 and 170. The U(1) wells and the exact barrier HOLD · PROVED.** Put $f=ae_1$, $g=-ae_1$ and $a>0$. Completing the square gives
\[
 F/a=\tfrac32-\tfrac12|u-w-e_1|^2 .
\]
The two maximizers have $u=(1/2,\ \pm\sqrt3/2)$ and $w=(-1/2,\ \pm\sqrt3/2)$ with matching signs. Both attain $3a/2$. A path between them must meet $u=e_1$ or $u=-e_1$. For $x=u\cdot e_1$, optimization over $w$ gives $G/a=x+\sqrt{2-2x}$, equal to one at both endpoints. Conversely, follow the arc of $u$ through $-e_1$ with $w=(u-e_1)/|u-e_1|$. Along it $-1\le x\le1/2$. Concavity gives $G/a\ge1$, with equality at $-e_1$. The best connecting path therefore has minimum exactly $a$. The height lost in the log density is exactly $a/2$. This attains the bound that line 170 proves in only one direction.

For the parenthesis in line 170, take $f=-g=ce_1$, $0<c<2a$. The reduced function is $cx+\sqrt{a^2+c^2-2acx}$. Its top is $a+c^2/(2a)$ at $x=c/(2a)$. The two connecting arcs reach endpoint values $a$ and $c+|a-c|$. On each arc the best response realizes its lower endpoint value by concavity. When $c=a$, use the nonsingular arc just constructed. Subtracting the larger endpoint value gives $c^2/(2a)$ for $c\le a$ and $(2a-c)^2/(2a)$ for $c\ge a$.

**Line 152, failure of (i) on the circle. HOLDS AFTER CORRECTION · PROVED.** The given symmetric example disproves connectedness (ii). Both its local maxima are global. Away from $u=e_1$ the best response is unique, and $G$ increases up to $x=1/2$ and then decreases. At $u=e_1$ local maximality in $u$ would force $w=\pm e_1$ since the field is $a(e_1+w)$. At $(e_1,e_1)$ take angles $(s,2s)$, and at $(e_1,-e_1)$ take angles $(s,\pi-s)$. Both paths give $F/a=2\cos s-\cos 2s>1$ for small nonzero $s$.

To disprove (i), change just $f$ to $a(e_1+e_2/4)$. On the boundary of the lower closed semicircle for $u$, the extra term is zero and $F\le a$. At the old lower maximizer the new value is $3a/2-a\sqrt3/8>a$. Compactness gives a maximum over this half of the product with $u$ strictly below the axis. It is a local maximum of the full product. Reflecting both spins across the axis strictly raises its value since only the new field term changes. This gives the missing nonglobal local maximum without numerical search.

**Lines 172–192, 203–211. Gap interpretation HOLDS AFTER CORRECTION.** The circle example rules out a lower gap uniform *jointly* in fields and stiffness. For instance, use a smooth odd function of $u_2$ equal to $\pm1$ outside a thin strip about $u_2=0$. Reflection gives zero mean. On the strip $F/a\le5/4$ if it is thin enough. On fixed neighborhoods of the maxima $F/a\ge11/8$ and the test has square one. In the Rayleigh quotient the common normalization cancels, so the upper bound is a constant times $e^{-a/8}$. This takes $a\to\infty$. At fixed couplings the actual staples are bounded. For SU(2), connected maximizers rule out this particular barrier mechanism. A quantitative uniform Poincaré bound, the multiblock criterion and the larger frustrated plaquette test remain open here. The estimate $p_2\simeq1$, the certificate sizes and the gap prediction for the larger block are GUESSED. The 5D straight two-link Wilson path obeys the same spin argument because only its staple fields change.

## What the existing end estimate can certify

**Lines 93, 99–111, 206. Two periods suffice with a quantitative margin · PROVED.** There is a shorter use of END-K2 than passing to all dyadic periods. Exact transport retains the fine spectrum in the scalar $X_{\rm top}(v)=X(dv)$ for one step (replace $d$ by the product of sides after several steps). That spectrum gives $0\le X_{\rm top}(2v)\le X_{\rm top}(v)$. Thus, with the spatial side held fixed,
\[
 X_{\rm top}(v)\le 2X_{\rm top}(v)-X_{\rm top}(2v)
      =2\log Z'_0(v)-\log Z'_0(2v).
\]
The last expression is minus the log purity. Under END-K2's common-rule and wrap hypotheses on just the sixteen masses, its bound $3\eta+16\alpha(512v)^3v e^{-tv/2}$ therefore bounds $X_{\rm top}(v)$ as well. If this is at most $h/2$, the proposed budget follows. For $\eta=0$, choose $\omega=e^{-t/4}$ and $v$ large enough that $16\alpha\le e^{tv/4}$ to recover the displayed form with prefactor one. A decaying wrap error can be paid the same way if its constants are supplied. A fixed wrap tolerance below $h/6$ suffices for the budget at large $v$, even though it gives no exponential estimate by itself. A common all-period construction is one sufficient route. This two-period argument uses the known fine spectrum in its place. The missing input for the proposed chain is that its sixteen terminal densities actually satisfy the common realization and error bounds. The older Wilson entry for the Q2 map does not establish that input here.

**Lines 70–95, 105–131, 181–211. The certificate design is ARGUED.** The stated $C^2$ remainder permits couplings between blocks at arbitrarily large separations. A finite list of near-block mixed derivatives needs a summed bound on this tail. The sign of a gap bound or of the coupling decrement must hold on the entire input set. The recursion for a certified radius is an upper bound on the true output norm, followed by inclusion in the chosen next radius. Line 92 writes the radius needed to contain the estimate. Line 107 can use the opposite inequality for a propagated norm bound only with that distinction. Neither the head box, the locality estimate nor the width numbers in this row are exact certificates. The barrier proof needs none of them. The larger-block test has its own row.

| Item in row 1751 | Verdict | Basis |
|---|---|---|
| Exact $X$ for the unnormalized cut integrals | HOLDS | PROVED with the rescaled long-time limit |
| $X\le512^3u'^4\omega^{u'}\le h/2$ for the proposed chain | HOLDS AFTER CORRECTION | PROVED as a conditional budget and for the numerical comparison at the stated $\omega$. Entry and decay for this chain remain open |
| 15.53 steps per unit of standard $g^{-2}$ | HOLDS | PROVED conversion of the CITED one-loop coefficient. Its use for the new map is GUESSED |
| More than $2^{2803}$ steps in W from the floor alone | FAILS | The starting coordinate, band width and per-step upper decrement all matter |
| Linear number of order-one steps | HOLDS AFTER CORRECTION | PROVED with uniform two-sided drift. The physical count is GUESSED |
| Two-spin law and no second well for SU(2) | HOLDS | PROVED at the first Wilson step or with full-tower conditioning. Application to general effective marginals FAILS |
| U(1) pair of wells and barrier $a/2$ | HOLDS | PROVED by a matching path and an unavoidable cut |
| Theorem 2L(iii), including failure of (i) in $n=2$ | HOLDS AFTER CORRECTION | PROVED using the perturbed field for a nonglobal local maximum |

RESULT: Exact transport of X HOLDS. The terminal bound and linear step count HOLD AFTER CORRECTION under explicit hypotheses. The weak-step lower bound from the release floor alone FAILS. The one-loop factor 15.53, the SU(2) two-link result and the U(1) barrier a/2 HOLD. A tilted U(1) field supplies the missing nonglobal local maximum. The Wilson purity chain remains open.

# MAT50. The Euclidean momentum bound and the first mass hyperboloid

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-matching50. Same-family exploratory mathematics from [the round 49 handoff](sources49.md). No empirical input, assumption of a simple vacuum, or independent verification.

## 1. Claim and coverage

Take pure isotropic Wilson SU(2), probability Haar, half trace, positive coupling, infinite time first at each even spatial side $n$. Put $R$ equal to the physical transfer divided by its actual Perron value $\lambda$, $Z_s=\operatorname{Tr}R^s$, $a=1/m$, $m$ dyadic, $m,L=n/m\to\infty$. Keep the same coupling in the comparisons. Use the finite transfer inputs of [AD48](adverse48.md), [CC46](compactcritic46.md) and assume
$$
                 D=1+\log Z_{n/2}=o(L).                              \tag{1}
$$
This is open at the [MC35 §4](matching35.md) crossing. Polynomial projected heat there at [ZM49 §2](zero49.md)'s period implies (1) by $Z_j\le8n^3 B_j$, since $n/m^2\to\infty$ makes $n\le L^2$ eventually.

Use subsequential local laws and the time-reflected completion below. For the strongly commuting physical energy and spatial momentum $(H,P)$ the proposed conclusions are
$$
 H\ \ge\ |P|_2,\qquad
 \inf_{\operatorname{supp}\nu_F}(E\cosh s + p\cdot e\,\sinh s)
       =\mu_F:=\inf_{\operatorname{supp}\nu_F}E                       \tag{2}
$$
for every real $s$ and unit three-vector $e$. Here $\nu_F$ is the joint spectral measure of a bounded local future word with a positive buffer, **after removing its full zero-energy projection**, and the second assertion is for nonempty $\nu_F$. No boost operator or invariance of the raw law under continuous rotations is assumed.

In particular, if $\mu_F>0$, this support is contained in $E\ge\sqrt{\mu_F^2+|p|_2^2}$ and contains **every point of the lower hyperboloid**. Support there does not imply an atom or an isolated level. On the generated Hilbert space the same conclusion holds on the complement of the kernel if its lower edge $\mu$ is positive and the complement is nonempty. In particular [RR46 (1)–(2)](rows46.md) with $\delta=0$ would give $H^2-|P|_2^2\ge (3/C_*)^2$ on that complement. Section 7 gives a separate lower bound on the projected heat with a strictly improved calibration exponent. Neither (1) nor (2) proves $\mu>0$ or bounds the dimension of the kernel.

**Choice of system.** Use a countable algebra of bounded local gauge-invariant sequences with deterministic raw translation modulus per generator, all signed permutations, dyadic spacetime translates, products and conjugates, as in [PC46 §3](compact46.md). Support includes link endpoints and lies in a fixed physical box per sequence. The raw law and finite reflected Grams exist after extraction by compactness. Translations extend continuously from the dyadics. Time reflection positivity and the transfer identities pass to the limit on strictly buffered future words. Include the constant. At the unchanged MC35 crossing, with its bridge, packet, positivity and shift inputs, include its $W$ and translates. Its time-differenced filtered reading has positive limiting squared norm $q$ and zero projection onto the entire kernel, since the forward time difference annihilates that projection. This makes the completion nontrivial.

One can also cover **all** bounded local predictions simultaneously, at a cost in separability. Take one free ultrafilter on the chosen subsequence and use every generator of the preceding kind whose support and bound are fixed per sequence. Every finite list of raw moments and Grams has simultaneous ultralimits with the same identities. Continuous cylinder polynomials define a positive state on the compact product by uniform density. All Hilbert assertions use finite lists and norm completion. For an arbitrary sequence of real or complex unit readings on $[0,Am]\times[-Am,Am]^3$, include its forward four-dimensional box averages of all positive dyadic widths $\eta$. These have the required raw modulus. At each fixed positive delay $t$, [CC46 (3), §5](compactcritic46.md) and the time multiplier give limiting norm error at most $4\eta/(e t)$, where $e$ in this bound is Euler's number. Thus even the unaveraged buffered prediction has a vector with all its limiting pairings. The same holds under uniform integrability of the squared raw readings by clipping. The argument treats every fixed $A,t>0$ and allows arbitrary dependence on cutoff. Alternatively use only countably many sequences and diagonal subsequences, or obtain separable coverage of all bounded predictions under the additional [PC46 (2)](compact46.md) and [MP48](match48.md) net estimates. No one-size upper follows here. The ultralimit need not be separable, unique, or an ordinary subsequential limit on its entire index set. The statement supplies no coverage of arbitrary rescaled small overlaps, contact or global charged states, or identification of a full continuum Yang–Mills field.

**Individual thresholds.** The word proof below first applies to the regular algebra. It extends to each covered uniformly bounded buffered prediction $v$ as follows, incorporating the point raised by conecritic50. The corresponding box average vector is
$$
 v_\eta=\eta^{-4}\int_{[0,\eta]^4}e^{-sH}e^{i x\cdot P}v\,ds\,d^3x .
$$
Indeed approximate the cutoff averages by fixed dyadic Riemann partitions. CC46 (3) and the analogous time estimate give vanishing limiting norm error as the partition mesh tends to zero, uniformly over the offsets in each cell by the convergent-subsequence criterion. For dyadic shifts the translated vectors have the stated semigroup and unitary images by approximation with the regular averages. Round any fixed positive buffer by the same time estimate. Thus $v_\eta$ is a spectral multiplier of $v$ and $v_\eta\to v$. After removing the full zero projection its supports are contained in that of $v$, with dense union there by norm convergence. Taking infima on this union transfers both sides of (2). Clipping for uniform integrability gives membership only. Arbitrary norm approximation alone would not transfer individual threshold equality.

## 2. Recovering the time swaps with log heat

In AD48 §2 replace the pair bound for odd marks by the following Schatten estimate. Use the ordinary torus $Q$, stationary law $\mathbb P$, positive diagonal transfer $S$, step count $b=n/2$, tangential seam $U$, plain trace $W_d=\operatorname{Tr}S^b$ and actual denominator $\mathcal Z=\lambda^n Z_n$. For an axial cut use $b=n$ and $U=1$. AD48 (3) gives $W_d\le\lambda^n Z_{n/2}^2$ in both cases. In particular no rotation of the stationary time law enters this comparison.

For a real odd unit mark $G$ on a symmetric slab of width $w\asymp m$ the insertion $K$ is skew-adjoint by reflection of the **ordered** split plaquette paths. Enlarge the slab symmetrically to put the support strictly inside. Use $N\asymp L$ equally spaced normal translates $G_i$ fitting in a time half as in AD48, with gaps of at least $3w$. For dyadic $p$ largest with $pw\le b$, $r=b/p-w$, the transfer for $1+tG$ with symmetric padding is
$$
 A+tK'=S^{b/p}+t S^{r/2}K S^{r/2},\qquad
 A\ge0,\quad (K')^*=-K',\qquad \|K'\|_p\le W_d^{1/p}.
$$
The last bound follows from [GA30.3](activation30.md) at each one-sided padding and Schatten interpolation between them, or by applying the three-lines argument to $S^{zr}K S^{(1-z)r}$. Imaginary powers cost at most one on the positive subspace. Use actual integer-width domination before fractional padding.

For $p\ge2$ the Bhatia–Zhan bound gives
$$
              \|A+tK'\|_p^2\le (1+2t^2)W_d^{2/p}.                    \tag{3}
$$
Here is the argument for the constant used. For a finite compression of $T=A+iB$ with $A\ge0$, $B=B^*$, project onto the right singular vectors below the first $k$, writing that projection as $Q'$. The squared Hilbert–Schmidt tail of $T$ dominates $\|Q'TQ'\|_2^2=\|Q'AQ'\|_2^2+\|Q'BQ'\|_2^2$. By eigenvalue interlacing and positivity the first term dominates the squared singular tail of $A$ beyond $k$. Since $B-Q'BQ'$ has rank at most $2k$, the second dominates the squared tail of $B$ beyond $2k$. Subtract from the full squared norm identity. Thus $s(T)^2$ is majorized by $s(A)^2$ plus consecutive pairs of squared singular values of $B$ summed and padded by zeros. Take the $\ell^{p/2}$ norm and use the triangle inequality and the cost $2^{1-2/p}\le2$ for pairing. Approximate in Schatten norm by growing finite compressions and take $B=-it K'$.

Schatten Hölder with the remaining gaps and the actual seam now gives
$$
        Q\prod_i(1+tG_i)\le e^{Nt^2}W_d/\mathcal Z.
$$
Take $t=x/4$, $0<x\le1$. On $\bar G=N^{-1}\sum_i G_i\ge x$, the log product is at least $N(tx-t^2)$. The same bound applies to $-G$. By [TR42 (1)](tensor42.md) on the event, $\mathbb P(E)^2\le Z_n Q(E)$. Consequently
$$
             \mathbb P(|\bar G|\ge x)\le 2 Z_{n/2} e^{-Nx^2/16}.       \tag{4}
$$
For a reflected square use the lower tail in AD48 §3 before integration, at the same cost up to constants. Integrating either estimate capped at one after division by a conditioning probability $p_A$ costs $O(\sqrt{(D+\log(1/p_A))/L})$. Thus AD48 (1)–(2) hold with this error plus their translation errors on the stated cell hypotheses. In the original law take $p_A=1$ with no shift errors. Under (1) every signed coordinate permutation preserves the limiting raw law and diagonal reflection positivity also holds. All marks in a product use one field.

## 3. The axial analytic domains

For any pair of bounded local words take their raw correlation under real displacement $z$ of the second. In particular use
$$
      C(z)=\mathbb P_\infty[(\theta\overline F) U_z F],
      \quad C(t,x)=\int e^{-t E+i x\cdot p}\,d\nu_F^{\rm all}(E,p)
                      \quad(t>0).                                   \tag{5}
$$
Here $\theta$ is time reflection, and the spectral measure still includes the atom at zero. Use [CC46 §5](compactcritic46.md), initially $E\ge\max_j |p_j|$, on the generated space. By §2 any signed coordinate can take the role of time. For real displacements well separated along axis $i$, translate the first mark strictly into its negative half and the second into its positive half, leaving at least $|\Re z_i|-d$ for the free semigroup with fixed $d$ larger than the combined support widths and offsets. The pairing uses two bounded vectors, possibly different. Translating the first back by reflection supplies the bra. Spectral calculus therefore gives uniformly bounded holomorphic functions on each of
$$
      \pm\Re z_i>d+\sum_{j\ne i}|\Im z_j|.                           \tag{6}
$$
Indeed the imaginary normal shift is unitary and the displayed margin absorbs the tangential multipliers, also after differentiation in the strict interior. Distinct signed domains overlap in convex sets containing open real boxes wherever nonempty, so the functions agree there by real uniqueness. If a better spectral bound is obtained on the generated space, improve the tangential norm on every axis by this same argument.

We will scale $z$ by a large real $R_0$ **after** taking the continuum law. In the next two sections coordinates in contours are divided by $R_0$. A strictly positive fixed margin on a compact boundary absorbs $d/R_0$. Constants can depend on the contour. No limit uniform in its size is needed.

For $y\in\mathbb R^3$, an upper bound $t_*$ on the support function will follow if the value $C(R_0t,iR_0 y)$ initially at large positive real $t$ has an analytic continuation along $t\ge t_*$ bounded there uniformly in large $R_0$. Indeed the positive Laplace integral in (5) then converges and gives that continued value for $t>t_*$. If the abscissa were larger, take a Taylor expansion from just to its right into a disc crossing it. In decreasing real $t$ all coefficients of the integral are nonnegative by $E\ge0$, and monotone summation gives convergence past the abscissa. A positive mass with $t E+y\cdot p<0$ now contradicts the bound as $R_0\to\infty$. Vary $t$ downwards. We use either sign of every component of $y$.

## 4. Two spatial momenta

First let $y=(a_1,b_1,0)$ with $a_1,b_1>0$, allowing relabeling and sign changes. Fix $t_*>\sqrt{a_1^2+b_1^2}$. In the two spatial coordinates set
$$
 X=i a_1\cosh w+r b_1\sinh w,\qquad
 Y=i b_1\cosh w-r a_1\sinh w,                                    \tag{7}
$$
where $r>1$ is sufficiently close to one. Use the rectangle $w=u+iv$ with $|u|\le U$ large and
$$
 -\arctan(a_1/(r b_1))\le v\le\arctan(b_1/(r a_1)).
$$
At its top $\Im Y=0$. For $u\ne0$, $|\Re X|>0$ there, so the first spatial domain works at real $t$. For $u=0$ time works, as $|\Im X|$ there tends to $\sqrt{a_1^2+b_1^2}$ as $r\downarrow1$. At the bottom interchange the two coordinates. On the vertical edges for $v\ge0$ use
$$
 |\Re X|=(r b_1\cos v-a_1\sin v)|\sinh u|,\qquad
 |\Im Y|=(b_1\cos v-r a_1\sin v)\cosh u .
$$
The first coefficient strictly exceeds the second nonnegative coefficient. Choose $U$ large by compactness. For $v\le0$ use the other axis. These strict alternatives give a uniform boundary margin, including near $u=0$.

Integrate the correlation at $(t,X,Y,0)$ on the rectangle against $dw/(2\pi i w)$ with positive orientation. For large real $t$ the full rectangle belongs to the time domain, so Cauchy gives the desired value at zero. The boundary integral is analytic in a strip about the entire real ray $[t_*,\infty)$ by the strict alternatives, and bounded independently of $R_0$. By §3 this yields $E\ge\sqrt{p_i^2+p_j^2}$ for each pair, first for every word then on the generated space by density and a countable dense set of test directions. In (6) we may now use a Euclidean norm on any two tangential imaginary coordinates plus the absolute value of the third.

## 5. A contour for a pair of real axes

We need a spatial direction at an arbitrary real angle. It is insufficient to rotate the continuum law by that angle. The following construction supplies the needed analytic values for a **scalar correlation**.

Write two of its spatial coordinates as $(q\cos\theta,q\sin\theta)$ with $0<\theta<\pi/2$, $q$ complex. Let $z'$ be the remaining coordinates, including the original time. Consider compact sets of parameters with
$$
                 |\Re q|>J,\qquad J=\|\Im z'\|_2 .                   \tag{8}
$$
With the full Euclidean spectral bound, once proved, the function has a bounded holomorphic continuation to neighborhoods in (8) for all sufficiently large $R_0$. With just §4, the same assertion holds about parameters with $J=0$. In both assertions the neighborhoods extend in the real parts of $z'$ without bound. Here and below the assertion is local on compact sets of the other parameters.

**Proof.** At a parameter with $A=\Re q\ne0$, keep $A$ fixed in the following analytic construction, including when $q$ varies nearby. For $\xi=v+iu$ set
$$
 Q(\xi)=A+(q-A)\exp(\epsilon(\xi-\theta)^2)
                     -\delta\,\operatorname{sgn}(A)(\xi-\theta)^2 .    \tag{9}
$$
Replace the two coordinates by $(Q(\xi)\cos\xi,Q(\xi)\sin\xi)$. Integrate around the rectangle $0\le v\le\pi/2$, $|u|\le U'$ against $d\xi/(2\pi i(\xi-\theta))$. The center has exactly the required coordinates.

Choose $\epsilon,\delta>0$ sufficiently small and then $U'$ sufficiently large. On the sides $v=0,\pi/2$, one real coordinate has magnitude $|\Re Q|\cosh u$ and the other imaginary coordinate has magnitude $|\Re Q|\,|\sinh u|$. The difference of their squares is $(\Re Q)^2$. Uniformly in $u$ at the chosen parameter,
$$
  \operatorname{sgn}(A)\Re Q
       \ge |A|-C|\Im q|\sqrt\epsilon-\delta\pi^2/4+\delta u^2 .
$$
Indeed the real error from the exponential is bounded using $|\sin(2\epsilon(v-\theta)u)|\le\pi\epsilon |u|$ and the Gaussian. Hence $|\Re Q|>J$. On $|u|=U'$ use the coordinate with larger $|\cos v|,|\sin v|$, say the cosine. The analogous difference of squares is
$$
   (\Re(Q\cos\xi))^2-(\Im(Q\sin\xi))^2
            =(\Re Q)^2\cos^2v-(\Im Q)^2\sin^2v.                    \tag{10}
$$
It exceeds $J^2$ since $\operatorname{sgn}(A)\Re Q=\delta U'^2+O(1)$ and $\Im Q=O(1+U')$. The sine case interchanges the trigonometric factors. These tests are precisely sufficient with the Euclidean tangential norm. For $J=0$, already (6) suffices at the parameter being tested, with strict inequalities persisting nearby. The unsquared margins can be extremely small, but $U'$ is fixed before $R_0$.

For large positive **or negative** real time shift, with the other parameters fixed, the entire inner rectangle lies in the corresponding signed time domain. By Cauchy the integral agrees with the original function there. For fixed other parameters the new definition is analytic along the whole horizontal time line. Thus neighboring definitions from different choices agree by continuation from large positive time. They agree with the signed time domains wherever both apply, by continuing from the appropriate end. These arguments apply also for nearby parameters, enlarging $R_0$ for finitely many neighborhoods. This proves the assertion without a global assumption about single-valued envelopes.

**All three momenta.** Now take $y=(a_1,b_1\cos\theta,b_1\sin\theta)$, $b_1\ge a_1>0$, possible by choosing a smallest component as the first and using signs. In (7) use spatial displacement $(X,Y\cos\theta,Y\sin\theta)$. On the upper edge the earlier test works. On both vertical edges the first axis works even at negative $v$ since
$$
 (r b_1\cos v-a_1\sin v)-(b_1\cos v-r a_1\sin v)
                   =(r-1)(b_1\cos v+a_1\sin v)>0
$$
throughout that rectangle's range of $v$. The second coefficient is nonnegative. Here the two imaginary coordinates of the pair cost $|\Im Y|$ by §4. Along the bottom $\Im X=0$. Near $u=0$ use the time domain and §4 on the pair. Everywhere else on the bottom, $\Re Y\ne0$, so use (8) at $J=0$ with $q=Y$. Use finitely many contour choices on subarcs by compactness. For large real $t$ each inner evaluation is the original time value, and the outer Cauchy formula applies. The resulting integral is again bounded and analytic about the real ray. This proves the first inequality in (2) by §3. It holds on the generated space, so the full Euclidean version of (8) is now available in every spatial pair.

## 6. The lower hyperboloid

For any fixed real unit spatial direction $e$, the signed time domains and (8) now give bounded continuations in the two scalar parameters $(z_0,q)$ at spatial position $qe$ whenever
$$
                       |\Re q|>|\Im z_0|.                           \tag{11}
$$
For two nonzero components this is (8), and one uses sign changes to arrange the positive quadrant. For three, group the last two components into one real unit direction. Use the rectangle (9) on the first axis and this group as its second coordinate. When the winning real coordinate in (10) belongs to the group, apply (8) to it with the transverse imaginary norm of the first coordinate and time. When the first wins, use the ordinary spatial domain with Euclidean tangential bound. All integral definitions on the boundary can be chosen on finitely many fixed arcs. They agree with the time values for sufficiently large positive and negative real time by the inner formula, then the outer formula, exactly as in §5. This also gives agreement on overlaps as before. All other parameters range over fixed compact sets with strict margins.

For each fixed $M$ and sufficiently large $R_0$ put
$$
 f_{R_0}(w)=C(R_0\cos w,R_0\sin w\,e)-\nu_F^{\rm all}(\{E=0\}),
                     \qquad |w|\le M .                              \tag{12}
$$
This is holomorphic and bounded by a constant depending on $M,e,F$, uniformly in $R_0$. Indeed for $w=v+iu$ the margins in signed time and (11), respectively, are $|\cos v|e^{-|u|}$ and $|\sin v|e^{-|u|}$. At least one has a positive uniform lower bound on the disc. The zero-energy part is constant in (5) by the cone. Equation (12) only subtracts a number, so the continuation requires no locality of a projected vector.

At $w=is$ the integral is positive for nonempty $\nu_F$, and
$$
  \lim_{R_0\to\infty}R_0^{-1}\log |f_{R_0}(is)|=-m(s),\qquad
  m(s)=\inf_{\operatorname{supp}\nu_F}(E\cosh s+p\cdot e\,\sinh s).
$$
Use the upper bound by total mass times the exponential of the infimum and the lower bound from any positive mass within a fixed tolerance. For $|w-is|\le\rho$ sufficiently small the signed positive-time integral gives
$$
 |f_{R_0}(w)|\le \|\nu_F\| \exp[-R_0(1-C_s\rho)m(s)] .
$$
In fact the change in the real decay rate at each spectral point is at most $C'_s\rho E$ and the central rate is at least $e^{-|s|}E$. The disc stays in the time domain for large $R_0$.

Take any other $is'$ within radius $r>\rho$ of $is$. Apply the three-circles inequality centered at $is$ with radii $\rho,r,B$, $B>r$, using (12) on $M>|s|+B$. Equivalently compare the subharmonic log modulus with its harmonic majorant linear in log radius on the annulus. First let $R_0\to\infty$ at these fixed radii. Then
$$
        m(s')\ge\frac{\log(B/r)}{\log(B/\rho)}(1-C_s\rho)m(s).
$$
Send $B\to\infty$, then $\rho\downarrow0$, and interchange $s,s'$. This proves the equality in (2).

For $\mu_F>0$, minimizing over $e,s$ at each spectral point gives the invariant mass bound. Each boosted functional attains its infimum since it dominates $e^{-|s|}E$ on closed support, with $|p|\le E$. Under the mass bound its only possible minimizer is $(\mu_F\cosh s,-\mu_F\sinh s\, e)$. Thus all the threshold points occur. For the whole complement use the closure of the union of supports from a total family after removing their zero parts. This union has infimum of energies $\mu$ by the spectral theorem. When $\mu>0$, take a sequence of thresholds descending to $\mu$ to include the entire limiting lower surface. These are claims on supports, including when the energies have no eigenvectors.

## 7. A strictly lower energy in the projected reserve

Use the original [PR49 §§1–2](reserve49.md) hypotheses at $q_m\ge q>0$, including the time average of fixed width $\sigma\in(0,1/4)$, and [TH46 §5](theta46.md), [HF46 §3](filter46.md) for the spherical and filtered norm bounds. Write $A$ for TH46's bound on the absolute bilinear reading and $M_2=A^2(0.6795)^2(0.804)$. Put
$$
 \phi(E)=e^{-4E}(1-e^{-E})^2
                \left(\int_0^1 e^{-\sigma u E}\,du\right)^2,\qquad
 \Phi(c)=\max_{E\ge c}\phi(E),\qquad E_c=-\log \xi^{(2)}
$$
using the first root of HF46. Choose $b,c>0$ satisfying
$$
 \begin{split}
  f&=(b^2/12)^6<M_2/A^2,\qquad h=\sqrt{c^2+b^2},\\
  M_2\Phi(h)+A^2 f\,[\Phi(c)-\Phi(h)]&<q .                           \tag{13}
 \end{split}
$$
Such a **strictly smaller** $c<E_c$ always exists. Take for example $b=1$. At $c=E_c$ the first-root definition gives $\Phi(c)=q/M_2$ and $\Phi(h)<q/M_2$ since $e^{-h}<\xi^{(2)}$. The expression in (13) is a strict convex combination of these two values times $M_2$. Use continuity to decrease $c$. This gain applies even if the earlier root is replaced by the first root for HF46's limiting norm bound, provided that root exists.

Then [PR49 (1)–(2)](reserve49.md) apply with **$c$ replacing $E_c$**, in particular $\alpha=C_* c$ and some $\kappa>0$ common to all fixed even $r\ge2$. This is an improvement of the sufficient tolerances only. It does not establish an upper. No further heat hypothesis is needed for this reserve statement.

**Proof on a subsequence with (1).** Use $g$ of PR49 §2, with the temporal average omitted, keeping the spatial averages and all three second differences. Write $g=\Delta v$ at cutoff, where $v$ is the prediction of the reading before those differences. Then $\|v\|^2\le A^2$ and $\limsup\|g\|^2\le M_2$. Extract the joint buffered predictions of both as above, say with delay one. Write $\rho$ for the limit spectral measure of $R^m v$, and $d\lambda_0=e^{2E}\,d\rho$. With
$$
               w(p)=\prod_{i=1}^3\sin^4(p_i/2)
$$
the measure of the limiting $R^m g$ is $e^{-2E}w(p)d\lambda_0$ by the exact unit spatial translations. It has zero mass at $E=0$ by the cone and $w(0)=0$. Moreover
$$
 \int d\lambda_0\le A^2,\qquad
 \int w\,d\lambda_0\le M_2,\qquad
 q\le\int \phi(E)w(p)\,d\lambda_0.                                   \tag{14}
$$
For the first two inequalities remove the buffer on bounded bands by continuous truncation, then use monotone convergence. Equivalently test the buffered measures by $\min(e^{2E},K)$, a continuous function of $e^{-E}$ including at zero. For the last inequality the exact PR49 time multiplier has the factor $e^{-4E}$. After charging the unit buffer the remaining factor still contains $e^{-2E}$, so it converges uniformly in $e^{-E}\in[0,1]$ by the time Riemann sums and the bound at large $E$. All such tests pass by the limiting semigroup Grams. These operations do not normalize small projections.

Suppose the threshold of this nonempty filtered measure is at least $c$. On its support (2) gives $|p|^2\le E^2-c^2$. Thus for $E<h$ there,
$$
             w(p)\le \prod_i (p_i/2)^4
                    \le (|p|^2/12)^6 \le f .
$$
On the entire filtered support charge $\Phi(h)$ against the filtered mass in (14). On $E<h$ alone charge the excess at most $\Phi(c)-\Phi(h)$ against $f$ times the unfiltered mass. This contradicts (13). Hence every such limit has threshold strictly below $c$.

Consequently for some fixed $0<c'<c$ and $\gamma>0$ one has $\|1_{\{R^m\ge e^{-c'}\}}g\|^2\ge\gamma$ eventually on this subsequence. Otherwise take a further subsequence with cut energies rising to $c$ and vanishing masses, contradicting the limit by continuous tests supported below $c$. This is the precise input to PR49 §2 with $u=e^{-c'}$. A countable extraction suffices by including the box averages of these readings. Only the original bounded words, original coupling and actual Perron normalization were used.

**Remove (1) for this consequence.** Apply the preceding argument on the single set of cutoffs $B_j\le\exp(\sqrt L)$ when infinite, where $D\le 1+\sqrt L+\log(8n^3)=o(L)$ by ZM49. Follow PR49 §§2–4 with the new $u$, taking $0<2\kappa<C_*(c-c')$. On its complement $B_j-1-z_2\ge\exp(\sqrt L)-2$ already beats every fixed power, for all fixed even $r$ with the same $\kappa$. If the first set is finite any fixed positive $\kappa$ suffices for the reserve. All bounded-heat or purity implications then follow on their original hypotheses. This argument does not give (1) itself.

## 8. Attempts to break the result

* A componentwise spectral test alone allows $E=1$, $p=(1,1,1)$. Even all the pair tests allow $E=1$, $p=(1,1,1)/\sqrt2$. Analytic continuation on the same raw law in different directions is essential. Direct use of the pair domain on $(q/\sqrt2,q/\sqrt2)$ can fail when $|\Im q|$ is much larger than $|\Re q|$. Dropping (9) is not justified.
* A massive free dispersion at mass $M>0$ gives $m(s)=M$ on full shell support. Restricting it to $p=0$ gives $M\cosh s$ instead, despite satisfying the Euclidean cone. A fixed momentum filter need not be a bounded local word. The massless full cone surface has $m(s)=0$ in every direction and satisfies (2). On an even spatial torus with the zero mode removed, the free oscillator gas has bounded $\log Z_{n/2}$ at physical period $L/2$ by summing $-\log(1-e^{-\pi|k|})$ over nonzero integer triples. At logarithmic physical period its projected heat fails by the opposite pairs of ZM49. Thus the long-period input alone must allow zero threshold.
* A spacetime-constant independent sign costs one additional zero label, preserves the reflection and continuation tests and leaves the nonzero threshold unchanged if tensored with a massive system. It can be hidden by deleting the sign from the readings. The argument has no way to identify the stationary vacuum with the full zero projection. A zero atom must be removed before (12). A uniform clock with energy one and only zero momentum fails (2) for a visible local signal. These controls are not proposed Wilson realizations.

A next test at the prescribed crossing is the tilted scalar integral (5) on the MC35 filtered marks and independent bounded words, retaining the full zero mass. A low-energy signal would need an entire threshold surface whenever its own threshold is positive. The argument leaves open the actual heat bound, the zero mass, a full Yang–Mills identification and the continuous rotation of all higher correlations.

## Sources and verification

The [prior digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round49.md), branch index and cited arguments were read at [c92d246f](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/c92d246f27bd8d1a933d499e611f6dedc613b6d1). Default-branch connector queries for “Wilson diagonal symmetry”, “Wilson continuum rotation”, “Wilson reflection positivity” and “Euclidean axis permutation” returned no files. The open Wilson PR search included [#10133](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10133), whose crossover estimate remains open. CC46 §5 says “This is a componentwise bound.” AD48 §1 assumes bounded full heat. None of the following outside results supplies (1).

* Rajendra Bhatia and Xingzhi Zhan, [Norm inequalities for operators with positive real part](https://www.theta.ro/jot/archive/2003-050-001/2003-050-001-003.pdf#page=4), pp. 70–72, (2.3)–(2.13). The compression onto the tail and pairing of the imaginary singular values are important at growing $p$. Section 2 uses a rank-$2k$ approximation for the second tail.
* Jiří Lebl, [Tasty Bits of Several Complex Variables, Theorem 2.1.7 and proof](https://jirilebl.github.io/scv/html/Ch2.html), uses boundary estimates on analytic discs and warns about single-valued extension. Here a Cauchy integral starts where the entire rectangle is in the time domain. Agreement uses the unbounded real-time direction in each parameter patch.
* Jacques Bros and Henri Epstein, [Microcausality and energy-positivity in all frames imply Lorentz invariance of dispersion laws](https://arxiv.org/pdf/hep-th/0204118#page=13), Property C, pp. 12–14, 17–18, use the two momentum tubes, coincidence regions, logarithms of light-cone coordinates and complex hyperbolas. Their microcausal propagators and prior all-frame energy positivity are unavailable as inputs here. Sections 3–6 instead use the scalar **Euclidean displacement** correlation in several time orientations, positive Laplace measures and three circles. They address the first edge only.

[Finite diagnostic](mat50.py) · [output](MAT50.txt). Exact rational trace tests and floating-point contour and threshold controls. No simulation, verification of the analytic limits or independent check.

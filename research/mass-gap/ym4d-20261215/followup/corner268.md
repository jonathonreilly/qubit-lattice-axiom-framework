# OC268. Unaveraged plaquette contrasts and the scalar residue

29 December 2026 UTC. Working argument on [CC243 §§1–3,6](critic243.md), [SD244 §§1–2](scalar244.md), [CC248 §§1–3,7](crit248.md) and [CC249 §§1,5–6](crit249.md), with their stated inputs. It also uses [RB268 §§1–3](rare268.md) on [MV268 §§1–4](match268.md). [Finite controls](corner268.py). Same family, no independent or formal check.

## 1. Measurements on the unselected law

Use the ordinary four-dimensional isotropic Wilson SU(2) law of CC248. Take stationary time first on periodic spatial sides divisible by eight, with both spatial half weights, temporal links integrated, actual Perron division and probability Haar. Take a local spatial limit at each fixed $\beta$, then $\beta\to\infty$. Use the periodic mean and compact curl inputs of CC248. We need neither pressure curvature nor a compact heat bound.

Let $H_A(x)=\beta(1-\operatorname{Tr} U_{x,A}/2)$ count each positive elementary square at its **lower corner**, in six orientations $A$. For $k$ finite real orthonormal face rows $w$ write $W=w(H-EH)$. Take $k\le\beta^\gamma$, $0<\gamma<3/1400$. Use the following test on each of the actual orthonormal rows, with Fourier polynomial $v(q)$, $q$ in principal angles. With normalized Haar, $|q|=|q|_\infty$ and fixed small $q_0>0$, require
$$
 \left|\sum_A v_A(0)\right|\le C\beta^{1/2},\qquad
 \int_{0<|q|<q_0}\frac{|\sum_A v_A(q)|^2}{|q|^2}\,dq
                     \le C\beta^{1/80}.                              \tag{1}
$$
For positive energies and the residue the second requirement alone suffices, as proved in §7. The static and common exterior conclusions use both. This includes arbitrary rows traceless at each **unaveraged** lower corner. It also permits scalar differences in any direction with coefficient primitives bounded in second norm after row normalization. No support count, coefficient cap or restriction on overlaps is imposed. For example $v_{12}=-v_{13}$ at every base with other coefficients zero satisfies (1), even though $\mathbf1^*M^{-1}v$ of CC248 need not vanish near zero.

Both conclusions of CC248 (1) hold, including total variation against the exterior on every positive-mass invariant conditioning. Suppose further $\beta\asymp\log m$ and the supports are in a fixed physical box. This allows [UV235](outside235.md) on the indicated volume-first laws, subject to its separate construction inputs. Let $f=f(W)$ be any centered real raw second-norm unit, including varying measurable tests and standardized rare events. Enclose the reading in an even dyadic $\ell$-cube with $\ell\asymp m$ and let $S_{\rm av}$ average signed coordinate permutations about its center. Then **every** limiting IP266 density of $S_{\rm av} f$ has zero residue. With $Vf$ shifted so the near face is at time zero, $R$ the reflected unit transfer and $E=-m\log R$, for some $\eta,\xi>0$ we obtain
$$
 \|1_{(0,q]}(E)Vf\|\le Cq(q^\eta+\beta^{-\xi})\qquad(0<q\le1).          \tag{2}
$$
The estimate holds for all large cutoffs. The zero-energy weight separately is $O(\beta^{-\xi})$, without the $q^2$ divisor. In any weak limit on $[0,\infty]$ of the spectral measures, the mass of $[0,q]$ is $O(q^{2+2\eta})$ as $q\downarrow0$. These conclusions concern the raw normalization throughout.

## 2. The cost of the unaveraged orientations

For any positive-mass invariant conditioning $\nu$ write $D$ for its centered face covariance measure and $D^0$ for the infinite Gaussian curl reference of CC248. Use the diagonal midpoint multiplier $M_A(q)=\prod_{j\notin A}(1+e^{iq_j})/2$, $B=M^*DM$ and $S=\mathbf1^* B\mathbf1$, likewise with superscript zero. Use the same letters for continuous densities off zero. Here are the precise inputs from CC248 §2, before its pressure-curvature step.

* $D-D^0+C\beta^{-1/10}I\,dq$ is a positive matrix measure with total trace $O(\beta^{-1/20})$. The face density discrepancy is $O(\beta^{-1/180})$ outside a fixed small cube. The compression of $B-B^0$ perpendicular to $\mathbf1$ is atom-free and has that same density bound globally.
* The reference is bounded with bounded first derivatives. The covariance atom of the six faces is in the common scalar direction. Each conditioned face mean differs from $3/4$ by $O(\beta^{-0.55})$, also on every further invariant conditioning, by CC248 (2) and the periodic mean input. Thus each invariant conditional mean differs from $3/4$ by this amount almost surely, by testing its level sets. The atom costs $O(\beta^{-1.10})$ in operator norm. Orientation equality follows from the stationary symmetries on all those conditionings.

Put $r=\beta^{-7/800}$. For $r\le |q|$ up to a fixed sufficiently small radius, the rectangle step of CC248 §7 gives
$$
             S(q)-S^0(q)\le C[(b/r)^2+b+\beta^{-1/20}b^{-4}],
                      \qquad b=\beta^{-9/800}.                                  \tag{3}
$$
Indeed move each angle of magnitude at least $b$ toward zero over an interval of length $b$, and insert the smaller ones first over $[0,b]$ in absolute value with their signs. With the largest angle fixed, the cone in [SD244 (2)](scalar244.md) bounds the relative loss on insertion by $C(b/r)^2$ since $1-z\ge c r$ in each of those directions. Subsequent decreases only raise $S$. Average over that rectangle, paying the trace error divided by $b^4$ and the reference variation. Divide by $1-C(b/r)^2$ to obtain (3) without any a priori scalar supremum.

The three exponents of decay in (3) are $1/200,9/800,1/200$. The choice balances the relative and integrated errors, allowing the power $1/80$ in (1). In particular $S(r,0,0,0)\le C$. The positive kernel SD244 (2) shows that $\tan^2(u/2)S(u,0,0,0)$ is nondecreasing for $0<u<\pi$. Indeed it multiplies each integral kernel by a factor proportional to $\sin^2(u/2)$ after cancelling $1+\cos u$, with denominator $(1-z)^2+4z\sin^2(u/2)$. Pass from generic transverse angles to the axis by continuity off zero. By coordinate monotonicity and symmetry,
$$
                S(q)\le S(|q|,0,0,0)\le C r^2/|q|^2
                         \qquad(0<|q|\le r).                            \tag{4}
$$

On the fixed small cube split $M^{-1}v=\mathbf1 u+z$ with $z\perp\mathbf1$. The inverse is bounded there and $M^{-1}=I+O(|q|)$. By (1) and Parseval,
$$
       \int_{0<|q|\le r} |u(q)|^2 S(q)\,dq
               \le C r^2(1+\beta^{1/80})\le C\beta^{-1/200}.          \tag{5}
$$
The scalar atom costs $O(\beta^{-1/10})$ by (1). On the rest of the small cube (3) bounds the scalar excess by $O(\beta^{-1/200})$. The traceless part costs $O(\beta^{-1/180})$ in excess. For the cross terms use the positive corrected matrix measure of the first bullet, conjugated by $M$, bounding the full quadratic form by twice the sum of the two diagonal forms. The correction itself costs $O(\beta^{-1/10})$. Outside the small cube use the first bullet directly. Thus each row has variance at most its reference variance plus $C\beta^{-1/200}$.

Centering in the original law instead of $\nu$ costs at most $C\sqrt k\beta^{-0.05}$ in Euclidean shift by (1). Apply the smooth comparison CC248 (4)–(5) to the separately centered vector at excess $Ck\beta^{-1/200}$. Add the shift times the gradient bound. For a test smoothed at width $\tau$ the total is
$$
            O(\tau^{-1}\sqrt k\,\beta^{-1/400}
                       +\tau^{-2}k\beta^{-1/10}).
$$
The smoothing removal CC249 (8) and §6 now applies with $d_*=1/200$. Its parameters can be chosen with $2\gamma/3<b_0<(1/200-\gamma)/2$, $\tau=\beta^{-b_0}$. This yields, uniformly on the conditionings,
$$
  d_{\rm TV}\big(\mathcal L_\nu(W,Y),
        \mathcal L(W^0)\otimes\mathcal L_\nu(Y)\big)\le\epsilon_\beta=C\beta^{-\lambda},               \tag{6}
$$
where $Y$ is the full link exterior beyond $10\lfloor\beta^{1/10}\rfloor$ from the support, and $W^0$ the centered Gaussian-curl quadratic reference of CC248. Here $\lambda>0$ exists since the powers in CC249 §6 are strict. Namely use its singular cutoff $\beta^{-a_0}$ with $a_0$ just above $\gamma/3$ and choose $e_0>0$ small. In addition to the smooth costs the exponents to keep negative are $\gamma-(3-e_0)a_0$, $(\gamma+(1+e_0)a_0)/2-b_0$ and $\gamma-(1-e_0)a_0-b_0$. The finite invariant partition argument just after CC248 (1) yields $\|\Pi f\|^2\le8\epsilon_\beta$ for every stated raw unit. Indeed on each part the measured law differs from the original by at most $2\epsilon_\beta$ in total variation. Pair $f$ with the signed difference by Cauchy against its variation measure, then average the squares over the partition.

## 3. Conditioning without paying for rare component labels

At each cutoff disintegrate the stationary law $\mu$ over the translation invariants into ergodic components $\nu_\omega$. We need the uniformity over **all** invariant events in (6). For any fixed test event of $(W,Y)$ the signed discrepancy is linear in the conditioned law, since the reference for $W$ is fixed. Test each of its two conditional level sets. The error bound of (6) holds almost surely on components for this event. A countable generating algebra for the link and measurement records suffices for total variation by approximation under the sum of the two measures. Thus the very same bound holds for (6) on almost every component, for arbitrary measurable tests there.

For precision, the configuration space is compact metrizable with countable lattice translations. The conditional laws are stationary almost surely by testing a countable dense cylinder list. Cube averages of those functions converge in second norm to their invariant projections by the mean ergodic theorem. Choose a subsequence with summable squared errors on increasing finite lists. Conditioning gives convergence on that subsequence in component second norm to the respective component means. The same mean ergodic theorem there and density show ergodicity. Invariant events are exterior measurable modulo null sets for any fixed finite link set, by approximating with cylinders and translating away. The finite Wilson specifications therefore survive conditioning, first on countable determining lists. Use [VG264 §1](vacuum264.md) for the resulting stationary symmetries and reflections.

Let $s_\omega^2=\operatorname{Var}_{\nu_\omega} f$. On components with $s_\omega>0$ set $f_\omega=(f-E_{\nu_\omega} f)/s_\omega$. Take **any sequence** of the good components just described. Put $g=S_{\rm av} f_\omega$. For any integer $a\ge1$, clip $f_\omega$ at $\pm a$ and recenter in its own law, then apply $S_{\rm av}$ to get $g_a$. The order matters. Each individual transformed clip satisfies (6) in its own frame by symmetry. There is no claim that orthonormalizing all transformed rows jointly preserves (1).

Let $A_D$ average the $D^4$ grid translates at stride $\ell$. For displacements of maximum grid distance at least two the covariance of $g_a$ is $O(a^2\epsilon_\beta)$. Indeed each transformed summand pairs against a centered bounded exterior reading, using (6) in that frame, with the margin fitting since $\ell\asymp m$. The closer pairs cost at most one each. Thus
$$
                  D\|A_D g_a\|_2\le C(D^{-1}+D a\sqrt{\epsilon_\beta}).
$$
For dyadic $D\le L$, $A_Dg_a$ is still a centered scalar. Apply RB268 (3) to it at stride $D\ell$ over $L/D$, in this ergodic component. Thus $L\|A_Lg_a\|_2$ is at most a constant times the preceding right side. For $a\sqrt{\epsilon_\beta}\le1$ take $D$ the last dyadic at most $\min(L,a^{-1/2}\epsilon_\beta^{-1/4})$ to obtain
$$
                  L\|A_L g_a\|_2\le C(L^{-1}+a^{1/2}\epsilon_\beta^{1/4}).
                                                                         \tag{7}
$$
For $g-g_a$ the second norm is at most one and first norm at most $2/a$ by contraction and centering. Use RB268 (5) on this scalar. With its $0<\eta<1$ and $\theta=\eta/(1+\eta)$, choose $a$ an integer comparable to $\epsilon_\beta^{-1/(2+4\theta)}$. The result on every good component is
$$
            L\|A_L g\|_2\le C(L^{-\eta}+\epsilon_\beta^{\theta/(2+4\theta)}).
                                                                         \tag{8}
$$

## 4. Back to the ordinary spectrum

For small $q$ set $y=\ell q/m$ and choose $L$ dyadic between $c/(2y)$ and $c/y$ for sufficiently small absolute $c$. On energies through $q$ the temporal average multiplier is at least $e^{-Ly}$. By the cone, $|\ell p_i|\le C y$ for the principal spatial angles there. Thus each spatial average multiplier has modulus at least $1/2$. These multipliers send $Vg$ to the reflected vector of $A_Lg$ with unchanged near face. Raw contraction and (8) bound the spectral projection norm by $C q(q^\eta+\beta^{-\xi})$ with $\xi=\lambda\theta/(2+4\theta)$. For $f_\omega-g$ use [MT200 (1)](match200.md) on a single nonscalar mark at cost $O(q^2)$ in norm. Increase the constant for larger $q\le1$.

Write $\sigma_\mu$ for the spectral measure of $Vf$ and $\sigma_\omega$ for that of $Vf_\omega$ on its own component. Then
$$
 \sigma_\mu=\int\left[(E_{\nu_\omega} f)^2\,\delta_0
                              +s_\omega^2\sigma_\omega\right]\,d\omega.
$$
Here $d\omega$ denotes the mixing probability, the first atom is in energy units and the second term vanishes at zero variance. This identity holds for every transfer moment by disintegration of reflected products, since constants are fixed and centered vectors are orthogonal to them. Polynomials in $x=e^{-E/m}$ determine the measures including infinite energy and give measurability by approximation. Since $\int s_\omega^2\,d\omega\le1$, integration over positive energies gives (2) on the unselected law. Section 2 bounds the atom separately. For any subsequential weak limit use the open interval $[0,2q)$ in $[0,\infty]$ to bound the limiting mass of $[0,q]$.

Apply the same argument to the scalar projection alone, already bounded in (8). Along a fixed-grid extraction with $\ell/m\to d>0$, a limiting IP266 density would by [IP266 (5)](pole266.md) give large axial covariance $A/(4\pi^2 h^2)+o(h^{-2})$ at grid lag $h$. But for fixed $h\ge2$ its value is the limiting scalar reflected return at physical time $(h-1)d$, since the invariant atom vanishes. This return is $O(h^{-2-2\eta})$ by the just-proved limiting distribution bound and Laplace integration. Thus $A=0$.

## 5. Scope and controls

The zero in (1) for corner contrasts is distinct from CC248's exact midpoint cancellation. At frequency $q_3\ne0$ with the other components zero, $M_{12}=(1+e^{iq_3})/2$ and $M_{13}=1$. The two equal and opposite base coefficients leave a nonzero midpoint scalar. Conversely a normalized constant coefficient on one orientation throughout a side-$m$ box has zero-frequency amplitude $m^2$, beyond (1). Even requiring zero total alone would permit a normalized difference of two adjacent such boxes. Its second integral in (1) grows at least as $c m^2$ on a frequency box of size $c'/m$ displaced by order $1/m$ in the direction of the difference. This is why a simple zero-sum rule cannot replace the full test in this proof.

For comparison a spectral density $E^3e^{-E}/6$ obeys the limiting upper for $\eta<1$ but has no gap. Independent hidden signs frozen or with energies $1/j$ keep every measured comparison unchanged while changing simplicity or the edge. The common scalar component of the plaquette rows can also fail (1) without any hidden factor. The estimates are weaker near zero than [RA252 (2)](rare252.md) on its fixed-rank class, and reach growing rank, unaveraged and scalar rows outside that class. They do not transfer a general scalar into the UV235 algebra.

**Decision.** Target the unbounded scalar low-frequency cost in (1) or the larger record needed for ultraviolet scale decoding. The pressure step still allows a narrow scalar peak. Main code searches for Wilson corner traceless plaquette, scalar negative norm and bounded rank residue found no matches. The open PR search returned broad consolidation and recovery records. A targeted literature search on SU(2) plaquette covariance and traceless action pressure yielded no imported bound. The main overlaps are CC243 §6 on first-order phase errors, CC248 §7 on support counts and RA252 §§1,5 on fixed rank. The unselected vacuum on a total match, interacting identification and the physical edge remain open.

## 6. A cost for reconstructing a UV235 vector

There is also an obstruction to recovering a positive matched vector from these rows. Allow an adaptive sequence of queries with a finite or countable partition into paths $i$. Along each path the event $D_i$ of taking it and the final output on it must be functions of a single deterministic row list satisfying §1 **for that path**. Require all supports future and separated from the reflected target by the exterior margin in (6). No joint rank hypothesis over different paths is necessary. Write $p_i=\mu(D_i)$ and $F=\sum_i F_i$, where $F_i$ is the output times $1_{D_i}$. For any bounded target $B$ on the opposite side,
$$
 |\operatorname{Cov}_\mu(F,B)|
 \le \|B\|_\infty \|F\|_2
              \left(8\sum_i\min(p_i,\epsilon_\beta)\right)^{1/2}.         \tag{9}
$$
Indeed the joint law of the path's potential measurement list and $B$, under the original law before restriction to that path, differs in total variation from the product of its actual marginals by at most $2\epsilon_\beta$ by (6). Integrate $F_i B$ against the signed difference. Its absolute measure on the path has mass at most $\min(2p_i,4\epsilon_\beta)$ and integrates $|F_i|^2$ to at most $2\|F_i\|_2^2$. Use Cauchy there, then over the paths, using disjointness. The comparison assumes no independence of choices and field.

Take as target one fixed centered column of UV235 (5) with its positive buffer on the same laws. The target is bounded by a fixed $B_j$ and has squared reflected norm bounded below by a positive constant. Thus any such family whose centered reflected correlation with this column stays bounded away from zero must satisfy
$$
          \|F\|_2^2\sum_i\min(p_i,\epsilon_\beta)\ge c_j>0.
$$
In particular for one list it must pay raw second norm at least $c'_j\beta^{\lambda/2}$. With at most $P$ paths the lower is $c'_j\beta^{\lambda/2}/\sqrt P$. A further forward wait on the entire reading preserves the upper (9) by stationarity and increased separation. Renormalizing after a wait multiplies the raw cost. The same conclusion applies to any fixed bounded buffered target, including the clips of MV268. This rules out bounded-cost reconstruction on this class, without excluding more general measurements. As a control, revealing a single nonzero branch of probability $\epsilon$ and outputting $\epsilon^{-1/2}$ there gives raw norm one and covariance $(1-\epsilon)\sqrt\epsilon$ with its own occupancy. The joint variation from independence is $2\epsilon(1-\epsilon)$, showing why a square root appears in a comparison using total variation alone.

## 7. Separate the atom before smoothing

For the strictly positive band in (2) and the zero residue only, **drop the first condition of (1)**. There is no bound here on the actual sum of each row at frequency zero. Keep the second condition and the same unselected law. The decay of the atom, the unconditional version of (6) and the reconstruction bound (9) are not asserted in this extension.

Here are details to avoid replacing an exceptional conditioning by a uniform bound for free. At a fixed cutoff let $h$ be the invariant conditional mean of one elementary face, the same for all orientations and sites by stationarity and symmetry on every invariant event. Write $b_i=\sum_A v_{i,A}(0)$ for the totals of the rows. Partition the bounded range of $h$ into intervals of length at most
$$
            \rho=\beta^{-1/10}/(1+\max_i |b_i|).
$$
Take one bin of positive mass and let $h_0$ be its left endpoint. For **every** invariant restriction of positive mass inside the bin use the fixed vector $W'=wH-bh_0$, where $b$ denotes the column of row totals. The only changes in §2 are the atom and the shift. In each row the atom of the centered variance is at most $|b_i|^2\rho^2\le\beta^{-1/5}$ by the range of its conditional mean. The shift to $W'$ has Euclidean norm at most $\sqrt k\,\beta^{-1/10}$. All off-zero estimates above hold unchanged by the uniform CC248 conditioning inputs. This gives (6) for $W'$ on this bin with the same error rate, uniformly for its further invariant restrictions. No term is multiplied by the inverse bin probability.

Disintegrate within the bin as in §3. On each good component the deterministic shift between the original reading $W$ and $W'$ does not change the available measurable functions of it. The standard deviation normalization is performed separately on that component. Thus (7)–(8) and the positive-energy proof in §4 hold on almost every component before integrating with weights $s_\omega^2$. The bins can be arbitrarily numerous at successive cutoffs. Their **probabilities** enter the integral and their count does not enter the error. The same positive-energy upper holds for the scalar average since the invariant means are unchanged by the symmetries. For its limiting density subtract the static term at each cutoff as required by IP266. The positive-energy measures alone have no atom in the limit at zero, by (2) on $(0,q]$ uniformly as $q\downarrow0$. Their limiting Laplace transform at fixed lag thus gives exactly the atom-subtracted covariance. The last paragraph of §4 then gives zero residue.

The extension can matter even for one row. Put equal coefficients $N^{-1/2}$ on one orientation at $N$ sites in a sufficiently sparse arithmetic progression. The total is $\sqrt N$. The integral in (1) stays bounded if the spacing is chosen sufficiently large for each $N$, since the weight $1_{\{|q|<q_0\}}|q|^{-2}$ is integrable and its nonzero Fourier coefficients at all multiples of that spacing can be made at most $1/N$. For an example inside a fixed physical box one can take $N=\lceil\beta^2\rceil$ and a polynomial spacing. Indeed the derivative of $|q|^{-2}$ is integrable inside the small four-cube and the boundary jump has finite surface integral. Integrating by parts in the progress direction, with a hole of radius $r$ about zero of boundary cost $O(r)$, gives decay $O(1/|j|)$ at frequency $j$ along that direction. Spacing $N^2$ suffices. The diameter is then $O(N^3)=o(m)$ on the logarithmic running.

**Next test.** The surviving obstruction for ordinary positive energies is the scalar contribution away from the atom, weighted by the inverse squared frequency. A coherent smooth physical-scale average can have cost of order $m^2$ there. Controlling the conditional means more precisely would not by itself remove that obstruction.

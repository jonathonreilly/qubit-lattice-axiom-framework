# IR265. A discrepancy at the critical Wilson probability forces low scalar weight at every scale

29 December 2026 UTC. Working deduction on [VG264 §§1–4](vacuum264.md) and [MT200 §§1–4](match200.md). Section 3 uses [RA252 §§1–4](rare252.md) and its specified inputs. Section 4 adds the different bounded heat input of [JM262](match262.md). [Finite checks](infrared265.py). Same lineage, independent review open.

## 1. A finite bound below the first scale tested

Use the ordinary isotropic four-dimensional pure SU(2) Wilson law, probability Haar, face cost $\beta(1-\operatorname{Tr}U_p/2)$, with temporal links integrated, both half weights and the actual Perron divisor. Use VG264's hypotheses, in particular either of its two compact upper bounds on a single dyadic spatial side $n$ at the same coupling. Thus $Z_{9n/32}(n)\le K<2$ or $Z_{n/2}(n)\le K<8/7^{7/8}$. Keep $K$ fixed. Let $\nu$ be any stationary Wilson Gibbs law at this coupling, $\Pi$ the raw projection to joint translation invariants, $R$ its reflected positive axial contraction and $V$ its reflected map from a box with near face translated to zero.

Let $f$ be any centered real gauge-invariant raw second-norm unit in a dyadic even $\ell$-cube, $J=n/\ell\ge1$. Let $S$ average over signed permutations of the four axes about the center of the cube, reversing link orientations where required. Use the scalar $g=Sf$. Write $\sigma$ for the spectral measure of $-\ell\log R$ on $Vg$ with a possible atom at infinity. Then, for every $0<q\le1$,
$$
 \boxed{\quad J^2\|\Pi f\|_2^2
 \le C_K\left(\frac{\sqrt{\sigma((0,q])}}q+\frac{1}{(Jq)^2}\right).\quad}   \tag{1}
$$
This bound can also be used with the **average** of the corresponding measures of the signed images of $f$ in place of $\sigma$, by convexity of squared projected norm. The cutoff zero mode is excluded inside the right side. The bound holds for raw norm at most one, with no bound on the supremum.

Here are the details. By VG264 §2 or MT200 (1), $\Pi g=\Pi f$, and $\sigma(\{0\})=v=\|\Pi f\|_2^2$. Also $\sigma((0,y])\le C y^2$ for all $y>0$ by MT200 at length unit $\ell$, extending by the raw norm. Fix a positive integer $L$ and average $g$ over the $L^4$ translates at stride $2\ell$ in each coordinate, beginning at the origin. Denote the average by $Y_L$. Its invariant projection is unchanged. For $L\le c_K J$ with $c_K>0$ sufficiently small, apply VG264 (2) again to $Y_L$ in the smallest dyadic side covering $2L\ell$, at most $4L\ell$. This gives
$$
           v\le A_K (4L/J)^2(v+\|Y_L-\Pi g\|_2^2).
$$
Absorb the copy of $v$ on the right.

For two grid locations at maximum coordinate distance $d\ge1$, read a maximizing axis as time, orienting it towards the second location. The gap is $(2d-1)\ell$. The reflected source is the same $g$ by its symmetries, and the transverse translation commutes with the spectral resolution. The raw invariant pairing is exactly the spectral zero contribution by VG264 §2. Thus after its subtraction the absolute pairing is at most $\int_{(0,\infty)} e^{-dy}\,d\sigma(y)$. For every starting point there are at most $(2d+1)^4-(2d-1)^4\le80 d^3$ such partners. The diagonal terms cost $L^{-4}$. Hence
$$
 \begin{split}
 \|Y_L-\Pi g\|_2^2
 &\le L^{-4}+C\int_{(0,\infty)}
                    \min(1,(Ly)^{-4})\,d\sigma(y),\\
 J^2 v&\le C_K\left(L^2\sigma((0,q])+(Lq)^{-2}\right).
 \end{split}                                                       \tag{2}
$$
Indeed $\sum_{d=1}^{L-1}d^3e^{-dy}\le C\min(L^4,y^{-4})$ by the geometric series and its derivatives. Above $q$ the integral of $y^{-4}$ costs $C/q^2$ by dyadic summation with the positive-band upper. The first line also gives $J^2v\le C_K L^{-2}(1+\int_{(0,\infty)}y^{-4}d\sigma)$ when finite. For (1) choose $L$ the integer part of the minimum of $c_KJ$ and $q^{-1/2}\sigma((0,q])^{-1/4}$, using infinity at zero mass. Rounding costs at most a factor four when $c_KJ\ge1$. For smaller $J$ use the trivial bound with a larger constant.

## 2. The endpoint in comparison of laws

Along any sequence $J\to\infty$ with $J^2v\to a>0$, every subsequential weak limit $\sigma_*$ on $[0,\infty]$ satisfies
$$
      \sigma_*(\{0\})=0,\qquad
      c_K a^2 q^2\ \le\ \sigma_*([0,q])\ \le\ C q^2
               \qquad(0<q\le1).                                    \tag{3}
$$
The lower follows from (1) and the closed-set inequality at every fixed $q$. For the upper use $v=O_K(J^{-2})$, the positive-band estimate on $[0,q+\delta)$ and then $\delta\downarrow0$. In particular the scalar return at times $t\ge1$ in units of $\ell$ lies between $c_K a^2/t^2$ and $C/t^2$ in this limit, by restriction to $[0,1/t]$ and integration of the distribution function. This conclusion needs neither a relativistic identification nor a mass-shell interpretation. Even a gapless scalar with $\sigma_*([0,q])=o(q^2)$ fails (3).

For two stationary Gibbs choices $\nu_1,\nu_2$ use their equal mixture. The squared difference of expectations of any common real gauge-invariant reading is at most $4\|\Pi(f-Ef)\|_2^2$ by VG264 §4. A gauge-invariant event $B$ with mixture mass $p>0$ therefore has
$$
       |\nu_1(B)-\nu_2(B)|^2\le 4 p\, \|\Pi f\|_2^2,\qquad
                      f=(1_B-p)/\sqrt p.                              \tag{4}
$$
In particular if $J^2 p$ is bounded below by a positive constant, a nonvanishing relative discrepancy forces (3) on a subsequence of these normalized scalar readings. If also $p\to0$, the symmetrized readings, after any fixed positive buffer in $\ell$ units, belong to the **rare** subspace of [CR240 §1](crit240.md) whenever using that matched completion. Indeed the support before the vanishing centering lies in a union of at most $384$ events of probability $p$, and raw Cauchy proves orthogonality to bounded families. This identifies a specific gapless part that would have to be present in a failure of the endpoint. The same reasoning works for any mixture here by the raw definition of that subspace.

In particular, in comparing common readings on fixed physical boxes ($\ell\asymp m$), bounded in raw second norm in one of the laws and with supremum $O(J)$, failure of **any one fixed second norm or reflected Gram** forces (3) in the rare subspace on a subsequence. To see this for a gauge-invariant real or complex $h$, both raw norms are bounded by (4) of VG264 and the triangle inequality applied to $h\sqrt{d\nu_i}$. If the squared norms differ by at least $\epsilon>0$, choose $f$ to be $|h|^2/(C J)$ centered under the mixture, for a fixed $C$ making its second norm at most one. Then $J^2v$ stays bounded below. Cutting $h$ at $J^{1/4}$ changes this reading in raw second norm by $O(J^{-1/2})$ upon keeping only the upper tail, whose probability tends to zero. Centering also tends to zero. For Grams enclose both supports and their required images in one dyadic physical box and polarize on their sums. Here the length unit can be a different fixed multiple of $m$ for each test. This endpoint costs a spectral condition only on the scalar of the squared readings. No assertion excluding it on the full Wilson space is made.

## 3. A class with the endpoint on the actual Wilson laws

Take two choices of unselected spatial limits of stationary time on periodic spatial sides divisible by eight at each cutoff, or any two mixtures of such choices. Use $\beta\asymp\log m$, $\ell\asymp m$ and $J\to\infty$ with the compact bound of §1. Impose the stated inputs of RA252 on these choices. Let $W$ be a fixed number of arbitrary traceless four-cell sums of the plaquette actions as in [AT251 §2](alt251.md), in this $\ell$-box. That is, per cell take six coefficients summing to zero, using the average of the four parallel faces of each orientation, then sum over cells. Supports, coefficients and cancellations can vary arbitrarily with cutoff. Orthonormalize the actual face array span before applying RA252, and take subsequences of constant rank if necessary. Then for any common gauge-invariant measurable processing of these sums with real centered raw second norm at most one in the mixture,
$$
            J^2\|\Pi f\|_2^2\ \longrightarrow\ 0 .                    \tag{5}
$$
This includes a single such law compared with itself. Uniformity over unselected choices uses that the RA252 hypotheses are uniform on the choices in question, or else simply take two specified choices.

Indeed, in each unselected law center the scalar $g$ by its own mean. Its variance is at most two for either of two choices under the equal mixture norm. Its arguments involve at most $384$ times the original fixed number of sums, still traceless after the signed permutations, with the same enclosing box. By RA252 (2), the limiting reflected measure of each centered scalar has finite inverse fourth moment near zero, after the bounded rescaling of $-m\log R$ to $-\ell\log R$. This applies to arbitrary measurable processing and normalized rare events. The measure for the mixture is the mean of these centered measures plus the variance of the two means at zero. Indeed all integral moments in the transfer variable agree by reflected pairings including the norm, and polynomials determine measures on $[0,1]$. The variance of means tends to zero by VG264 (2). Thus after extraction the mixture measure has mass $o(q^4)$ on $[0,q]$ as $q\downarrow0$, contradicting (3) if (5) fails. For mixtures of unselected choices, equivalently apply the uniform single-law conclusion to centered inputs rescaled in each law, integrating with those squared norms as weights. The variation of the conditional means of $g$ under that decomposition costs at most $v$ by the translation-average argument of VG264 §4. To use a uniform small-band upper from RA252 in this version, first work at a fixed $q$ strictly inside its interval. Weak compactness and the closed-set inequality give $\limsup \sigma([0,q])\le C q^4$ for unit centered readings uniformly, by the common inverse-moment constant. This weaker bound already contradicts (3).

Consequently the triangular discrimination of the two laws of $W$ is $o(J^{-2})$, by testing (5) with the normalized density contrast $(p_1-p_2)/(p_1+p_2)$ as in VG264 (4), taking zero at vanishing denominator. The squared Hellinger distance obeys the same upper. The two probabilities of any common event of either mass $\gtrsim J^{-2}$ have ratio tending to one. Common readings with supremum $O(J)$ and raw norm bounded in just one law transfer all fixed means and reflected Grams, as long as the joint readings use this class. Use the Hellinger inequality of VG264 §4 and polarization. This improves the strict little-oh amplitude and divergent mass ratio required by VG264 for this class. It neither controls every smaller mass nor supplies a nonzero reflected limit for such readings.

## 4. A separate rank consequence

On the unselected law of JM262, in addition to §1 assume its bounded log heat at $M$ on side $2M$, with $M/m\to A\in(0,\infty)$ and $\ell\asymp m$. For every growing orthonormal list of $r$ centered real gauge-invariant readings $f_i$ in the **whole** $\ell$-box,
$$
                  \frac{J^2}{r}\sum_i\|\Pi f_i\|_2^2\to0 .            \tag{6}
$$
Average (1), use Jensen for the square root and bound the scalar measures by the averages for the signed images. For each of the finitely many orientations these images remain orthonormal. Every limiting average in that orientation has finite fourth inverse moment by JM262 (1), after rescaling by the bounded positive ratio $\ell/m$. The same closed-set argument as above gives averaged mass $O(q^4)$ near zero in the cutoff upper limit. Send $q$ to zero after the cutoff limit. This proves (6) without requiring any one measurement algebra for the list. Equivalently for every $\epsilon>0$ the dimension of the spectral subspace $[\epsilon,\infty)$ of $J^2\Pi^*\Pi$ on the centered local space stays bounded, with $\Pi$ here restricted to that space. Otherwise one could take growing orthonormal lists inside that subspace. This permits a single scalar discrepancy as in (3).

## 5. Discrimination and decision

The two laws in the bit control of VG264 §5 pass the local triangular-discrimination budget and fail transfer. At fixed positive rate they cannot satisfy this entire family of Wilson estimates, because (3) would require positive mass below the rate. A distribution with $\sigma_*([0,q])=q^4$ near zero is gapless and also impossible at critical discrepancy. In contrast the shifted massless Gaussian of VG264 §5 has the right fluctuation scale. For a direct spectral comparison use a measure with density $2y$ on $(0,1)$. Its mass below $q$ is $q^2$, its return is $2[1-(1+t)e^{-t}]/t^2$, and the integral in (2) is $2/L^2-1/L^4$ for $L\ge1$. Replacing it by a fixed positive energy gives $O(L^{-4})$ for that integral. The spectral comparisons make no claim of Wilson realization.

The first checker trial used a static weight of $1/11$. Its attempted falsification of one-sided invariant subtraction was inconclusive, since the loose shell estimate still dominated the full finite grid. The checker now uses a static weight of $1/2$ on that example, where keeping the static contribution on the left alone must break the bound. All finite controls then passed.

The searches “Wilson invariant variance”, “Wilson gap infrared pole” and “Wilson rare spectral transfer” gave no corresponding default-branch code. Open-PR hits on the first were the previous open-gate work and a consolidation. Compare George Deligiannidis and Sergey Utev, [Lemma 2.3 and its proof](https://arxiv.org/pdf/1205.4172#page=4), on bounding the low-frequency mass from lower variance growth and an upper on the spectral distribution of a stationary sequence. Their one-dimensional partial sums and regularly varying envelopes are different. Here four-dimensional raw averages use a second Wilson comparison at the enlarged size, and the tail is summed against a positive reflected measure with the atom removed. No Tauberian theorem is imported.

**Decision.** At the critical amplitude in VG264 test a nonzero lower envelope in (3) for the scalar carried by rare readings, and bound the physical Wilson heat separately. For the fixed traceless class (5) already excludes this mechanism on the stated inputs. Neither the compact bound on the prescribed tuning, the removal of all such scalars, the total interacting identification nor an unconditional edge is proved.

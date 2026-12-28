# CR240b. Testing a bounded candidate with the same two times

28 December 2026 UTC. Continuation of [CR240](crit240.md), with its hypotheses and equation numbers, including [UV235](outside235.md)'s uniformity under invariant conditioning. Work on [MC239](match239.md)'s buffered space. Sections 1–3 below refer to CR240. No independent verification. The [exact finite test](project240.py) uses different rates on the visible sectors, opposite minority labels and a linear comparison that omits an invariant.

Still on UV235, let $\mathcal C$ be a unital real algebra of uniformly bounded local gauge-invariant families in fixed physical boxes, with bounds and boxes allowed to vary by family. Require closure under time reflection and fixed physical translations with lattice rounding. Let $W$ be the closed span of its representatives with strictly positive buffer, with a countable generating list of such representatives. It reduces time evolution. Include in $\mathcal C$ one calibrated mark $A$ as below. These are actual product and translation hypotheses, stronger than linear invariance of the candidate.

For (1) now allow **all** events and project off the candidate in the changed Gram form
$$
 [U,V]_m=E\big[(\theta U)(V-\tau_k V)\big].
$$
Here $\theta$ is time reflection in the plane, $\tau_k$ the forward shift, and the event is placed at distance $n/2$ from the plane. Use the same form for the Gram, the cross column and the tested diagonal. In particular the latter still uses only the lags $n,n+k$. Take the squared distance off the first $J$ columns by MC239 (1), discarding dependencies including the constant in the **limiting changed Gram**. Divide by the actual event mass, take the cutoff supremum, $\omega$ limit, $J\to\infty$, then supremum over $K$. Call the result $Z^W$. Empty prefixes are allowed. With $a=c_j e^{-4d/\ell_j}(1-e^{-t/\ell_j})$, decreasing the positive stage constant for smearing if needed,
$$
 \ker H\cap W^\perp\ne0\ \Longrightarrow\ Z^W\ge a/2,
 \qquad Z^W=0\ \Longleftrightarrow\ W=\mathcal H .                 \tag{4}
$$

**Calibration.** Take $A=F_m$ as in §2 if included, or a positive average of its point translates against a smooth unit-integral test in a sufficiently small fixed neighborhood, normalizing the finite sum to have mass one. Keep the same placement, now including the buffer $d$. The latter choice fits UV235 §3's algebra of smeared products including coordinate images. One may adjoin bounded scalar sequences and rounded translates, since their ultralimits or vanishing raw translation errors for the smeared tests leave the span unchanged. A countable generating list follows by fixed-stage uniform approximation with positive support margins. To see the conditional lower for the smeared choice, first omit the extra buffer $d$. The buffered point has a fixed margin $b_j>0$. On each conditioned law, moving it by at most $\eta m$ links changes its reflected vector by at most $C\eta/b_j$ by the cone displacement estimate of UV235 §3, since its raw bound is one. Choose $\eta$ before $d,t$ to retain a positive fraction of the original band norm, then apply the additional lag. Thus
$$
              b_m=\Pi\big((\theta A)(A-\tau_k A)\big)
              \ \ge\ a-o(1)\quad\text{almost surely}.             \tag{5}
$$
Indeed the conditional lower holds on every invariant event of positive probability with the same errors, so one can condition on any offending set.

**An event with a large residual.** The projected test dominates $Z$, since all cross entries on normalized rare events vanish at each fixed prefix by boundedness. Thus a missed rare invariant is handled by (2). For the other case, identify $P_0\mathcal H_b$ and $P_0 W$ isometrically with the closed spaces $L$ and $L_W$ generated respectively by $\Pi U$ for all bounded local families and those in $\mathcal C$, using raw inner products in the cutoff ultralimit. This follows by polarization of MT200 (6a), translating into the future first. Here $P_0$ projects onto $\ker H$. A missed invariant with nonzero bounded-span component forces $L_W\ne L$.

Both spaces are closed under multiplication of uniformly bounded elements and under clipping. For generators $\Pi U,\Pi V$, approximate the first by a fixed spatial grid average of $U$, multiply by $V$ and apply $\Pi$. This approximates the product in raw second norm by SH229 §3, using boundedness of $V$. The same argument with several averages gives all polynomials of finitely many generators. Uniform polynomial approximation now gives continuous functions on their bounded ranges, including clipping. Approximation in second norm followed by clipping gives the assertions for bounded elements. Here a bounded element of the closure with a common approximating bound can be represented by a sequence of invariant functions obeying that bound, by taking approximants increasingly slowly along $\omega$ as in MC239. In particular the orthogonal projection $P$ onto $L_W$ maps an indicator in $L$ into $[0,1]$ by the nearest-vector property and clipping.

Some invariant indicator $S$ belongs to $L$ and lies outside $L_W$. Indeed take a bounded generator outside $L_W$ and form levels at continuity points of its limiting distribution. These belong to $L$ by continuous approximation, and their span with constants approximates the generator. Set $c=PS$, choose a continuity point $u$ of the law of $c$ within $\delta$ of $1/2$, and put
$$
  D_1=1_{\{c\le u\}},\qquad T=S D_1+(1-S)(1-D_1).
$$
All these indicators can use exact invariant representatives at cutoff. Multiplication by $D_1\in L_W$ preserves $L_W$ by bounded approximation and commutes with $P$ by self-adjointness. Hence $PT=cD_1+(1-c)(1-D_1)\le1/2+\delta$. For $h=T-PT$ and $p=\lim_\omega E T$ we obtain
$$
        0<\|S-c\|^2=\|h\|^2=p-\|PT\|^2\ge(1/2-\delta)p.
$$

**The common multiplier.** The changed Gram extends positively to bounded invariant multiples of future readings. For simple invariant multipliers condition on their common finite partition and use positivity on each piece, then approximate in raw second norm. For each candidate column $G$,
$$
     \lim_\omega[hA,G]_m=0,\qquad
     \lim_\omega[hA,TA]_m=\lim_\omega[hA,hA]_m
                    =\lim_\omega E(h^2 b_m)\ge a\|h\|^2 .
$$
Indeed $\Pi((\theta A)(G-\tau_kG))$ and $b_m$ lie in $L_W$ by closure of the raw algebra, translating the whole product to the future before static projection. Thus $h$ is orthogonal to the first and to $(PT)b_m$. Reflection fixes all invariant multipliers. This gives a lower $a\|h\|^2$ on the squared residual of $TA$ at every fixed prefix by Cauchy. Each finite inverse is bounded along $\omega$ and no bound as $J$ grows is used.

Approximate $T$ in limiting raw norm arbitrarily closely by a local event in a sufficiently large fixed box. Indeed approximate by a finite sum of invariant projections in $L$, replace those by spatial averages, translate the whole sum into the box and threshold at $1/2$. Its mass tends to $p$ as the approximation improves. Multiplication by $A$ and projection in the changed Gram cost at most the raw norm error, uniformly in the prefix, since the form is contractive. Integrate the levels of $A$ inside that event as in §2, now after prefix projection. This proves $Z^W\ge a(1/2-\delta)$. Let $\delta$ decrease to zero.

Finally $Z^W=0$ implies $\mathcal R=0$ by (2). Every bounded local family is approximable by fixed finite sums of indicators in raw norm. Embed it with its original buffer inside a larger box. Its image under $e^{-dH}(I-e^{-tH})^{1/2}$ lies in $W$ by the zero projected test, since the changed Gram is the Gram after applying the square root. The multiplier is injective off $\ker H$ and $W$ reduces it. Hence $W$ contains the entire positive part, and the lower in (4) gives the kernel. Conversely totality implies zero by the slow-prefix argument of MC239 §2 applied in the changed Gram. Without product closure one could take a linear span containing every positive-energy state but omitting a nonconstant invariant. No test of time differences alone would see that omission. Neither a bound on $Z^W$ for the actual algebra nor simplicity inside it has been shown.


**Decision.** For the smeared algebra, seek vanishing after projection at one fixed pair before testing the internal spectrum. The changed Gram includes the cross terms with all retained columns. The same conclusion need not hold for a trial family lacking products. Neither the estimate for that algebra nor identification with a continuum Yang–Mills construction has been obtained.

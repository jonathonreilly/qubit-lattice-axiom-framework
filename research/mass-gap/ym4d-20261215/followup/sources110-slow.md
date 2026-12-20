# Round 110. What survives a second phase and a common conditioning

20 December 2026 UTC. Continue [round 109](sources109-slow.md) from bfb85494c. The two round 59 notes, scripts and outputs are present. Main rules at 8b11ae2bb. OpenAI GPT-6.3 Astra max, same-family arguments and adverse readings, no independent check or formal standing. No framework axiom, observation, numerical running or number-theory theorem enters the physics as a premise. Ordinary pure isotropic four-dimensional SU(2) Wilson model, probability Haar, action $\beta\sum_p(1-\operatorname{ReTr}U_p/2)$.

## 1. The positive spectrum if both low levels describe vacua

Here is a further consequence of [CY110](cylinder110.md) at ebe204005. Use **all** its component and matching hypotheses and the estimates of [MC107 §§1–3](match107x.md) and [MI107 §§1–2](mixtures107.md). At each coupling take the infinite-volume mixture first. Let $m=1/a\to\infty$ dyadically. At the same coupling use the full Perron-normalized periodic transfer $R$ on a separate spatial cube of even side $s$, $S=s/m\to\infty$, $B=2u$, $B/m\sim C_*\log S$. Assume along a subsequence of the match that for fixed $\alpha>0$,
$$
                     \operatorname{Tr}R^B\le 2+O(S^{-\alpha}).       \tag{1}
$$
Then **if the matched vacuum is nonsimple**, the positive spectrum is bounded below by $(3+\alpha)/C_*$. In particular, a nonzero matched projection in the open interval $(0,(3+\alpha)/C_*)$ suffices with (1) to give a simple vacuum. Regardless of simplicity the positive bound $3/C_*$ follows from MC107 and MI107. With simplicity the latter gives norm at most $e^{-3D/C_*}$ on the entire matched vacuum complement for every fixed $D>0$, including normalized survivors after arbitrary waits. No upper (1), calibration, total nontrivial match or witness is proved. The implications concern the matched space and do not identify every drifting sequence of cutoff vectors with a nonzero limiting vector.

**Two modes suffice for the static part.** Suppose the vacuum is nonsimple. CY110 §6 supplies two distinguishable components, on a further subsequence. Use its notation $d$, $r_k$, $\Pi$, $\phi_0,\phi_1$, where $\Pi$ projects on the first two modes. Equations (2),(5)–(9),(14), with (1) here replacing the superpolynomial allowance in (14), give
$$
  sd+1-r_1^s=O(e^{-cS}),\qquad
  \sum_{k\ge2} r_k^B=O(S^{-\alpha}),\qquad
  \big|\langle\phi_0,A\phi_1\rangle\big|
    +\big|\langle\phi_1,A\phi_0\rangle\big|=O(e^{-cS}) .            \tag{2}
$$
Here $A$ is any bounded real slab mark of modulus at most one in the boxes of CY110 §3. The last estimate holds in one common basis from CY110 §4. It also holds for the transpose. The letter $c$ may decrease by fixed factors.

Fix **any** component satisfying the inputs and take its [PE55 (2)](period55.md) unit root $\ell$ on one common inner box. Then
$$
             \min_{j=0,1,\ \sigma=\pm1}
                  \|\ell-\sigma\phi_j\|=O(e^{-c'S}).               \tag{3}
$$
Indeed $\|(I-\Pi)\ell\|^2\le(1-e^{-d})/(1-r_2)=O(md)$ by CY110 (5). Write $a_j=\langle\ell,\phi_j\rangle$. Take the single bounded symmetrized distinguishing reading of CY110 §2 and its transfer $F$ with padding to width $w=O(m)$. Its two low diagonal entries differ by at least $\delta/2$ eventually. They agree with the layer average entries by the translation conclusion of CY110 §5. Place this reading in the inner box. Compare its mean and reflected return at $n=\lfloor m\exp(cS/4)\rfloor$ by the PE55 endpoint comparison of CY110 §6. Both errors are exponentially small since $(n+2w)d$ is. On the component the return differs from the mean squared by $O((1+n/w)^{-2})$ by MA63 (2). In the finite comparison, $R^n$ differs exponentially little in norm from $\Pi$ by (2), $r_2^m\le e^{-c_0}$ and $n(1-r_1)=O(nd)$. Hence the mean and return are respectively
$$
       \sum_j a_j^2 F_{jj}+O(e^{-c'S}),\qquad
       \sum_j a_j^2 F_{jj}^2+O(e^{-c'S}).
$$
Subtract the square of the first. The separation forces $a_0^2a_1^2=O(e^{-c'S})$, proving (3) after decreasing the exponent. The long wait occurs inside a fixed-cutoff comparison, with no assertion of matching at that wait.

**The cost of an entire outcome alphabet.** Use one MC107 sign array of width $w'=O(m)$ and spatial extent at most $s/64+O(m)$, translated into the same inner box. The array and its reflected copy have independent private coins. Use the notation of PE55 (5),
$$
 f_a=K_a\ell,\quad g=R^{w'}\ell=\sum_a f_a,\quad
 q_a=\langle f_a,g\rangle/\|g\|^2,\qquad Q_{ab}=\langle f_a,R^u f_b\rangle.
$$
Here $K_a$ is the transfer weighted by the conditional probability of outcome $a$. Omit zero columns. The true joint probability table in the component is within $O(e^{-c'S})$ in entrywise sum norm of $Q$ by PE55 (2) at $2w'+u$, using the two endpoint root errors. The reference $q$ need not be the true marginal.

Choose the sign of $\phi_j$ in (3) to approximate $\ell$. Then
$$
  \sum_a|\langle\phi_{1-j},f_a\rangle|
       +\sum_a|\langle\phi_j,f_a\rangle-q_a|=O(e^{-c'S}).
$$
For the first sum choose signs of the individual terms. Their signed operator sum is a single mark bounded by one on the same slab, so use (2),(3). For the second use the same sign choice argument and $\|g/\|g\|^2-\phi_j\|=O(e^{-c'S})$. This is why a bound for a list of individual outcomes would not suffice. Also $R^u$ on the low plane differs exponentially little from the identity. Thus the true joint law is within $O(e^{-c'S})$ of the **signed** table
$$
          D_{ab}=q_a q_b+H_{ab},\qquad
          H_{ab}=\langle f_a,(I-\Pi)R^u f_b\rangle,
          \qquad \sum_{ab}\frac{|H_{ab}|^2}{q_a q_b}=O(S^{-\alpha}).   \tag{4}
$$
For the last assertion the column operator with columns $f_a/\sqrt{q_a}$ has norm at most $\|g\|\le1$ by pointwise Cauchy with probabilities $f_a/g$ and integration, as in PE55 (6). Apply the Hilbert–Schmidt ideal inequality and (2) with $2u=B$.

Replace negative entries of $D$ by zero and normalize. The total mass before normalization differs from one by $O(e^{-c'S})$ since the true law is nonnegative. Clipping only decreases the squared distance in (4) to $q\otimes q$. After normalizing, the squared distance is still $O(S^{-\alpha})$ by the triangle inequality. The resulting probability has mutual information at most its divergence to $q\otimes q$, bounded by this squared distance by $\log x\le x-1$. It remains exponentially close in variation to the true table. On an alphabet of size $k$ a variation error $\epsilon$ changes entropy by at most $h_2(\epsilon)+\epsilon\log k$ with binary entropy $h_2$. Couple equal outcomes with the common mass, then condition on agreement to bound both conditional entropies. Apply this on the joint and both marginal alphabets, whose log sizes are $O(S^3)$. We obtain $I_t=O(S^{-\alpha})$ in each component, uniformly. No inverse bound on rare $q_a$ or conditional mutual information comparison was assumed.

Keep MC107 (2)–(5) unchanged for the spatial prediction error $\mathcal D=o(N)$ since $G_s(B)=O(1)$. In its equation (7) the last term now vanishes for every $E<(3+\alpha)/C_*$ since $N\asymp(S/\log S)^3$. First use bounded readings, then the clipping and integrated positive-band argument of MI107 with uniformly integrable raw squares. Pass to the same matched fixed-delay limits and use totality. This proves the implication. It is consistent with a static doublet alone and with a static doublet tensored with massive oscillators. The latter, at mass $\mu$, contributes at least order $(S/\log S)^3 e^{-\mu B/m}$ to log heat above the doublet by counting momenta of size at most $m/B$. Hence it fails (1) if $\mu C_*<3+\alpha$. The massless Bose field with the zero oscillator removed violates even the growing allowance of [GA30](activation30.md#limits-and-discrimination).

**A further test on the actual Wilson model.** Under (1) and two uniformly distinguishable components as in CY110 the two-step decrease obeys
$$
 G_s(B)-G_s(B+2)\le 1-r_1^2+\sum_{k\ge2}r_k^B
                \le C e^{-c S} + (\operatorname{Tr}R^B-2)_+ .       \tag{5}
$$
Use the log ratio bounded by the trace difference, then $1-r_1^B\le 1-r_1^s$ eventually. Consequently even without a motion witness, the exact cap $\operatorname{Tr}R^B\le2$ forces simplicity under the additional [LC66 (1)–(2)](local66.md) inputs if its probe length $q$ (called $m$ there) and radius $R_*$ satisfy $s,B\ge C R_*$, $B/q=o(S)$ and $\log B=o(S)$. Its finite lower $c s^3 (B R_*^3)^{-1}e^{-CB/q}$ then exceeds the right side of (5). This is an optional relation between the spatial growth and the probe scale. It does not prove the cap on those large sides.

## 2. Combine the tensor and simultaneous angular estimates

On the finite circles of [OP110 (1)–(3)](tensor110.md) take **one** ordinary period-$B$ row. In the addressing scheme of [SH110 §4](shear110.md) follow that row, with geometric bisection to deterministic width $u_0$ throughout instead of randomized medians. Ignore empty children. Both opposite rows of a fresh period-$2B$ circle are restricted to the same prior address when forming its population table $Q$. At each binary split put
$$
 q=Q_{00}+Q_{01},\quad z=\det Q,\quad
 \Lambda=\sqrt{Q_{00}}+\sqrt{Q_{11}}
       =\sqrt{q^2+z}+\sqrt{(1-q)^2+z}.
$$
Then $1\le\Lambda\le\sqrt2$ by the common posterior and Cauchy. Use factor one at a deterministic split. From the diagonal identity in [CP110 (1)](period110.md), $\sum p_b\sqrt{c_{vb}}=\sqrt{c_v}\Lambda$ where $p_b$ are **ordinary** probabilities and $c_v$ is the conditional purity. Thus $\sqrt{c_v}$ times the product of preceding $\Lambda^{-1}$ is a bounded martingale with initial value $e^{-\Delta/2}$. There is no separate marginal-change term.

Using the notation of SH110 and retaining only factors on the remaining inputs **after** all the output groups,
$$
 0\le E_\nu\prod_{\rm rem}\Lambda^{-1}-e^{-\Delta/2}
          \le C(V/M)\delta^2+C\beta NM u_0(1+\beta N).              \tag{6}
$$
Indeed the group comparison gives $q_b\asymp p_b$ and $z\le h$ there, so $\Lambda-1\le z/(2q(1-q))\le C h/[p(1-p)]$. The potential in SH110 (6) has expected gain exactly $\|r_E\|^2h/[p(1-p)]$ under this ordinary path, by the zero weighted increment. Thus the omitted product costs at most the first term by telescoping. The second bounds $E_\nu(1-\sqrt{c_{\rm end}})\le E_\nu d_{\rm end}/2$ by the polar seam estimate in SH110, **without** the change-of-law factor. In particular widths inverse polynomial in $\beta,N,M,1/\tau$ suffice for this term to be below $\tau$. A remaining factor need not be near one even if nearly all factors have been removed. The hidden circular sign in SH110 §4 gives exactly this failure.

## 3. Decisions, limits and next estimates

* **Prioritize (6) at the remaining angles.** The common-restriction calculations [SH110](shear110.md) at 93fe71c9 and [OP110](tensor110.md) at 5fa533ca remove the need for bounds on most angles on the stated logarithmic running. Check (6) at the first shared input after one full block, conditioning on its whole measured sum. Do not reuse the preconditioning product density of SH110 (4). For (1), a lower on the retained product expectation by $1/\sqrt 2-O(S^{-\alpha})$ with both errors of order $S^{-\alpha}$ suffices by $G_s(B)\le\Delta$. For a direct loss on the entire **cutoff** complement after every wait, target the inverse-power purity deficit of OP110 (12). A vanishing fraction of unread coordinates can carry a hidden arbitrarily slow mode. Neither test is proved.
* **Retain the signed whole-link comparison.** [CP110 (2)–(4)](period110.md) at d53be476 controls tails by four-direction replication and eliminates $s^2+s+1$ ordered wraps at its stated cost. No conclusion follows for the remaining triangular links by replacing their readings with the uniform wrap law. Estimate their integrated diagonal minus the reference mass on the same imposed prefixes at physical separation. The two procedures are different orders of conditioning. Their savings cannot simply be added.
* **Keep the independent vacuum route.** [NS110](neutral110.md) at 0c4fb796 and [NS110a](neutral110full.md) at f7b076b2 successively reduce the required symmetry sectors to the single neutral scalar via eight matched marginals. Next estimate $g_0$ against the pressure defect on the same spatial side. Test the median in NS110a §4 for a nonstatic product on that same running. For (1) test a buffered positive spectral band below $(3+\alpha)/C_*$ by matched fixed-delay readings. A difference at two delays alone need not place the mass in this band. The nonstatic test suffices at the sharper CY110 (3) cap.
* **Check before building.** Reconstruct independently the PE55 history extension, four-axis cell comparison, rotated trace estimates, control of signed outcomes before taking absolute endpoints, and the componentwise use of MC107. Verify the order of the two arc laws and the polar seams in (6). [Finite controls](edge110.py) and [output](EDGE110.txt) concern weighted clipping, the square-root factors and (5). Scripts linked from the separate notes test their local calculations. None certifies an asymptotic bound.

[OP110 §5](tensor110.md) continues the five OpenAI primary TeX readings on Euclidean, arithmetic, adelic and simultaneous comparison and the Dedekind application. Separately [CP110 §6](period110.md) records the original Alpöge outline, the November tower and period mirror, and the distinct December Alpöge–Anonymous–Claude project-zeros distribution and mirror, with exact locations and unproved inputs. No archive comparison or Lean replay. Neither line supplies an estimate on Wilson dynamics. The targeted main and open-PR searches for Wilson purity, transfer and phase multiplicity furnished no matching bound used here. The added primary mathematical comparisons and their limitations are in those sections and CY110 §7. Neither the supplied SU(2) mass gap with a nontrivial total construction nor the full general-group problem is solved.

# RT102. What kind of tail could sustain a positive residual?

20 December 2026 UTC. Same-family working proof. No independent or formal verification, framework or empirical premise. Use the ordinary four-dimensional pure isotropic Wilson SU(2) model with probability Haar and exponent $\beta$ times each plaquette half trace, at **fixed** $0<\beta<\infty$. This is an obstruction to residual information from a posterior tail of zero spatial entropy rate. It allows nontrivial phases and even nontrivial conditional tails.

## 1. Statement

Use [SD101](locality101.md)'s even spatial side $s\ge8$, $V=s^3$, even period $B=2d\ge12$, normalized log heat $h_B=\log\operatorname{Tr}(T/\|T\|)^B$, and the Gaussian readings $G,Z$ on opposite seams. Use $u=0$. On each seam use its first row as the frame, transport the second row back by the joining time links and add fresh independent Gaussian noises, without any common transport through the intervening history. Take **any** subsequence $s,B\to\infty$ converging locally about the $Z$ seam to a law $\mu$. Such subsequences exist by compactness of the link group. Every such limit is translation invariant and satisfies the infinite Wilson Gibbs specification by continuity of each finite conditional kernel. In particular one can take a diagonal sequence for the upper spatial limit followed by increasing period. The statements below apply to each resulting law separately.

On this limit use the true seam, transported to its first row, with its independent Gaussian noises. Index its positive edges by $(x,i)\in\mathbb Z^3\times\{1,2,3\}$. Let $Y_q$ disclose independently each $Z_e$ with probability $q$, including the mask, and $Y_q^{-i}$ do the same **except** at $e=(0,i)$, with no flag there. Let $\mathcal B_n$ be the raw four-dimensional link exterior of the radius $n$ box about the origin. Use completed sigma fields and define
$$
 \mathcal R_q=\bigcap_n(\mathcal B_n\vee\sigma(Y_q)),\qquad
 \mathcal R_q^{-i}=\bigcap_n(\mathcal B_n\vee\sigma(Y_q^{-i})).
$$
These are intersections **after** adjoining the observations. For a finite-valued variable $W\in\mathcal R_q$, write $W_Q$ for its spatial translates over a finite cube $Q$. Put
$$
 H_*(q)=\sup_W\lim_{L\to\infty}|Q_L|^{-1}
           H(W_{Q_L}\mid Y_q),\qquad Q_L=[0,L)^3\cap\mathbb Z^3 .
$$
The limit exists by conditional subadditivity and spatial stationarity, tiling by fixed smaller cubes with bounded entropy on the fringe. Natural logs are used. No bound on the alphabet is imposed across the supremum.

For every integer $m\ge1$,
$$
 \boxed{\quad
 \limsup \frac{h_B}{V}\le \limsup\frac{I(G;Z)}{V}
 \le \frac{6\log(1+\beta)}{m}+\sum_{j=1}^{m-1} H_*(j/m).
 \quad}                                                          \tag{1}
$$
Thus zero **relative spatial entropy rate** for just the rational masks below one suffices. The endpoint $q=0$ is unnecessary. Separately [ET54 (1)](tail54.md) implies $H_*(0)=0$, since each finite partition of the unconditioned tail then has spatially constant translates. A positive residual $r$ would force some rational $0<q<1$ with $H_*(q)\ge r/[2(m-1)]$ for $m=\lceil12\log(1+\beta)/r\rceil$, at the same local limit. This requires substantially more than a choice of finitely many global signs. The normalization uses three spatial dimensions.

## 2. A local upper allowing all earlier omissions

Let $a_i(q),b_i(q)$ be the differential entropies of $Z_{0,i}$ conditional on $Y_q^{-i},\mathcal R_q^{-i}$ respectively, in each case minus the entropy of its independent Gaussian noise. Write $a,b$ for sums over $i$. Then $0\le b_i\le a_i\le2\beta$ by conditioning down from the signal and the bounded-mean Gaussian capacity estimate. Both functions decrease weakly in $q$. Indeed a thinner list is obtained from a thicker one by independent flags. For the tail assertion, adjoining independent flags commutes with a decreasing intersection in this instance. Test the projections on products of a function of the original experiment with a function of the independent flags. They factor at every radius, so the reverse martingale limit factors too and the products span a dense subspace. Dropping independent flags from the full conditioning does not change the entropy.

On the finite circle put $F(p)=I(G;Z\mid M_p)$ as in [EC102 (1)](criticism102.md), where $M_p$ contains the flags and retained readings at omission probability $p=1-q$. Then
$$
 \limsup V^{-1}F'(1-q)\le a(q)-b(q),\qquad
 \limsup V^{-1} I(G;Z)\le \int_0^1(a-b)(q)\,dq.                    \tag{2}
$$
In fact the contribution of orientation $i$ to the finite derivative per site is the conditional entropy given all the other sampled entries minus that with $G$ adjoined. For an upper on the first entropy retain just a fixed finite neighborhood of earlier entries. Local convergence applies, and then enlarging the neighborhood gives $a_i$ after subtracting noise. For a lower on the second give **also** the entire raw exterior at fixed radius $n$. For $d$ large, given that exterior the distant channel is extraneous. Any observation whose raw support misses the interior is likewise extraneous by independent masks and noises. The remaining inputs consist of the finite conditional Wilson law with its boundary, and the finitely many readings touching its interior, still excluding the tested entry. Their averaged conditional entropy converges to the corresponding one under $\mu$. This is where actual spatial locality enters.

For detail, all the finite likelihoods are continuous integrals against compact Haar with a positive denominator. For a fixed list in noise units the mixture densities of any new reading are bounded above and below by the extrema of a unit Gaussian density translated through a ball of radius $2\sqrt\beta$. Absolute logs are bounded by $C_\beta(1+|z|^2)$ and the upper envelope has Gaussian tails. These bounds justify integration and convergence, also for a finite list of other readings and for any converging sequence of boundary values. Conditional densities are projections of the Gaussian kernel of the tested signal because its own noise is unused. Forward or reverse martingale convergence and the same envelopes give the entropy limits on growing the boxes. For the second entropy these limits give $b_i$ precisely, without exchanging the join and intersection. Integrating by reverse Fatou using $0\le F'/V\le6\beta$ proves (2).

## 3. An information price for the relative tail

For $0\le q_0<q_1\le1$,
$$
             \sum_i\int_{q_0}^{q_1}
                  [a_i(t)-b_i(q_0)]_+\,dt\le H_*(q_0).             \tag{3}
$$
For each $i$ take a finite $W^i\in\mathcal R_{q_0}^{-i}$ such that conditioning on $Y_{q_0}^{-i},W^i$ gives noise-subtracted entropy at most $b_i(q_0)+\epsilon$. Finite partitions suffice by approximating the conditional densities, or by increasing finite partitions of the countably generated probability algebra of the subfield modulo null sets. The underlying $L^2$ is separable. Use the same masks for every test and set $W=(W^1,W^2,W^3)$. Each component omits its own flag, so is independent of that flag jointly with the raw field, all noises and the other flags. All its translates belong to the full relative tail.

Condition on $Y_{q_0}$ and independent uniform clocks for all links. In $Q_L$ restore the omitted readings in increasing clock order up to time $(q_1-q_0)/(1-q_0)$. The sum of the conditional information gains about $W_{Q_L}$ is at most $H(W_{Q_L}\mid Y_{q_0})$. Given that the tested edge was initially omitted and has clock $v$, write $t=q_0+(1-q_0)v$. In the **first** entropy of its gain give also all earlier restorations outside the cube. This only lowers the entropy. The entire list away from the tested edge now has the independent mask at $t$. The refinements by initial flags and clock values are ancillary given that list for predicting $Z_e$. Thus this entropy is bounded below by $a_i(t)$ plus noise entropy, on averaging conditionally on the prescribed flag and clock.

In the **second** entropy discard all data except the translated $W^i$ and the initial observations away from that edge. The stated independence of its own flag and of the new clocks gives the upper bound $b_i(q_0)+\epsilon$ plus noise entropy. The gain is also nonnegative. The omission probability times the clock differential is $(1-q_0)dv=dt$. Summing over all three orientations and the cube proves (3) upon taking the volume limit and then $\epsilon\downarrow0$. This argument charges one common array of translates. Independently resampling the hidden field at each disclosure would not imply (3).

On the first interval pay $[6\log(1+\beta)-b(1/m)]/m$ by the sharper capacity below and monotonicity. On each subsequent interval $[j/m,(j+1)/m]$ use (3) and bound the integral of $b(j/m)-b(t)$ by the endpoint drop divided by $m$. The subsequent drops telescope to at most $b(1/m)$. Equations (2) and [ES100 (1)](entropy100.md) give (1).

## 4. The information must reach the time boundaries

Let $C_t$ consist of the two complete raw spatial rows at times $-t,t$ about the seam at $0,1$. For every finite $W\in\mathcal R_q$,
$$
 \lim_{t\to\infty}\lim_{L\to\infty}
 |Q_L|^{-1} H(W_{Q_L}\mid Y_q,C_t)=0.                              \tag{4}
$$
Here the inner limit exists as before. In particular if (1) forces a positive-entropy witness, its **same** positive conditional information rate with these caps persists as $t\to\infty$. There is no estimate at a volume-dependent $t$ here.

For any $\epsilon>0$ approximate $W$ by a function of $Y_q$ and the raw links of a fixed box of radius $r$, with conditional entropy of the true symbol given the approximation below $\epsilon$. This follows by martingale convergence and the finite alphabet, since $W$ is measurable in the raw field and $Y_q$. For fixed $t>r+3$ put the translated approximants in a spatial prism padded by $r+3$ around $Q_L$, between times $-t,t$. Use as interior the spatial links with bases there at strictly intermediate times and temporal links based there from $-t$ through $t-1$. Write $X$ for them and $O$ for the remaining raw variables off the caps. The list $W_{Q_L}$ is measurable in $O,C_t,Y_q$ by the definition of the tail, taking a large enough exterior for each translate. Hence
$$
 H(W_{Q_L}\mid Y_q,C_t)\le |Q_L|\epsilon+I(X;O\mid Y_q,C_t).
$$

In the conditional Gibbs kernel of $X$ given $O,C_t,Y_q$ remove the interactions involving $O$. Given the caps these are confined to the spatial sides. There are $O(t(L+2r+6)^2)$ crossing plaquettes. The likelihoods of retained observations meeting both regions also cost at most $C_\beta(1+|Z_e|)$ in log oscillation each by the bounded signal. There are $O((L+2r+6)^2)$ such edges. Indeed each signal uses just the two spatial links and two temporal links of its face. The conditional kernel formula follows by first conditioning on all exterior links and then on the finitely many readings involving $X$. The others are extraneous given that exterior. The normalized deleted comparison is a channel of $C_t,Y_q$ alone, so the information is at most the expected divergence to it. This divergence costs at most the sum of log oscillations, of mean $O_\beta(t(L+2r+6)^2)$. Divide by $|Q_L|$, take $L$ large first, then $t$ large and $\epsilon$ small. This proves (4) without any identification of the raw time tail with a half-space limit given pins.

The required entropy cannot be confined to an isolated disclosure probability. For $0\le q<q'\le1$,
$$
                    H_*(q')\ge H_*(q)-6\beta(q'-q).                 \tag{5}
$$
Indeed couple the reveals by independent additional flags on the missing links. First give only the additional flags and new observations inside $Q_L$. Their information about $W_{Q_L}$ given $Y_q$ is at most $6\beta(q'-q)|Q_L|$, since the new flags are independent and each restored reading costs at most $2\beta$ by comparison with pure noise. Given the raw field and $Y_q$, the unused noises are independent of the whole list of tail symbols.

The limiting conditional entropy rate is unchanged if one gives these extra disclosures on the **whole** lattice. To see this, conditioning on the full list only decreases the entropy. For the other direction tile $Q_L$ by cubes of fixed side $l$, discard the fringe at bounded alphabet cost and, on each cube, keep only extra disclosures in its fixed radius-$r$ enlargement. Ignore cubes whose enlargements leave $Q_L$, at a further vanishing fraction. Subadditivity gives an upper per site equal in the limit superior to at most the corresponding single-cube upper divided by $l^3$. Send $r\to\infty$ by martingale convergence, then $l\to\infty$. This proves the equality of rates.

Finally generate the same two nested lists by thinning $Y_{q'}$ with independent flags $V'$ at probability $q/q'$ of retention. Conditioning on $Y_{q'},V'$ has the same entropy cost as giving both lists, since unused flags are independent. The independent-factor argument of §2 gives $W\in\mathcal R_{q'}\vee\sigma(V')$. For arbitrary $\epsilon>0$ choose a finite partition $W'\in\mathcal R_{q'}$ such that $H(W\mid W',V')<\epsilon$. All translates use the same $W'$ rule. By the chain rule,
$$
 H(W_{Q_L}\mid Y_{q'},V')\le H(W'_{Q_L}\mid Y_{q'})+|Q_L|\epsilon.
$$
This proves (5) by taking the limits and supremum. In particular it suffices to rule out positive relative entropy on a dense set of mask densities below one.

In fact the same prism with the caps **outside** the conditioning gives $H_*(q)\le 12\beta$. In the bound for $I(X;O,C_t\mid Y_q)$ delete also the faces meeting a cap and the interior. There are at most $6(L+2r+6)^3+O((L+2r+6)^2)$ additional temporal faces, three per site on each end, of oscillation $2\beta$ each. The seam has no contact with the caps for this choice of $t$. Use the same limits. This also explains why this upper does not vanish.

Set $r=\limsup h_B/V$ along the subsequence. Then
$$
                         \int_0^1 H_*(q)\,dq\ge r^2/[12\log(1+\beta)].       \tag{6}
$$
Indeed $H_*(q)+6\beta q$ is monotone by (5), so measurable. Here is the sharper capacity used in (6). In noise units each four-coordinate mixture has second moment at most $4(1+\beta)$. Comparison with the centered Gaussian of covariance $(1+\beta)I$ bounds its excess entropy by $c=2\log(1+\beta)$. Thus $a_i,b_i$ take values in $[0,c]$.

Take $q_1=1$ in (3) and integrate its lower bound in $q_0$. At height $y$ let $A_i(y)$ be the length of $\{t:a_i(t)>y\}$ and $B_i(y)$ that of $\{q:b_i(q)\ge y\}$. Both sets are initial intervals up to endpoints. The region $q<t$ and $b_i(q)<y<a_i(t)$ therefore has area $[A_i(y)-B_i(y)]_+^2/2$. Integrating first in $y$ recovers the positive part in (3), so
$$
 \int_0^1 H_*(q)\,dq \ge \frac12\sum_i\int_0^c[A_i(y)-B_i(y)]_+^2\,dy
 \ge \frac{1}{6c}\left(\int_0^1(a-b)(t)\,dt\right)^2 .
$$
The last step is Cauchy on three intervals, using the layer integral for the signed difference. Equation (2) now proves (6). Thus even a null family of exceptional mask densities with positive relative entropy would be insufficient.

## 5. Tests and decision

In the control with independent fair signs at spatial sites copied unchanged to every time, take the noisy scalar readings of each sign through independent Gaussian noise on the central plane. The unconditioned raw tail contains every sign. In one orientation $a(q)$ is the single-channel information $c>0$ and $b(q)=0$, and the sign array has residual entropy rate $\log 2-qc$. The restoration price on $[q,1]$ is exactly $(1-q)c$. In contrast one shared fair sign has zero spatial entropy rate, even as larger boxes decode it with vanishing error. Any fixed positive mask density recovers it from the infinite observation by the law of large numbers. Both tests violate raw Wilson hypotheses. They distinguish a phase from a translated family with positive entropy. A single hidden level of physical energy $L_{\rm phys}^{-2}$ can pass zero density and have normalized return tending to one at every fixed physical increment after every wait. The entire zero-mode-removed massless Bose gas violates [GA30](activation30.md) at $aB\sim C_*\log L_{\rm phys}$ since at least $c(L_{\rm phys}/\log L_{\rm phys})^3$ modes contribute order one to log heat. No physical rate or matching is proved.

The next target is an upper on the information per site in (4) carried by the two complete rows **given the mask and retained readings**, for finite translated symbols of the posterior tail. An upper tending to zero for every such symbol at each rational density and each local limit would suffice by (1). A bound for phase symbols alone would miss the necessary positive entropy. The prism proof eliminates the spatial sides at fixed $t$. Dropping the caps as if they were also lower-dimensional would lose the volume order of the question.

Compare [ET54](tail54.md), [the exact-site work](sources90.md), [the fixed-width strip decision](sources92.md) and [the new threshold](criticism102.md). The local reduction (2) is related to the earlier relative-tail test with exact observations. The rate price (3) uses the independent Gaussian omissions themselves. Patrick Rebeschini and Ramon van Handel, [Phase Transitions in Nonlinear Filtering](https://arxiv.org/pdf/1401.6450), Proposition 4.7 and its entropy argument on pp. 24–26, Proposition 5.7 and proof on pp. 35–36, and §5.3, distinguish prediction from extremality after conditioning. Their posterior specification weights an interior kernel by its incident likelihoods. Their Theorem 5.12 requires monotonicity and uniqueness for a binary model. We use neither a monotonicity assumption on SU(2) nor an exchange of decreasing intersections with a fixed observation field. The extra independent flags above are a separate product factor. The precision and flag experiments use a single Wilson history and separate Gaussian noises, without any iid hypothesis on its links.

[Exact finite checks](tail102.py) and [output](TAIL102.txt) exercise the interpolation under conditioning and the linear cost of the time boundaries. They do not check an infinite Gibbs limit.

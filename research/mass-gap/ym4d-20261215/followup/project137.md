# NP137. Direct neutral forecasts and transfer of the Wilson prefix

21 December 2026 UTC. Working arguments for ordinary four-dimensional isotropic Wilson SU(2), probability Haar, face cost $\beta(1-\operatorname{ReTr} U_p/2)$. Use [SP136](slope136.md)'s full transfer $R$ including both spatial halves, temporal link integrations and gauge projection, divided by its own Perron top. We weaken the required estimate for **the same** forecasts of [FP136](prefix136.md) and give a second test that can use ten times the period at the same side in [J9](joint9.md). The second test has different forecasts. Neither smallness assertion is established. The physical implication retains the inputs of SP136, including the limits and matching caveats there.

## 1. Two orders of averaging

At even side $s$, $8\mid M$, put $K=R^{M/2}$, $J=P_0K$ with $P_0$ the average of the eight flat spatial center flips, $Z=\operatorname{Tr}K^2$, $Z_0=\operatorname{Tr}J^2$. Write $k_a=K(S_a x,y)$ and $g=8$. Consider the following probability densities of two antipodal spatial rows:
$$
 A(x,y)=\frac{\sum_a k_a^2}{gZ},\qquad
 P(x,y)=\frac{J(x,y)^2}{Z_0},\qquad J(x,y)=\frac1g\sum_a k_a .
$$
$A$ is precisely [CB136](blind136.md). $P$ uses one flat average **on each arc**. The kernel $J$ is nonnegative pointwise and as an operator and has norm one. The ordinary Perron vector is flip invariant by uniqueness at finite volume. The projectors commute with the transfer. In particular $Z_0=\operatorname{Tr}P_0 R^M$ and $1\le Z/Z_0\le g$, the last upper following by keeping the diagonal terms in $J^2$ pointwise before integration. The marginal of $P$ is the diagonal of the operator $J^2$ divided by $Z_0$.

For $F=A$ or $P$, put $H=F_X\otimes F_Y$ using its **own** marginals. Use [ST134 §1](stopped134.md)'s $v_i=\int(f_i-h_i)^2/[2(f_i+h_i)]$ and $C_F=E_F[1\wedge\sum v_i]$. Reveal all of $X$, then each link of $Y$ successively in the same order under both laws. Keep every prior pin. We obtain
$$
 \begin{split}
  C_A\le 1/1600 &\ \Longrightarrow\ \theta(10M;s^3)<1/4,\\
  C_P\le 1/45   &\ \Longrightarrow\ \theta(M;s^3)<1/4.                  \tag{1}
 \end{split}
$$
The two numerical tolerances apply to different tests. For instance the finite transfer in the [diagnostic](project137.py) has $C_A>0.007$ and $C_P<0.003$. Even with $Z_0=1$ a charged eigendirection of variable magnitude can make $C_A$ positive. Take the same example with $r=0$ and $0<c<1/2$. Its neutral transfer is rank one, while the extra term of $A$ before normalization is $4c^8 1_{x=y=1}$ in the two binary coordinates, so $A$ is dependent.

## 2. A decreasing weight for the clipped sum

Set $z=H_{<i}/F_{<i}$, initially one, $z'=zh_i/f_i$, $t=1$ or $1/2$, and
$$
 b(z)=1+\frac{(1+t)(z-1)}{2(z+t)},\quad B=(3+t)/2-b(0),\quad
 d=(1+t)^2/t,\qquad L_t=\frac d{1-\exp(-d/B)}.
$$
We have $0\le b-b(0)\le B$, and $b(z)\le\sqrt z$ by the numerator $(\sqrt z-1)^2(2\sqrt z+1-t)$ over $2(z+t)$. The shift by $b(0)$ matters because $b(0)=-1/2$ at $t=1/2$. At fixed history the expected drop is
$$
 b(z)-E_{f_i} b(z')
   =\frac{(1+t)^2 z^2}{2(z+t)^2}\int\frac{(h_i-f_i)^2}{zh_i+tf_i}
   \le d v_i.
$$
Indeed $z^2/(z+t)^2$ times $\max(1/z,1/t)$ is at most $1/t$. Let $c$ be the clipped sum so far and $c'=1\wedge(c+v_i)$, predictable at this step. Set
$$
 S(c)=\frac{e^{d/B}-e^{dc/B}}{e^{d/B}-1}.
$$
The expected drop of $S(c)(b(z)-b(0))$ is at most
$$
 d S(c')v_i+B(S(c)-S(c'))\le L_t(c'-c).
$$
Replace $v_i$ by $c'-c$ exactly in the first term since at clipping its coefficient vanishes. Use concavity of $S$ and $d S-BS'=L_t$. The weighted final value is bounded above by $b-b(0)$. Telescoping and using $E_F z_{\rm end}=1$ yields
$$
 1-\int\sqrt{FH}\le 1-E_F b(z_{\rm end})=
 E_F\frac{(z_{\rm end}-1)^2}{2(z_{\rm end}+t)}
 \le L_t C_F,\qquad
 \|F-H\|_1^2\le 2(1+t)L_t C_F .                                   \tag{2}
$$

For $P$, the affinity is at most $Z_0^{-1/2}$ by pairing $J$ with the two unit marginal roots. Here $L_1=4/(1-e^{-2})$ and $(1-L_1/45)^2>4/5$. This gives the second line of (1). For $A$, CB136 (1)–(2) give $Z\le8/(\int\sqrt{AH})^2$ and $4\lambda^2/(1+\lambda)^2\le Z\|A-H\|_1$ for every neutral excited eigenvalue of $K$. These latter estimates include states of arbitrarily small support.
At $t=1/2$ one has $L_t=(9/2)/(1-e^{-2})$. At $C_A\le1/1600$ this gives $\|A-H\|_1<1/10$, $Z<8.06$, hence $2\lambda/(1+\lambda)<9/10$, $\lambda<9/11$. Summing $\lambda^{20}$ gives at most $8.06(9/11)^{18}<1/4$.

## 3. An ordinary half of the Wilson circle suffices for local estimates

Place $Y$ at time zero and $X$ at $M/2$. Realize $P$ with the two averaging seams strictly outside the half-circle $[-M/4,M/4]$, one on each side of $X$. Such a seam just applies a spatial flip in the kernel composition at its cut. Conditional on the resulting two seam labels, the weights away from both cuts are unchanged. Denote the full ordinary law by $Q$ and use $P$ also for this extension of the projected law. For the entire central half with endpoints $a,b$ one has
$$
 \frac{dP_{\rm half}}{dQ_{\rm half}}
    =\frac Z{Z_0}\frac{J(a,b)}{K(a,b)},\qquad
 E_{Q_{\rm half}}\left(\frac{dP_{\rm half}}{dQ_{\rm half}}\right)^2
    =Z/Z_0\le 8 .                                                     \tag{3}
$$
Indeed integration of the complementary arc composes the two projectors to one. The ordinary endpoint density is $K(a,b)^2/Z$. This is an exact second moment even though the individual likelihood ratio need not be bounded. For a **single row** the likelihood ratio is bounded by eight, by the diagonal kernel inequality $0\le P_0 R^M\le R^M$ in operator order or by averaging the squares in the diagonal composition.

Here is a consequence for the actual signed link costs on the **same** order as FP136. Use the sizes and local inputs of FP136 (1), $R_*= \lfloor\beta^{1/8}/\log(2\beta)\rfloor$, $l=\max(b,\lceil\log(2\beta)\rceil)$ and the initial set $I$ of that statement. For $0<\alpha<2$ and $H$ its number of short cubes,
$$
            \sum_{i\in I} E_P v_i
            \le C H(l/R_*)^{2\alpha}+O_a(s^{-a}) .                   \tag{4}
$$
Only the signed claim is made for the projected law. In the local cube comparison of [BR136 §5](methods136.md) take a final enclosing surface $S$ within the central half and the block of based chord readings $B_0$ in its boundary frame. That is, use the internal transport to the boundary endpoint and defer conjugation by the continuation outside. Use the ordinary $L^4$ version of BR136 (9) **before** reducing to the outer subrecords, with its invariant block reference $\mu$. Write $L$ for the density of $(B_0,S)$ relative to $\mu\otimes Q_S$. For every fixed exterior, including both seam labels, the conditional law in this frame is exactly the ordinary conditional given $S$, by the local Gibbs rule of [PF115 §3](prefix115.md). In this formula $S$ can retain every raw surface link. By gauge invariance the extra tree coordinates on it do not change the likelihood moments. Returning to the common root conjugates by a known exterior transport and leaves $\mu$ invariant.

Thus with $B$ the rooted block and $W$ the preceding rooted blocks, all external to the present surface,
$$
 \begin{split}
 I_P(B;X\mid W)
 &\le E_{P_S}\operatorname{KL}(Q_{B_0\mid S}\Vert\mu)\\
 &\le \sqrt8\,\left(E_{Q_S}\left[\left(\int (L-1)^2\,d\mu\right)^2\right]\right)^{1/2}
 \le \sqrt8\,\|L-1\|_{L^4(\mu\otimes Q_S)}^2 .
 \end{split}
$$
For the first step enlarge $(X,W)$ to the whole exterior and use conditional convexity, dropping the nonnegative divergence of the conditional law given only $W$ from $\mu$. For the second step use (3) and $\operatorname{KL}\le\chi^2$. The final bound uses Jensen. BR136 gives the claimed power. The sum of the triangular costs in the block is bounded by this conditional information by the chain rule, since for a density ratio $r$ one has $(r-1)^2/[2(r+1)]\le r\log r-r+1$ (compare second derivatives). Rooted gauge averaging first removes the raw tree pins, exactly as in FP136. Its private path convolution then applies also with the exterior seam labels fixed. This proves (4) after the indicated choice of path lengths. No independence of the cubes was used. Merely reweighting the ordinary mean costs by a bounded factor would not prove (4), since both forecasts change.

## 4. How to evaluate the new law from ordinary conditional draws

There is a bounded reweighting on the **full pair** relative to $A$. It uses the posterior after both complete rows. Define
$$
 p_a=k_a^2/\sum_b k_b^2,\qquad
 w=\frac1g\left(\sum_a\sqrt{p_a}\right)^2,\qquad
 P=\frac{w A}{E_A w},\qquad 1/g\le w\le1 .                          \tag{5}
$$
A prefix or either kind of pin uses the conditional expectation of the **same** weight. Thus a forecast of a vector $Y_*$ at pins $\mathcal D$ is $E_A[wY_*\mid\mathcal D]/E_A[w\mid\mathcal D]$. Using (5) on the posterior of an incomplete pair generally changes it, since conditioning precedes taking its square roots.

An exact posterior oracle for the latent CB136 sign given both rows is sufficient even without its probabilities. Draw a label with law $p$, then wait $N$ further independent draws for its first recurrence, counting the successful draw. Set
$$
 a_0=1,\qquad a_j=\prod_{i=1}^j(1+1/(2i)),\qquad U=a_{N-1}.
$$
Conditionally on the first label $a$, the series of $(1-x)^{-3/2}$ gives $E[U\mid a]=p_a^{-1/2}$. Also
$$
 a_j^2/(j+1)=\prod_{i=1}^j(1+1/[4i(i+1)])\le e^{1/4}.
$$
Consequently $E U=\sum\sqrt{p_a}$, $E U^2\le e^{1/4}g$, $E N\le g$. Two conditionally **independent** versions at the same pair give $\widehat w=UU'/g\ge1/g$ with mean $w$, second moment at most $e^{1/2}$ and at most $2(g+1)$ posterior draws in expectation. This controls rare labels without a deterministic runtime bound. Squaring one copy would pay its second moment.

Take $r$ iid ordinary sign-hidden conditional pairs at actual pins and independent weights as above. Divide the vector sample mean of $\widehat wY_*$ by the sample mean of $\widehat w$. Its mean-square error for the projected conditional mean $m_*$ is at most
$$
        \frac{g^2 e^{1/2}}r\,E_A[\|Y_*-m_*\|^2\mid\mathcal D],
$$
by the denominator lower bound and the centered numerator. This ratio need not be unbiased. The same argument handles a bounded outer read. Independent conditional samples for all inner products must retain the indicated pins, drawing fresh signs rather than sharing a latent sign between copies. The oracle itself may be expensive. No efficient conditional sampling theorem follows.

## 5. Remaining step, controls and sources

Take the example of FP136 §1 at the [MP112](match112.md) phase with its (3a) and local inputs. Use $M/m\to A_*>0$, $s/m\to D\in(0,\infty)$, $8\mid M$, $s$ even. For either law use [LC135 (3)–(4)](local135.md)'s local moments, $\ell=12\log(2Nm)$, $N=3s^3$. For $P$ the six-face mixture still holds at row zero, and its one-row tail is at most eight times the ordinary tail by (3)'s single-row variant. Thus the sum of the approximation errors is $o(1)$, with $O(\ell^3)$ modes per triangular link. The mean-square bound of §4 costs $O(\ell^{9/2}/r)$ as in LC135 for a single vector, since $m_*$ also has that squared norm bound and the $A$ sample has the same six-face estimate. No estimator is needed in the analytic implication.

For $J_{\rm rest}$ of FP136, including **every** earlier value in the conditional laws, either row suffices:
$$
 \begin{array}{c|c|c}
 F &\text{size condition of J9}&
       E_F[1\wedge\sum_{i\in J_{\rm rest}} v_i^\circ]\ \text{eventually at most}\\ \hline
 A &10M\le\eta s&1/1700\\
 P &M\le\eta s&1/48
 \end{array}                                                          \tag{6}
$$
The margins absorb (4) or FP136 (1) and the approximation errors. On the J9 and SP136 inputs, take space first at fixed cutoff for each period, then the late times of SP136, then the common refinement. This gives a physical lower edge at least $1/(8D)$ on the indicated centered phase completion including after any prior wait. Neither (6) nor interacting identification or totality in a larger reconstruction follows.

A neutral binary energy tending to zero contributes $1-o(1)$ at either bounded physical period, violating (1)'s conclusion regardless of overlap. A zero-deleted massless gas contributes at least $e^{-4\pi\eta}$ even with parity keeping just the second excitation. At the small aspect in J9 this exceeds $1/4$. Conversely the massive gas with both lengths increased at fixed aspect has heat tending to one and can pass by ST134 applied to the nonnegative projected kernel. The three independent sign modes alone can have arbitrarily slow ordinary decay and $C_P=0$. An extra neutral bit absent from the prefix must still be charged in the remaining list. The decision is to try the second row of (6) on dense layers while retaining the first when only an ordinary integrated comparison is available. The first row is a strict relaxation of the previous requested bound. The second removes the tenfold period loss and the need to detect neutral eigenvectors inside charged heat, at the cost of (5).

[Finite checks](project137.py) use a positive transfer on two values and eight signs, exact rational algebra and positive Taylor remainders. They distinguish the two projection orders and check the waiting coefficients. These are controls, with no empirical input or independent verification. For the traditional temporal twist Fourier projection see Lorenz von Smekal with Philippe de Forcrand, [§2 p.1](https://arxiv.org/pdf/hep-lat/0209149#page=1). No numerical or phase claim from that work enters. Searches of main and the open Wilson and Yang–Mills PRs at main 8b11ae2bb did not supply this clipped bound. The neutral-circle method itself predates this note, for example [TS48](tensor48.md). The posterior correction and (3) concern different records.

**Two source lines revisited.** At the [OpenAI source pin](reading-openai.md) d8a83e95f, the Euclidean introduction lines 12–118 separates independent wires from a direct sum. Arithmetic tensor geometry 432–520 uses disjoint identity blocks, a surviving minor and its divisibility. Adelic comparison 368–459 bounds the sum of losses by a common height, and simultaneous comparison 683–780 restricts laws compatibly over subfields. The Dedekind application 2170–2220 and 5813–5876 distinguishes a diagonal shared label from independent powers and charges the placement of rare activations. Here using one shared sign contracts the two copies diagonally, producing $A$ with the wrong marginal for (1)'s second line. Formula (5) recovers the unrestricted contraction at constant expected cost **per pair** with the stated oracle. Independent repetition of the full reweighting $w/E_Aw$ can still cost exponentially in the number of copies in second moment, exactly $(E_A w^2/(E_Aw)^2)^k$ at $k$ copies. No divisibility, height or gain in the dense sum is inferred.

Separately, [Levent Alpöge's outline](https://alpo.ge/remark.pdf) p.4 items 8–10, 12, 14–16 addresses iterated theta lifts, multiplicity, a common Bessel period and further character averaging. The common $K$ on both arcs permits the cancellation in (3) but provides no lift multiplicity. The [December Alpöge–Anonymous–Claude verification record](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) and [inventory](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) are separate. Revisited [M24888 lines 88–112](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M24888.lean#L88-L112) in the unofficial mirror. There the witnesses use a common scale $X=T^{c_1+3}$ and powers of that scale, under explicit growth constraints. No Lean replay or archive comparison. Nothing in those readings gives the conditional estimates of §3 or a physical gap.

# UR282. One actual lift per adjoint row and two conditional redraws

30 December 2026 UTC. Working argument using [M19.4](map19.md), [QP282 §3](phase282.md), [PM281 §§3–4](mask281.md) and [SC280 §§1–2](signs280.md). [Exact checks](unmask282.py). These are changes between laws of paths. Exact starting draws and access to single-link conditionals are inputs for sampling. No small heat, independent verification or efficient Wilson sampler is assumed.

## 1. A positive kernel with no sum over sign lifts

Use QP282's ordinary isotropic four-dimensional Wilson SU(2) conventions, probability Haar, action $\beta(1-\operatorname{Tr}U_p/2)$, integrated temporal links and both spatial half weights in $T$. Retain temporal links in the path integral. Use even $M$, $s=2M$, $V=s^3$, $M/m\to A_0>0$, $\beta\sim(11/(3\pi^2))\log m$. Let $q=2V+1$ and $G$ be the spatial tree chord sign group. Fix $P>3$ and put $\epsilon=m^{-P}$. We can choose a surjection $L:G\to\mathbb F_2^d$ with $d=O_P(Ve^{-4\beta}+\log m)$, and $N=O_P(d e^\beta)=o(V)$ active chords. Use QP282's lift signs $\eta$ from $\operatorname{sgn}\cos(3\theta)$ on active chords and $\operatorname{sgn}\cos\theta$ on the others.

Fix any $d$-bit value $u$. Among all lifts of the adjoint chords satisfying $E=\{L\eta=u\}$ choose a lift $x_*$ of minimum **spatial** Wilson action. This exists since the signs run over all of $G$. Resolve ties in a fixed order relative to positive-real-part lifts, ignoring Haar null ties at zero real part. This commutes with common conjugation. Write $G_*$ for multiplication by its indicator. For $R=T/\|T\|$ we obtain
$$
 \boxed{\qquad
 \|2^d R^{1/2}G_*R^{1/2}-R\|_j\le\epsilon\|R\|_j,\qquad j=M,\infty .
 \qquad}                                                               \tag{1}
$$
Only $2^d$ appears here, even though the Haar fraction selected is $2^{-q}$. With probability adjoint Haar on the chords the corresponding positive kernel is
$$
              K(a,b)=2^{d-q} T(x_*(a),x_*(b)) .                        \tag{2}
$$
Use the tree-gauged transfer on simultaneous conjugation invariants. The factor $2^{-q}$ comes from the single chosen lift in the input integral. The nonzero spectra of $K$, $2^d G_* T G_*$ and $\|T\|2^d R^{1/2}G_*R^{1/2}$ agree by identification of the supported space and swapping adjoint factors. Consequently
$$
 \left|\log\frac{\operatorname{Tr}(K/\|K\|)^M}{\operatorname{Tr}R^M}\right|
 \le4M\epsilon,\qquad
 \sup_i|\lambda_i(K/\|K\|)-\lambda_i(R)|\le 2\epsilon/(1-\epsilon)        \tag{3}
$$
by QP282 §3, counting multiplicities. There is no sum over other lifts in (2). Computing the minimizer can be exponential. The flat group need not act literally on this representative. No sector was removed from the target.

## 2. A binary map in small groups

Choose $k=\lceil C_P\log_2 m\rceil$, and take $d$ a sufficiently large multiple of $k$ of order $Ve^{-4\beta}+\log m$. Put $B=d/k$. Choose $B$ disjoint groups of $n_0=\lceil C'_P k e^\beta\rceil$ active chords, so $N=B n_0$. No two active chords share a spatial face. This is possible since the conflict graph has bounded degree and $N=o(V)$. Use the same positions at every time. Assign to each active chord an independent uniform column supported on the $k$ output coordinates of its group. Assign each remaining chord an independent uniform column on all $d$ coordinates.

Let $t=C e^{-\beta}$ for a sufficiently large absolute constant chosen to include the factors in §3. A sign using at least one inactive chord lies in the kernel with probability $2^{-d}$. Its contribution summed over all such signs with weight $t^{|\delta z|}$ has expectation at most $8\cdot 2^{-d}\exp(C_1 V e^{-4\beta})$ by SC280. For active-only signs the coboundaries have disjoint four-face supports and the corresponding expected sum excluding zero is
$$
 \left[1+2^{-k}\big((1+t^4)^{n_0}-1\big)\right]^B-1 .
$$
As $n_0 t^4=o(1)$, both expectations can be made $o(\epsilon)$ by the constants above. Also with failure probability at most $B 2^k e^{-n_0/8}$ every nonzero linear combination in a group has active weight at least $n_0/4$ there, by the fair binomial bound. Fix one map with these weights and nonzero kernel sum $\le\epsilon/4$. It is onto. In particular no nonzero flat is in the kernel.

For a fixed time row, condition on all links except its active chords in tree gauge. The active chords are now independent, each with density proportional to $\exp(\beta v\cdot x)$, $|v|\le6$. The PM281 cap argument gives absolute phase mean at most $1-c e^{-\beta}$ for each. Even after fixing up to $n_0/8$ active chords in one group, each nonconstant character of its output has conditional mean of modulus at most $\exp(-c n_0 e^{-\beta}/8)$. Put
$$
 \delta_0=2^k\exp(-c n_0 e^{-\beta}/8),\qquad
 \Delta=(1+\delta_0)^B-1\le\epsilon/4                                   \tag{4}
$$
by increasing $C'_P$. Each such group's prescribed probability is between $2^{-k}(1\pm\delta_0)$ by Fourier inversion, uniformly in the fixed pins, inactive contributions and label. Groups have independent remaining active inputs. With no fixed active chords, the total probability of $E$ given everything else is between $2^{-d}(1\pm\Delta)$. This also works simultaneously over nonadjacent times given the remaining links.

## 3. The selected lift on every slow direction

First replace $G_*$ by $1_E$ in (1). In the Fourier expansion of $2^d1_E$, a nonconstant frequency supported on $h$ groups has active weight at least $h n_0/4$. Apply [PM281 (3)](mask281.md) with zero flip and its sharper cap bound. The constant $c$ in (4) can be decreased to allow the cofacial selection there. Summing the norm bounds over frequencies by the number of active groups costs at most $\Delta$, including at infinity. This step uses the power argument for phase multipliers, since a bound on mask probability alone would not imply (1).

If a lift satisfying $E$ is discarded then some $0\ne z\in\ker L$ has
$$
 H_z=\left\{\sum_{p\in\delta z}(1-\operatorname{Tr}U_p/2)
                                      \ge l=|\delta z|\right\}
$$
on that row, by comparing its spatial action to the minimum. For the positive sandwich of $2^d1_E1_{H_z}$, the $j$th power of the relative Schatten norm is $2^{dj}$ times the ordinary probability of both events on all $j$ rows of a time circle. Use even $j=M$ or arbitrarily large even $j$ at fixed cutoff.

In each row freeze the active chords incident to the $l$ marked faces. There are at most $l$ such chords. At most $8l/n_0$ groups lose the bound (4). Allow probability one on them. The full cost after multiplying by $2^d$ is therefore at most
$$
             (1+\Delta)2^{8kl/n_0}\le (1+\Delta)2^l
$$
per row. This estimate can be applied one row at a time, conditioning on everything except its unfrozen active chords. All $H_z$ and the other row masks are measurable there. Drop each integrated mask by the bound, retaining all the spatial marks. No temporal independence was used. M19.4 and exponential Markov on the $jl$ faces cost at most $(C_2 e^{-\beta})^{jl}$ since $j\ge\log\beta$. Taking roots gives an upper $t^l$ after enlarging the absolute constant. Send $j\to\infty$ for the operator norm. Positive form order, min–max and triangle now bound the discarded sandwich by the nonzero kernel sum. This proves (1).

In particular for every unit vector in the $[\lambda,1]$ band of $R$, $\lambda>0$, the probability of the single chosen lift under its squared amplitude lies in $2^{-d}(1\pm\epsilon/\lambda)$ by applying (1) to $R^{-1/2}v$. This includes all normalized survivors in that band. This probability need not resemble its Haar value.

## 4. What a draw from a positive kernel can recover

Take either the ordinary $M$-circle, or an ordinary stationary segment with $b$ consecutive internal rows, one further row at either end, and the **original** Perron factors. In the circle case put $b=M$. Write $\nu$ for the ordinary law and $\nu_E$ for its conditioning on all $b$ masks. Assume $b\epsilon=o(1)$. Equation (4) gives
$$
               \nu(\text{all masks})=2^{-db}\exp(O(b\epsilon)).
$$
Indeed one row can be integrated out of the event by conditioning on the remaining variables and using (4) before treating the next mask.

Split the restricted rows into even and odd. Here is an exact change from $\nu$ to $\nu_E$ with total rejection probability $O(b\epsilon)$, and also an exact change in reverse. The steps are stated for independent trials with fresh coins.

1. Impose even, then odd. At each step retain everything except the active entries of the color being changed. Any earlier mask is measurable on that exterior. Under the current law without the new mask, the active entries have the ordinary single-link conditional product law. Let $p$ be the product of the probabilities of the new group labels given that exterior. For $a$ rows of the color, set $p_\pm=2^{-da}(1\pm\delta_0)^{Ba}$. Accept with probability $p/p_+$, then redraw those active entries conditionally on their group labels. The exterior has acquired precisely the likelihood factor $p$.
2. To remove masks use the reverse order. Accept with probability $p_-/p$, then redraw the active entries by the original single-link conditionals without group constraints. This cancels the exterior likelihood. In each direction one step accepts with probability at least $p_-/p_+=1-O(a\epsilon)$. Rejections restart from the input law.

The product and the constrained draws need only tables of size $2^k$ within each group. Given the inactive contributions, accumulate the binary sum of the independent active columns times their random bits. Its law evolves by a convex combination of the current table and its translation by the next column. Sample the bits backwards conditional on the desired sum, then sample each quaternion from its conditional given its bit. This costs $O(bN2^k)$ table operations in addition to evaluation of the inactive sums, the single-link probabilities and conditional sampling. It assumes exact arithmetic and draws. It does not bound the cost of drawing the input path.

There are two distinct starting laws on the positive side.

* The circle of (2) with the selected lifts restored, and original temporal links drawn conditional on adjacent lifted rows, is $\nu$ conditioned on **all selected representatives**. The same holds in the open version with the original Perron ends and internal selections. This is a further conditioning of $\nu_E$ of probability $1-O(b\epsilon)$ by (1) and the mask bound. Indeed the scaled selected mass on the circle divided by the ordinary partition is between $(1\pm\epsilon)^M$ by the Schatten estimate. On the segment use $\langle\Omega,(2^d R^{1/2}G_*R^{1/2})^b\Omega\rangle=1+O(b\epsilon)$ by telescoping, $R\Omega=\Omega$. Thus undoing the masks from the selected law recovers $\nu$ with **total variation** error $O(b\epsilon)$, including the normalization of the successful trials whose probability is near one. This additive estimate alone cannot control arbitrarily rare hits.
* For exact recovery, retain the expanded positive projection $\widetilde Q$ of QP282 §3 with this $L$ and the same masks. It meets QP282 (1) by summing its phase terms according to (4) and using the kernel sum for the pure flips. In the expanded path, $2^q\widetilde Q$ inserts $2^d1_E\sum_{z\in\ker L}U_z$ at each junction. All terms are nonnegative. The term with every $z=0$ has precisely the scaled mask mass. The total mass is at most $(1+\epsilon)^b$ relative to the ordinary law by the same norm argument. Thus reject any nonzero junction with total failure probability $O(b\epsilon)$. The conditional law is exactly $\nu_E$. Undoing its masks gives $\nu$ exactly on acceptance, including arbitrarily rare events. This version requires the hidden incident lifts, not just the adjoint states. For $r$ independent replicas the rejection cost is $O(rb\epsilon)$ by a union bound. Reusing a path creates no independent replicas.

For the open experiment there is also a direct rare-endpoint bound. Set $A=2^dR^{1/2}G_*R^{1/2}$ and $B_0=2^dR^{1/2}1_E R^{1/2}$. On the original stationary law, for nonnegative raw unit readings $f,g$ on the two end rows the scaled contribution of the masked paths discarded by selection is
$$
 2^{db} E_\nu[f(X_0)g(X_{b+1})1_{\rm masks}1_{\rm discarded}]
 =\langle f\Omega,R^{1/2}(B_0^b-A^b)R^{1/2}g\Omega\rangle
 \le 2b\epsilon(1+\epsilon)^{b-1}.                                    \tag{5}
$$
Use gauge invariant readings and the Perron-to-Haar isometry. The estimate is by telescoping both powers against $R^b$. For two hits of equal mass $p$ the unnormalized indicator bound thus gains a factor $p$ however small. This does not apply to events reading discarded internal coordinates. No claim of a uniform relative bound under arbitrary pins or of replacing the original open ends by a projected vacuum is made.

## 5. Decision

Use (2) to test whether $\operatorname{Tr}(K/\|K\|)^M$ has limsup strictly below $10/9$ at a sufficiently large fixed $A_0$ on the same tuning. A remaining candidate is to bound the squared minors of the kernel of $K^{M/2}$ after division by the square of its Hilbert–Schmidt mass. The kernel is now positive with a single specified lift at every intermediate row. The spatial minimization introduces long-range dependence. No mixing claim from the small number of lift choices survives an independent retained bit of ratio $e^{-1/m^2}$, which multiplies both heats by $2-o(1)$. A fixed positive physical energy allows the test on a base with slack at large aspect. The even massless control of [OR263 §5](orbit263.md) fails this upper.

The conditional all-waits implication and order of limits are [RC282 §5](repeat282.md). The finite-circle comparison and open recovery use no continuum limit. For the latter keep the original Perron ends and $b\epsilon=o(1)$, never send the segment length to infinity at fixed error. Neither a strict heat upper, a nontrivial total interacting matching, unselected simplicity nor a physical edge has been established.

# SW56. Sparse spatial walls preserve the normalized Wilson heat

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-lead56 with blockcrit56 (hostile reading and the two-period test). Working derivation. No framework or empirical premise, independent check or formal verification. [Prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round56.md) · [HJ27](heat27.md) · [BR27](bridge27.md) · [RC55](rare55.md) · [XS56](swap56.md) · [TT56](tensor56.md).

## 1. Geometry and claim

Take the ordinary isotropic 4D Wilson SU(2) torus of spatial side $n$ and period $P$ with probability Haar, $h_p=1-\tfrac12\operatorname{Re}\operatorname{Tr} U_p$ and weight $e^{-\beta\sum h_p}$. Use integers $b\ge2$, $b\mid n$, $n\ge\max(8,2b)$, $\beta\ge2$, $P>L$ and $6\log\beta\le n^3 P$. Retain

* the temporal links at vertices where some spatial coordinate is zero modulo $b$,
* the spatial links where some **transverse spatial** coordinate is zero modulo $b$.

These are the walls. The retained fraction of all links is $1-[3(1-1/b)^2+(1-1/b)^3]/4\le9/(4b)$. Every other link belongs to a unique spatial box of side $b$ swept out in time. Each plaquette with unretained links uses just one such box because the spatial projection of the face fits a closed elementary box, and unretained edges or vertices belong to no other box. Hence all $K=(n/b)^3$ interior paths factor given the walls. Temporal links inside a box remain dynamical.

For one box write $E=3b(b-1)^2\le3b^3$ for its number of unretained spatial edges. Set
$$
 \lambda=(2000b^3)^{-1},\quad C=1000b^3,\quad
 s=1+\lceil 2/\lambda\rceil\lceil\log_2(1+8\beta E)\rceil,\quad
 L\ge4s,\quad u_L=e^{-L}+\exp(-L e^{-7000000 b^6}).
$$
Let $A(x,y)$ be its length-$L$ kernel between arbitrary unretained spatial rows, with the walls fixed. Use all mixed faces involving the box, and spatial faces with unretained links at times $0,\ldots,L-1$. Integrate all its unretained temporal links and interior spatial rows. Then outside a set of **wall records** of ordinary thermal probability at most $e^{-L}$,
$$
 \sup_{x,x',y,y'}\frac{|A(x,y)A(x',y')-A(x,y')A(x',y)|}
                            {A(x,y)A(x',y')+A(x,y')A(x',y)}
                    \le u_L .                                        \tag{1}
$$
The very large constants matter. This is a uniform estimate for all boundary changes on a sampled wall, not for arbitrary walls. Sections 4–5 control the normalized heat and the late order test including the price of the exceptional walls.

## 2. A shared frame

Use the vertical direction $z$ in each cube $[0,b]^3$. At each time fix vertical links to identity from height 0 to $b-1$ on each strict interior column. There is one such tree edge for each interior vertex. The required vertex gauges are identity on the walls. This is a triangular Haar change of coordinates. Conditional on tree values, all other variables, including temporal edges across the seam, undergo fixed left and right translations. The action in the new variables is independent of the original tree variables.

Let $U_t$ contain all $E$ spatial links, with tree entries set to one. Take as augmented state $X_t$ the nontree entries and the interior temporal links $V_t$ leaving this row. Set
$$
 W_{t,e}=V_{t,a}^{-1}U_{t,e}V_{t,d}\qquad(e=(a,d)),
$$
using wall temporal links when necessary. The mixed score is $\sum_e W_{t,e}\cdot U_{t+1,e}$ in the unit quaternions. The only other terms in a transition depending on the state are unary. The estimate will first hold for the kernel with both augmented endpoints fixed. For raw spatial endpoints, their gauge changes are prescribed, so the same formula applies after integrating $V_0$ by Haar. The outgoing $V_L$ is unused. A cross-product inequality passes through such integration on each side by using independent integration variables.

Write $S_t$ for the sum of all spatial $h_p$ in the closed box, including its wall faces, and $M_t$ for the mixed sum over the $E$ edges. For two paths on one wall denote differences by $\Delta$ and use squared Euclidean norms summed over the edges. Then
$$
 \|\Delta U_t\|^2\le8b^3(S_t+S'_t),\qquad
 \|\Delta W_t\|^2\le 3\|\Delta U_{t+1}\|^2+6(M_t+M'_t).                 \tag{2}
$$
For a horizontal edge at strict height $k$ use its strip from the bottom. The bottom link and both vertical sides are known, either by the tree or the wall. For the top vertical edge of a strict column at $(x,y)$ use the $xz$ rectangle from 0 to $x$ and heights 0 to $b$. The bottom, top, side at $x=0$ and lower edges in the column are known. In either case the error in predicting one edge by the other sides is at most the sum of plaquette chords, by replacing paths across one square at a time and bi-invariance. For a common predictor the squared difference costs at most four times the area times the sum of both actions. Horizontal strips have area at most $b$, top rectangles at most $b^2$, each with multiplicity at most $b$ separately. This proves the first estimate. The second follows by inserting the next spatial links since $|W_{t,e}-U_{t+1,e}|^2=2h_{t,e}$.

## 3. Paying for all changes of pins

Draw the genuine thermal torus. Condition on the walls and the two actual augmented states at $0,L$. The law $Q$ on the intervening states of this box is the ordinary pinned product of transitions. For $B=\sum_{i=1}^{L-1}(S_i+M_i)$ one has
$$
                 \log E_Q e^{(\beta/12) B}\le CL
$$
outside a joint wall-and-pins set of probability at most $e^{-L}$. Indeed average the conditional moment first. [RC55 §3](rare55.md) uses layer trace Hölder in each axis for fixed sets of plaquettes. Here there are at most $6(b+1)^3 L$ distinct faces and $c_V\le63$, so the log average is at most $63(b+1)^3 L$. Apply Markov. The same proof works with the rectangular periods here. Each layer is repeated along the relevant periodic direction in the trace inequality. This argument gives no estimate after externally imposing improbable pins.

Fix a good record and use that **one** $Q$. By (2) and $\Delta U_L=0$ in the reference pair,
$$
 \log E_{Q\otimes Q}\exp\left(\lambda\beta\sum_{i=1}^{L-1} D_i^2\right)\le CL,
 \qquad D_i^2=\|\Delta U_i\|^2+\|\Delta W_i\|^2.
$$
In fact the exponent is at most $(\beta/24)(B+B')$, so use Cauchy and independence.

For arbitrary alternative augmented pins let $P_1$ be the intervening law and let $\mu$ have relative entropy at most $L$ against $P_1$. Write $H_j$ for its entropy against $Q$ upon restricting both to $[j,L-j]$. We have $H_1\le L+8\beta E$ by the range of the two boundary scores. Interchange the paths of $P_1\otimes Q$ on $[j,L-j]$ as in [XS56 §2](swap56.md). For $j\ge2$ data processing from $\mu\otimes Q$ against the interchanged law gives
$$
 H_j\le L+\beta E_{\mu\otimes Q}
      [\Delta W_{j-1}\cdot\Delta U_j+\Delta W_{L-j}\cdot\Delta U_{L-j+1}].
$$
Average $q=\lceil2/\lambda\rceil$ successive cuts from $h+1$ to $h+q\le L/2$. The crossing sum is bounded by $\sum_{i=h}^{L-h}D_i^2$. Entropy decreases under restriction, so the moment estimate gives $H_{h+q}\le L+(H_h+CL)/2$. Consequently $H_s\le(C+4)L$.

For any two independent alternative paths, also with different pins, condition their product on any event of probability greater than $e^{-L}$. Each marginal entropy relative to its own unconditioned path and the mutual information are at most $L$. Thus for the conditioned law $\nu$, restricted to $I=[s,L-s]$,
$$
              D(\nu_I\Vert Q_I\otimes Q_I)\le(2C+9)L.                  \tag{3}
$$
By the moment bound the conditional mean of $\beta\sum_{i\in I}D_i^2$ is at most $(3C+9)L/\lambda$. Thus exceeding $(3C+10)L/\lambda$ has unconditioned probability at most $e^{-L}$.

Fix initial order and mix the two final orders by raw weights. Given the unordered pairs of **whole** augmented states the order signs form an open chain with couplings $J_i=(\beta/2)\Delta W_i\cdot\Delta U_{i+1}$. Fixed wall factors and unary terms cancel. As in XS56 §3 the mean final sign is the product of the hyperbolic tangents. On the good paths the $L-2s\ge L/2$ core bonds have $\sum|J_i|\le(3C+10)L/(4\lambda)$. Concavity of $\log\tanh$ bounds the product in modulus by
$$
 \tanh((3C+10)/(2\lambda))^{L/2}
 \le\exp(-L e^{-(3C+10)/\lambda}).
$$
The event price applies for each final order. This proves (1) since $(3C+10)/\lambda\le7000000 b^6$. Coincident endpoints give zero. The failure of (1) reads only the wall, measurable by continuity on compact spaces. It requires failure at the actually sampled reference pins, so it has the stated ordinary price.

## 4. A short-memory partition on the walls

Assume $u_L<1$. Set $\omega=2\operatorname{atanh}u_L$, $\epsilon=\omega+4\beta E e^{-L}$. For each box and $t$ let $o_t$ be the largest absolute log cross ratio of its spatial kernel on $[t-L,t]$. It is a continuous function of the wall there. It is always at most $4\beta E$ by varying just the incoming mixed score at the last row, once in each numerator and denominator pair. By (1), $E_{\rm thermal}o_t\le\epsilon$.

Use the box's spatial one-step kernels $A_t$ with temporal links integrated and the unary spatial energy at the starting time. Reset to probability Haar at $t-L$, propagate through $A_{t-L}\cdots A_{t-1}$, and normalize to obtain $\widehat p_t$. Write $\widehat g_t=\widehat p_t A_t 1$ for the next gain. Replace the conditional cyclic partition $Z_{\rm box}$ of this box by
$$
                \widetilde Z_{\rm box}=\prod_{t\bmod P}\widehat g_t e^{-2o_t}.
$$
Keep wall-only faces unchanged and integrate the resulting product over the walls to define $\widetilde Z_P$. These positive local weights read at most $L+2$ time rows. They include the cost of the bad walls. There is **no claim of reflection positivity** for this replacement.

For every fixed wall,
$$
              0\le\log(Z_{\rm box}/\widetilde Z_{\rm box})\le4\sum_t o_t.
$$
Indeed for any two incoming probabilities propagated over the last $L$ steps the normalized outgoing densities have pointwise ratio in $[e^{-o_t},e^{o_t}]$, by integrating the cross products. Let $p_t$ be cyclic incoming probabilities, $g_t=p_t A_t 1$ and $p_{t+1}=p_t A_t/g_t$. Existence follows from positivity and compactness. For detail, iterating one full cycle contracts oscillation of the log ratio of input densities by a fixed factor below one at this cutoff. Interpolate the two inputs by geometric means. At each parameter the log derivative at the output is the mean of the initial log ratio under the input tilted by the kernel column. All these probabilities dominate a common normalized input times the positive minimum to maximum kernel ratio. Integrate this derivative. Thus the successive normalized iterates converge uniformly after one smoothing step by summability of their log distances. We have $|\log(\widehat g_t/g_t)|\le o_t$.

Cut the cycle at any $t$. Starting from a point $x$, the full-cycle mass $a(x)$ times the normalized terminal density at $x$ is its diagonal value. The terminal density differs from $p_t(x)$ by factors $e^{\pm o_t}$, using the last $L$ steps again. Also $\int a(x)p_t(x)\,dx=\prod g_t$. Thus $\log Z_{\rm box}$ differs from $\sum\log g_t$ by at most $o_t$. This proves the pointwise sandwich. The penalty is important since a rare upward error can dominate an ordinary integral.

Jensen under the **original** thermal wall law gives
$$
       0\le \delta_P=\log Z_P-\log\widetilde Z_P
           \le 4 K P\epsilon.                                          \tag{4}
$$
There is no reweighting price in the expectation on the right. In fact the ratio $\widetilde Z_P/Z_P$ is the ordinary expectation of the product of the lower ratios. Here $Z_P=\operatorname{Tr}T_n^P$ with the same action constants as in §1.

On [HD54 §3](hard54.md)'s shape $P=M=2mj\ge1024$, $n=2M$, put $\widetilde p=\widetilde Z_{2M}/\widetilde Z_M^2$, $p=Z_{2M}/Z_M^2$, $R=T_n/\|T_n\|$. Then
$$
 \boxed{\quad |\log(p/\widetilde p)|\le8K M\epsilon,\qquad
             \operatorname{Tr}R^M-1\le e^{8KM\epsilon}/\widetilde p-1 .\quad} \tag{5}
$$
Indeed $\log(p/\widetilde p)=\delta_{2M}-2\delta_M$ and $p\le1/\operatorname{Tr}R^M$ by the actual nonnegative spectrum. The lower bound on $p$ needs only the upper price at $M$ and positivity of $\delta_{2M}$. By HD54, $\widetilde p\, e^{-8KM\epsilon}\ge1937/2025$ suffices for its heat seed. Neither a vacuum vector nor a guessed normalization of a wall transfer enters.

For a direct comparison put $\widetilde f=\lim_{q\to\infty}\log\widetilde Z_{qM}/(qM)$. It exists since the weights have bounded log at fixed cutoff and finite time range. Cutting and concatenating two cycles costs a bounded number of interactions across the two seams, uniformly in their lengths. Thus the log partition sequence is additive up to a fixed constant, giving the limit by subdivision into equal blocks. For the genuine law the limit is $\log\|T_n\|$ by the positive trace powers. Divide (4) at $qM$ by $q$, then subtract from (4) at $M$ to obtain
$$
     \left|\log\operatorname{Tr}R^M-(\log\widetilde Z_M-M\widetilde f)\right|
                           \le4KM\epsilon.                              \tag{6}
$$
The wall expression need not have a known sign.

## 5. The prediction carried by sparse walls

Apply [WT56 (3)](weighted56.md) on [TT56](tensor56.md)'s order law. Conditional on the wiring, the actual paths are either two length-$M$ circles or one length-$2M$ circle. Hence the price in (1) holds on every prescribed subarc in either path. Here we use the **ordinary**, not pin-uniform, price.

Take $dL\le j$ for an integer $d\ge1$, and a deterministic grid at each of the $d$ steps, possibly shifting its origin. Start $G_0=F_i$. At step $a$ keep $x,y$ and the two wall records of that grid on the intervals of radius $aL$ around $ij$. Given these data, the outside paths and the two spatial endpoint rows on each interval, the interior boxes factor. For each box take the infimum over its two spatial endpoint values of the normalized conditional density of its entire **inner** interval of radius $(a-1)L$, against raw Haar. This includes all inner spatial rows and intervening temporal links. Integrate $G_{a-1}$ against the product of the resulting subprobabilities to give $G_a$. It depends only on the retained data. In particular $|G_a|\le1$.

Outside the failure of (1) for a side kernel, its log ratio as a function of the inner endpoint oscillates by at most $\omega$ as the outer pin changes. Thus the product of the infima dominates $e^{-4K\omega}$ times the joint conditional density when all $4K$ sides succeed, by normalizing after both sides are included. No division by the probability of a chosen interior reading occurs. Charge failures by $|G_{a-1}|\le1$. Project onto $x,y,Y_{i-1},Y_{i+1}$, which the outside and endpoints include. As in TT56 (3a), telescoping gives
$$
   \sqrt{v_i-D_i}\le\|G_d\|+d\sqrt{(1-e^{-4K\omega})^2+4K e^{-L}}.          \tag{7}
$$
Unlike TT56's relative error this bound is **additive**. It removes interacting spatial and temporal links together, leaving the original two thermal labels and a vanishing fraction of links in the final interval when $b\to\infty$. The grid may change only between steps. The law is the same throughout. Higher moments or unbounded normalized tests cannot be substituted in this price.

## 6. Limits and reversal

For instance take $j\to\infty$, $\log(2+\beta)=O(\log j)$, $m\sim(\log j)^2$, $L=\lfloor\sqrt j\rfloor$, $b\to\infty$ with $b^6=o(\log j)$ and $b\mid n$ (choose $j$ on compatible multiples). Then $KM\epsilon$ and the additive error in (7) are $o(e^{-c m})$ for every fixed $c>0$ and any $dL\le j$. The [spread gauge](wallgauge56.md) replaces $b^6$ by $b^5$. More generally the displayed finite prices determine the allowed scales. This is a choice of boxes and test strides, no claim of matching.

An upper $\log\widetilde Z_M-M\widetilde f\le e^{-2\alpha m+o(m)}$, or $\widetilde p\ge1-e^{-2\alpha m+o(m)}$ for fixed $\alpha>0$, gives the corresponding genuine heat upper by (5) or (6) on this sequence. With $aj\le D$, take the enlargement at fixed cutoff first. Under [PB55 §5](pinned55.md)'s hypotheses on volume, matching, totality and strong continuity this gives rate $\alpha/D$ for every physical increment on the entire vacuum complement. No such wall bound has been obtained.

An independent fixed physical energy bit with $aj=1$ has excited heat $e^{-2m g}$ at energy $g>0$. A bit with $mg\to0$ instead has $p\to1/2$. A genuinely massless comparison with one oscillator of lattice frequency $1/n$ gives $\operatorname{Tr}R^M\ge(1-e^{-1/2})^{-1}$ and $p\le\tanh(1/4)$. Any approximation satisfying (5)–(6) with vanishing prices must detect these last two. Conversely one can put any such process on the retained labels and take the interior kernels rank one, outside Wilson. All the interior estimates then hold with zero error and the entire slow process survives on the wall. Thus the next step is a loss on the **shared wall signal**, for example the weighted excess of (7) in WT56 across shifted grids, not another count of deleted links.

[Checks](wall56.py) · [output](WALL56.txt). The diagnostic tests the partition sandwich on noncommuting positive kernels, spatial incidence, nonabelian frame changes and the consequence of wrong vacuum subtraction. No efficiency claim for the high-dimensional wall integrals or the suprema.

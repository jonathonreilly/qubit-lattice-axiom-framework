# RP294. Which Wilson readings must carry the loss at the shorter schedule?

30 December 2026 UTC. Working proof with [finite checks](attack294.py). No empirical premise.

## 1. Only the rough spins can supply an order-one loss at the AE293 budget

Use the **ordinary** stationary isotropic four-dimensional SU(2) Wilson path in [FE293 §1](finite293.md). Spatial side $s\ge8$, probability Haar, positive face cost $\beta(1-\operatorname{Tr}U_p/2)$, both spatial half actions and integrated temporal links, with the temporal links retained on the path. The invariant row operator $0\le P\le I$ uses its true Perron divisor and positive vacuum conjugation. Infinite time first at fixed $s,\beta$, with $\beta$ sufficiently large below.

Take a deterministic set $D$ of spatial columns, no two on a spatial plaquette. Use $E_D$ for projection on their entire exterior. In temporal frames the chain at each column has nearest-neighbor dot score and linear fields $f_i$ from its four spatial staples as in [IC106 §2](tensor106.md). All flags below depend only on that exterior. Pin its private spin at time $i$ if

* $|f_i|<71/20$, or
* an adjacent pair including $i$ has both field magnitudes at least $71/20$ and their unit directions have chord distance $>6/5$.

Let $S_D$ project on the exterior plus all those pinned values. Put $R_D=S_D-E_D$, also an orthogonal projection. For every square-integrable invariant row function $u$, define $e(u)=\langle u,(I-P)u\rangle$, $g_h=h^{-1}\sum_{t=0}^{h-1}u(X_t)$ for integer $h\ge1$. We obtain
$$
 \boxed{\quad \|(I-E_D)g_h\|^2=\|R_D g_h\|^2+\|(I-S_D)g_h\|^2,
 \qquad \|(I-S_D)g_h\|^2\le C e(u)/h,\quad
 C=2/(1-\sqrt{19/20}).\quad}                                      \tag{1}
$$
There is no cost depending on the number or lengths of the unpinned stretches, or the probability of the signal. A specified site is pinned with probability at most $2\beta^{18}e^{-9(\beta-1)/20}$ on [TM138 (1)](tails138.md). This last statement alone gives no small operator norm for $R_D$.

For a consequence on **the original** [AE293 §4](adaptive293.md) take its common segment of length $M$, sequence $Q$ of $k$ compressed operations using $a\ge1$ samples per exterior, and $d_Q(v)=\|v\|^2-\operatorname{Re}\langle v,Qv\rangle$. The exact compressed operations are included with $1/a=0$. Fix once for each side the nine spatial colors $D_j$ of [TC105 §2](tensor105.md). Then for any invariant centered unit $u$, $1\le h\le M$,
$$
 \sqrt{d_Q(u(X_0))}
 \le \sqrt{2h e(u)}+
 \sqrt{2(1+1/a)k\left[ 9C e(u)/h+
                  \sum_{j=1}^{9}\|R_{D_j}g_h\|^2\right]}.             \tag{2}
$$
Indeed $\|u(X_0)-g_h\|^2\le h e(u)$ by averaging $2\langle u,(I-P^t)u\rangle\le2t e(u)$. The square root of $d_Q$ is a seminorm bounded by $\sqrt2$ times norm. For a product of positive contractions $A_i$, telescoping and Cauchy give $d_Q(g)\le2\sum_i\langle g,(I-A_i)g\rangle$. Indeed the second sum on successive inputs is bounded by $\|g\|^2-\|Qg\|^2\le2d_Q(g)$ since $I-A_i\le I-A_i^2$. Use AE293 (1) for each compression. Given the whole exterior, disjoint sublists of $D$ have independent conditional paths. The projections erasing $D\cap D_j$ therefore commute with product $E_D$. Enlarging an erased set decreases the conditioning. Hence $I-E_D\le\sum_j (I-E_{D\cap D_j})\le\sum_j(I-E_{D_j})$ in form order. Apply (1) **after** enlargement. There is no monotonicity asserted for $R_D$. No factor nine is needed for the first cost in (2) if each operation uses one whole color. Independent choices of schedules can be averaged.

Let $\ell=\lceil\log(2+\beta)\rceil\to\infty$, $\ell=o(M)$, $k\le B M^2/\ell^2$, $h=\lfloor M/\ell\rfloor$. For $e(u)\le D_0/M$ with $D_0$ bounded, the two contributions from $e(u)$ in the squared bounds are $O_{B,D_0}(1/\ell)$. Consequently any such sequence with $d_Q(u(X_0))\ge\eta>0$ must satisfy
$$
       \liminf k\sum_{j=1}^9\|R_{D_j}g_h\|^2\ge\eta/4.               \tag{3}
$$
This includes a genuine finite-energy packet even in a gapped construction. For instance take $u=P^M v/\|P^M v\|$ with $\|v\|=1$ and $q=\|P^M v\|^2$ bounded below. Then $e(u)\le(1-q)/(2Mq)$ by the geometric sum. At $M/m\to A>0$, any nonzero fixed matched unit with converging Gram at $2A$ on a strongly continuous positive-energy semigroup has positive limiting $q$ by the spectral theorem. These are hypotheses, with no lower postulated on arbitrary overlaps. If the test is instead on $g_M$ itself with $u=P^M v$ unnormalized, the coherent cost in (2) without its replacement term is $O((1-q)/\ell^2)$ after all $k$ operations.

## 2. The uniform two-parity estimate with fixed pins

Given the exterior and pins, unpinned intervals are independent across columns and intervals, by the Wilson specification. For fixed finite $s,\beta$ there are almost surely infinitely many pins in each direction for each selected column. In one layer, four distinct opposite parallel edges can place the four staples near two opposite pairs, for any values of the other edges. The finite conditional density against product Haar is bounded below by $e^{-C_0\beta}$ by the bounded number of incident faces. Thus the first flag has a positive conditional probability uniform in other layers. Iterate on disjoint layers. For a finite time reading only finitely many free intervals matter. Their fixed end pins may be arbitrary.

On such a finite product, alternate time parities, first sampling the odd free spins given even, then even given odd. The operator $K$ on the even marginal is self-adjoint positive, a conditional expectation followed by its adjoint. We show that its centered norm is at most $19/20$, uniformly for all sufficiently large $\beta$.

**A differentiable coupling.** At one site the conditional law on $S^3$ has density proportional to $e^{\beta b\cdot x}$, $b=f_i+x_{i-1}+x_{i+1}$, $r=|b|\in[31/20,6]$. Along a smooth input path rotate the unit direction $b/r$ with instantaneous skew generator of norm $|(b/r)'|$ in its motion plane. Rotate a uniform perpendicular unit along with it. Take the polar angle $\theta$ from one common uniform quantile of $e^{-a(1-\cos\theta)}\sin^2\theta\,d\theta$, $a=\beta r$. With prime denoting motion along the path, the output has
$$
 (E|x'|^2)^{1/2}\le (1/r+O(\beta^{-1/2}))\,|b'|.                   \tag{4}
$$
Indeed $t=1-\cos\theta$ has density proportional to $e^{-at}\sqrt{t(2-t)}$ and mean at most $3/(2a)$ by decreasing reweighting of a gamma law. Differentiating the quantile gives
$$
 |\partial_a\theta|=
 \frac{|\int_0^t(s-Et)e^{-as}\sqrt{s(2-s)}\,ds|}
 {e^{-at}t(2-t)} .
$$
For $0<t\le1/a$ the numerator is at most $C_1 t^{3/2}/a$. For $1/a\le t\le1$ integrate over the complementary tail and use $\int_t^\infty s^{3/2}e^{-as}ds\le C_1 t^{3/2}e^{-at}/a$. Thus $|\partial_a\theta|\le C_2\sqrt t/a$ there and below. For $t\ge1$ the angular density decreases along the remaining arc, giving a bound $2\pi$, and the probability is $O(a^{3/2}e^{-a})$. This proves $\|\beta\partial_a\theta\|_2=O(\beta^{-1/2})$. Add the rotation speed to obtain (4).

**Two updates.** Write $Z_j$ for a first-stage output. With fixed even inputs on moving paths, (4) gives $\|Z_j'\|_2\le (20/31+o(1))\sum_{l\sim j}|x_l'|$, counting just free neighbors. The direction of its conditional parameter has dot at least $\sqrt{1-(40/71)^2}>4/5$ with $\widehat f_j$, since the perturbation has norm at most two. Uniformly, $Z_j\cdot\widehat f_j\ge4/5$ off probability $O(e^{-c\beta})$ by the polar density. Hence a free neighbor of the second-stage site $i$ contributes at least $4/5-6/5=-2/5$ along $\widehat f_i$, except on this event. With $p_i=1,2$ free neighbors the second-stage magnitude is at least $r_1=43/20$, $r_2=11/4$, respectively, off the union of these exceptions. Always it is at least $31/20$. Apply (4) conditionally to the second-stage output $Y_i$ using fresh coins, then use Cauchy with $\|Z_j'\|_2$ on the exceptional event. This gives
$$
 E|Y_i'|\le\left(\frac{20}{31 r_{p_i}}+o(1)\right)
              \sum_{j\sim i}\sum_{l\sim j}|x_l'| .
$$
For $p_i=0$ the speed is zero. Counting both possible free neighbors at the inner step gives the row-sum bound
$$
        (40/31)\max(20/43,8/11)+o(1)=320/341+o(1)<19/20.
$$
All error bounds are local and uniform. For an input changing only coordinate $l$, integrate along a shortest geodesic. Bounding changes of an output test by its separate Lipschitz constants times output path lengths shows that the sum of its separate Lipschitz constants contracts under $K$ by $19/20$. Thus its oscillation after $n$ updates is at most $\pi(19/20)^n$ times that original sum. By the spectral theorem on the centered space and density of Lipschitz functions, $\|K\|_{1^\perp}\le19/20$. This is an $L^2$ estimate even for arbitrarily rare readings.

## 3. Keep the rough values when passing to the path

The centered correlation of the two parity records given the exterior and pins is at most $\sqrt{19/20}$ by §2. In particular the same holds across every single free bond of a fixed-pin coherent interval. By chain composition the bound across $d$ consecutive bonds is $(19/20)^{d/2}$. This last statement requires the fixed pins. [IC106 §5](tensor106.md) precludes replacing them by arbitrary continuations with only short coherent buffers.

**A pointwise estimate retaining the coupling factor.** Let $K_L(x,y)$ integrate the $L-1$ spins strictly between two arbitrary end spins along $L\ge2$ bonds, under the magnitude and direction conditions throughout the interior. For the free spin $X_i$ and any unit vector $v$, its variance in direction $v$ is at most $20$ times the mean variance conditional on the opposite parity, by the two-step bound on its own parity. The conditional variance is bounded above by $E[\|X_i-\widehat b\|^2\mid\text{opposite parity}]\le 3/(\beta\cdot31/20)$ by the polar mean estimate, where $b$ is its local parameter. For unit tangent velocities $x',y'$ the mixed derivative of $\log K_L$ is exactly $\beta^2\operatorname{Cov}(x'\cdot X_1,y'\cdot X_{L-1})$, by differentiating the two end factors. Chain composition and integration over two shortest endpoint arcs therefore give
$$
  \left|\log\frac{K_L(x,y)K_L(w,z)}{K_L(x,z)K_L(w,y)}\right|
   \le \frac{1200\pi^2}{31}\beta (19/20)^{(L-2)/2}.                \tag{5}
$$
Further positive integrations at either end preserve this bound by multiplying out the cross products. Thus an arbitrarily small fixed coefficient of $\beta$ in the log ratio needs only a sufficiently long **fixed** coherent interior. A bounded ratio by (5) costs a logarithmic length in $\beta$.

Write $A_0,A_1$ for the full conditional projections retaining the exterior, pins and one of the free parities. The norm of the sum of the two projections on the centered conditional space is at most $1+\sqrt{19/20}$, by bounding the squared norm of the map adding two vectors from the two subspaces. Apply the disintegration step of Youngwoo Kwon, Galin Jones and Qian Qin, [Lemma 2.3, proof in Appendix A, equation (5)](https://arxiv.org/pdf/2604.23229v2#page=25). There an update preserving each block conditional law contracts its centered space by a common $\lambda<1$ almost everywhere. Subtract the conditional projection and integrate squared norms on its kernel. Here with random pinned intervals that argument applies directly to the mean of the two projections on the finite active product, with $\lambda=(1+\sqrt{19/20})/2$. Equivalently integrate the form bound
$$
  (1-\sqrt{19/20})(I-S_D)\ \le\ (I-A_0)+(I-A_1).
$$
No global mixing premise or theorem is used. Each released parity consists of links sharing no plaquette. Given its record, different times are conditionally independent. In the variance of $g_h$ the remaining row variances are bounded by the errors using the next row as predictor, since that row is retained. Summed over the two choices each time contributes at most $2e(u)/h^2$. This proves (1).

For the frequency bound put $a_i=|f_i|$. The four incident spatial face costs without $\beta$ sum to $4-a_i+a_i|x_i-\widehat f_i|^2/2$ for $a_i>0$, and to four when $a_i=0$. The temporal cost is $|x_{i+1}-x_i|^2/2$. A failed magnitude therefore costs at least $9/20$. For a failed direction, triangle and weighted Cauchy give at least $(6/5)^2/[2(1+40/71)]>9/20$ across two stars and the connecting bond. Either event appears in one of two adjacent nine-face windows. All nine faces contain the direction of the selected edge. Apply TM138 (1) at $1-1/\beta$ on a long cylinder before the stationary limit, and sum the two bounds.

### An actual redraw confined to the neighborhoods of the flags

Choose $L=O(\log(2+\beta))$ an integer large enough for the right of (5) at $L+1$ to be at most $1/2$. Let $B_D$ be projection on the exterior plus **all selected spins farther than $L$ in time from every pin of their own column**. Thus this update releases only the $L$-neighborhoods of the pins. Put $\tau=\tanh(1/8)$. Then
$
 (1-2\tau)(I-E_D)\le (I-S_D)+(I-B_D).                              \tag{6}
$
A specified column site is released by $B_D$ with probability at most $(2L+1)2\beta^{18}e^{-9(\beta-1)/20}$. Neither a uniform density bound on the released set nor a uniform length bound for its components is presumed.

Indeed, given the exterior, group successive pins at distance at most $2L+1$ into clusters. The clusters are almost surely finite at fixed side and coupling. In addition to recurring pins, one has recurring pin-free runs of any prescribed finite length, by forcing all links sufficiently near identity on a slightly larger finite block. The conditional probability against arbitrary data outside that block is bounded below by a positive constant at fixed size and coupling. Use disjoint blocks in both directions.

Read the vector of pins of each cluster, and the complete vector in each intervening far interval. They alternate, independently between columns. Integrate the other spins. Given its two neighbors each vector has its own weight and two end factors. This follows by cutting the one-dimensional chain at the read spins. Each connecting factor crosses exactly $L$ free coherent spins and has log cross ratio at most $1/2$, by (5). Changing one neighboring vector changes a conditional law in total variation by at most $\tau$, by the normalized likelihood-ratio bound of [FE293 §3](finite293.md). There is no bound required on the internal weights.

On the pin marginal, refill the far vectors and then refill the pins by clusters. This gives a positive self-adjoint operator, a conditional expectation followed by its adjoint. Couple each stage across two initial states independently at each updated vector by maximal coupling. With either zero, one or two different neighbors the disagreement probability is at most $\tau$ times their count by triangle. The supremum of the individual disagreement probabilities therefore drops by $(2\tau)^2$ per two stages. For a bounded function of $r$ pin clusters the oscillation after $n$ such pairs of stages is at most $2r\|f\|_\infty(2\tau)^{2n}$. The countably many simultaneous updates use the product conditionals since the other vector type separates all intervals. The spectral theorem and cylinder density now bound the centered norm by $(2\tau)^2$. The centered correlation between the two records is at most $2\tau$. Apply the same sum-of-projections argument as in §3 and integrate over the exterior to prove (6).

In particular (1) and (6) imply
$
 (1-2\tau)\|R_D g_h\|^2\le\|(I-B_D)g_h\|^2+2\tau C e(u)/h.
$
In (3) this forces $\liminf k\sum_{j=1}^9\|(I-B_{D_j})g_h\|^2\ge (1-2\tau)\eta/4$. This condition concerns a joint redraw of all the sparse neighborhoods, with every other selected spin fixed. It does not replace their total conditional variance by a sum of isolated probabilities.

[Finite tests for (6)](patch294.py) include the two-neighbor obstruction.

## 4. Decision and controls

With the rough values retained one can instead afford $k\le B M^2$. On a common segment use the compressions of $S_D$, with optional [SD209b §1](schedules209b.md) moves on links sharing no plaquette to unfreeze pins. For $\epsilon=1-\langle v,P^M v\rangle$, unit $v$, take $u=P^M v$, $h=M$. Then $e(u)\le\epsilon/M$ and $\|v(X_0)-g_M\|^2\le4\epsilon$ by positive spectral powers. The same proof yields $d_Q(v(X_0))\le(\sqrt8+\sqrt{2CB})^2\epsilon$. Therefore a fixed positive lower on these operations for every centered unit, uniformly for large sides along $M/m\to A>0$, would exclude a second vacuum and give a physical edge on a nontrivial total stationary match by the translated Gram limit and density as in [MC290 §4](critic290.md). The lower and that construction are open. The option of retaining rough spins makes a different operation. Dropping them in (1) on grounds of rarity has no justification.

Test [AE293 §5](adaptive293.md) with independent transverse noise variance **one** held fixed. Thus $U_t=\rho U_{t-1}+\xi_t$ with unit white noise, $B_t$ independent unit white noise, columns $(U\pm B)/\sqrt2$. Take no rough pins. For $u=\sqrt{1-\rho^2}\,U$ the time average is predicted by either column average with error variance $(1-\rho^2)/h$. Consequently every list using either column on the segment, with any additional observations of that column, obeys
$$
 d_Q(u_0)\le\big(\sqrt{2h(1-\rho)}+\sqrt{2k(1-\rho^2)/h}\big)^2 .
$$
At $\rho=e^{-g/m}$, $g>0$ fixed, $M/m\to A>0$, this tends to zero for $k=O(M^2/\ell^2)$, $h=\lfloor M/\ell\rfloor$, although the field is gapped. At $k=\lceil M^2\rceil$ independent fair choices give fixed loss on every centered unit. Indeed the maximal correlation of the two full histories is bounded by $\sup_\theta|(1-d)/(1+d)|\le1-c(1-\rho)^2$, $d=1+\rho^2-2\rho\cos\theta$, by the Fourier and Hermite proof in AE293. Compression and reduced observations only decrease the mean projection in form order. In the zero-deleted massless family $\rho=e^{-2\pi/(m L_{\rm phys})}$ at the first frequency, even $k=O(M^2)$ gives vanishing loss using $h=M$ as $L_{\rm phys}\to\infty$. Its independent modes including the cube in [GA30.5](activation30.md#limits-and-discrimination) also fail the logarithmic heat bound. A static sign common to all records defeats either schedule.

**Decision.** For the original shorter schedule, first test (3) on a single genuinely matched positive-wait unit. A vanishing left side there would retire the proposed universal lower even in a gapped theory. For the pinned operation keep the longer schedule. Neither (3) nor the single-site frequency bound settles the motion of the conditioned spins. No statement of a Wilson physical gap, matching or uniqueness follows without further inputs.

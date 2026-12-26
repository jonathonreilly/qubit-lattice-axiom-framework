# WA208. Allow the second test to see every wall

26 December 2026 UTC. OpenAI Codex, working argument. This addresses the request at the end of [SE209b](seams209b.md), b46eac5fd. We use a smaller mesh range, the arbitrary-pin comparison [PX114i (1)](pins114i.md), and the single-cell estimates proved below following [SV208b §§2–4](survivor208b.md) and [TB208b §§3,6](tube208b.md). The law is the stationary infinite-time Wilson SU(2) cylinder, actual Perron normalization, both spatial halves, all temporal links integrated in the row transfer, probability Haar, cost $\beta h_p=\beta(1-\operatorname{Tr}U_p/2)$.

## 1. An operator estimate with one unrestricted wall argument

Use the spatial grid of SV208b. The mesh $r+1$ divides the periodic spatial side $s\ge4(r+1)$, $r\ge2$. In each closed cube the private spatial edges have at least one strictly interior endpoint and the private time links are based at strictly interior vertices. All remaining links form $W$, the grid walls at **all times**. Put $D=E[\,\cdot\mid W]$. Use $\mathcal F_-$ for the closed past through spatial row $X_0$, $\mathcal F_+^d$ for the closed future from $X_d$. Include temporal links only when both endpoints belong. For sufficiently large $\beta$, set
$$
 a=\beta^{5/6},\qquad 2\le r\le\beta^{1/24},\qquad
 d\ge C\beta^2,\qquad \rho_d=C\exp[-c d\exp(-C r^3 a)].
$$
Then for **every** $F\in L^2(\mathcal F_-)$,
$$
 \boxed{\quad
 \| E[F\mid W,\mathcal F_+^d]-DF\|_2\le \rho_d\|F\|_2 .
 \quad}                                                           \tag{1}
$$
Equivalently the residual pairing is small against any second test of the walls and the future, even if it uses the walls to choose its amplitude and location. There is no factor in the number of cells or size of the support. The *first* test may use past walls, with no access to future walls. The bound is averaged over $W$. It does not give a uniform assertion at each fixed wall configuration.

In particular $DF$ is within $\rho_d\|F\|_2$ of a function of the walls up through $d$ and the one raw row $X_d$. Indeed the first term inside (1) is $E[F\mid W_{\le d},X_d]$ by the temporal Markov property. Consequently the orthogonal projection $D$ has an exponentially small operator block from the past to the orthogonal complement of the past through $d$. By time reversal the other direction holds too. At $\beta(m)\asymp\log m$ and any fixed $\alpha>0$, even $d=\lceil m^\alpha\rceil$ gives $\rho_d\le C\exp[-m^{\alpha-o(1)}]$ since $r^3 a\le\beta^{23/24}$. This rate does not concern the evolution of a signal *on* the walls.

## 2. Charge simultaneous failures before seeing the intervening walls

Take a strip of $n=\lfloor d/4\rfloor$ steps in the middle third of the gap. Call cell $i$ bad if **no** filling of its private links, including end rows, has total action at most $A n a$ in the closed cell strip, counting also all wall faces and both spatial end rows. $A$ is a fixed sufficiently large constant. The bad set $B$ is wall measurable by compact minimization. For every prescribed nonempty set $I$ of cells,
$$
              \Pr(I\subset B\mid\mathcal F_{\le1})
                             \le e^{-c n a |I|}.                   \tag{2}
$$
This is the extra estimate needed when the second test sees the middle. The conditioning includes every row in the past, and can also include arbitrary exterior pins away from the boxes used below.

In the actual path, the cost on the union of the cells' plaquettes exceeds $c A n a |I|$ on the event, since the multiplicity of a wall plaquette is absolutely bounded. Set $l=\lceil\beta^{1/6}\rceil$. First suppose $s\ge64l$. Partition space and time into boxes of side between $l$ and $2l$, assigning faces by initial vertex. At most $C n|I|/l$ boxes meet the list, since $r+1\le l$ at large $\beta$. Cover each box's assigned faces by a cube of radius $3l$ with outer pins at radius $6l$. Color the cubes in a bounded number $J$ of colors so expanded cubes in one color are separated by two steps. All miss the past through row one.

For any subset of faces in one inner cube, the log moment of $\exp(\sum\beta h_p/12)$ with identity outer pins is at most $C l^4\log(2+\beta)$. The numerator is at most one. Restrict every free link to a ball of radius $\beta^{-1/2}$ about identity for the lower bound on the denominator. By PX114i (1) with second event unrestricted, passing to arbitrary pins adds at most
$$
                    C\beta+C l^3\beta^{17/80}(\log\beta)^{3/4}.
$$
Both costs together are at most $C\beta$ uniformly in the chosen $l$. The bound concerns the full Gibbs specification, so further conditioning on the exterior of the separated cubes gives a product bound in each color. One color must cost at least $c A n a |I|/J$. Markov's inequality and the color count prove (2) since $\beta/l\le a$. This is where a growing action allowance replaces the fixed allowance used with two separated tests.

If $s<64l$, condition on the two spatial rows one step beyond the strip. The full spatial cylinder between them has log moment at the same tilt bounded by $C n s^3\log(2+\beta)+C\beta s^3$, uniformly in those rows. Use the same cap argument on every free link and charge all faces meeting either pin at their maximum. This is $o(n a)$ by $s^3\le C\beta^{1/2}$ and $d\ge C\beta^2$. Apply Markov directly to the union of the selected faces. This handles all the small sides too.

## 3. The conditional tensor estimate

At fixed $W$, the private paths form a product of cell laws. Indeed on a finite time interval with both end rows fixed the private variables separate. Each one-cell transfer with fixed walls after integrating private temporal links has density between $e^{-C\beta r^3}$ and one after dropping wall constants. A transition with future weight $h$ therefore dominates $e^{-C\beta r^3}h/\int h$ against Haar. Iterating from either end removes the endpoint dependence on fixed inner intervals at each finite side and fixed parameters. Integrating even a coupled end law then gives the claimed product in the limit.

For a good cell the conditional maximal correlation between its two private spatial rows at $0,d$ is at most
$$
                     C\exp[-c n\exp(-C r^3 a)].                    \tag{3}
$$
Here are details of the changed price. At fixed walls and any pinned private ends of the middle strip, its total action $S$ satisfies $E e^{S/2}\le e^{C n a}$. Indeed the numerator is at most one. Take a witnessing fill for the denominator, restrict all free links to caps of radius $\beta^{-1/2}$ about their witness values, and change the two end rows to the pins. The log loss is at most $C A n a+C n r^3\log(2+\beta)+C\beta r^3$ by the four-link triangle inequality and the affected end faces. This is $O(n a)$ in our range.

Use two conditionally independent paths of that cell given its walls. At each spatial row in the strip use the axial frame of SV208b (5), identity on the spatial boundary. The sum of squared differences of the two framed private spatial link arrays is at most $C r^3$ times the sum of both rows' squared spatial plaquette chords. Indeed straight interior rails from one wall trivialize the axial links except the final ones. Compare each transverse edge along the strip to that wall and each final axial product to its parallel line in a boundary face. The strips have area at most $C r^2$ and each plaquette occurs at most $C r$ times. Cauchy gives the assertion.

Keep spatial variables raw and translate the private temporal links by the adjacent frames. This preserves conditional Haar before weighting. Split at the $n$ temporal interfaces, giving the translated temporal links to the earlier block. Given the unordered pairs of blocks the two assignments are signs on an **open** chain, with couplings $K_t$ equal to half the log ratio of paired aligned and crossed weights. The exterior factors are unchanged by exchanging a whole end block. Equivalently first use identical remote pins on both paths and pass to the unique conditional law above. Only the later framed spatial edge changes in a crossed temporal face. By the preceding frame bound and the squared triangle inequality,
$$
 U=\sum_t |K_t|\le C r^3 (S_1+S_2),\qquad
 E[e^{cU/r^3}\mid W]\le e^{C n a}.
$$
The correlation of end signs is $\theta=\prod_t\tanh K_t$. For centered unit functions of the two rows the squared covariance is bounded by $4E[\theta^2/(1-|\theta|)\mid W]$. Indeed the covariance is half the mean product of the two replica differences. Average their relative sign first. The four assignments have probabilities $(1\pm\theta)/4$. Thus the mean of $(1-|\theta|)$ times the squared product of differences is at most 16 times the mean of the squared first reading in copy one times the squared second in copy two, which is one before the factor 16. Apply weighted Cauchy.

Except on conditional probability $e^{-c n a}$ one has $U\le C n r^3 a$. At least half the couplings then have magnitude at most $C r^3 a$, giving $|\theta|\le \exp[-c n e^{-C r^3 a}]$. On the exception use the deterministic $(1-|\theta|)^{-1}\le e^{C\beta r^3}$ by the single interface action range. This is absorbed by the exception probability. If the displayed typical upper exceeds $1/2$, enlarge the prefactor of (3) and use correlation at most one. This proves (3).

## 4. One end of the tensor expansion pays for all choices

First replace $F$ by $f=E[F\mid W_{\le0},X_0]$ in **both** conditional means of (1). By the Markov property, given $X_0$ its future is independent of its past. This is exact by taking conditional expectations first with $X_0$ adjoined. Similarly given $W,X_d$ the further future carries no more information. At fixed $W$ expand $f$ over the independent private variables in row zero. Let $p_i$ integrate coordinate $i$ under its conditional marginal at that row given $W$ and put
$$
             Q_I=\prod_{i\in I}(1-p_i)\prod_{j\notin I}p_j .
$$
The constant cancels. The conditional expectation to row $d$ preserves each tensor summand's index set, since each centered factor still has mean zero. Its norm on that summand is bounded above by (3) whenever $I$ contains a good cell. By orthogonality the remaining **squared** error costs at most
$$
                    \sum_{\varnothing\ne I}
                E[1_{\{I\subset B\}}\|Q_I f\|_{p}^2] .               \tag{4}
$$

Do not bound the norm in (4) by a function of the whole wall. Instead condition on all links except the private spatial links in row zero. Their laws $\pi_i$ are independent ordinary one-row heat baths. Each depends only on the row walls and the neighboring spatial and temporal data, all in $\mathcal F_{\le1}$. Define $Q_I^\pi$ by the same formula with $\pi_i$ replacing $p_i$, and $F_I^2=\|Q_I^\pi f\|_{\otimes\pi_i}^2$. This is measurable through time one, and $\sum_I E F_I^2=\|f\|_2^2$.

For every $I$,
$$
             \|Q_I f\|_p^2
                \le e^{C\beta r^3 |I|} E[F_I^2\mid W].              \tag{5}
$$
Indeed average $Q_I^\pi f$ over the neighbors given $W$, treating the retained coordinates as dummy arguments. For every subset of coordinates the average of the product of its heat baths equals the corresponding marginal given $W$, by disintegration. This marginal is a product by §3. Expanding the centering factors shows that the averaged function is exactly $Q_I f$. This uses that the parameters of $f$ outside the private row are fixed given $W$. Use Jensen. Only on coordinates in $I$ change the norm from $p_i$ to $\pi_i$. Every two heat baths with the same spatial wall have density ratios bounded by $e^{C\beta r^3}$ by the number of incident faces. The same bound holds for their mixture $p_i$ against each one. This proves (5), first on bounded functions and then by contraction and truncation at fixed finite size.

Insert (5) into (4), using that the indicator is wall measurable. Now (2) applies against $F_I^2$ for each $I$. Since $C\beta r^3$ is absorbed in $c n a$, the result is at most
$$
           \sum_{\varnothing\ne I} e^{-c n a |I|} E F_I^2
                             \le e^{-c n a}\|F\|_2^2 .
$$
Combining with (3) proves (1). This differs from the two-ended argument in SE209b. No projection at the second end is charged and no sum over subsets survives.

## 5. What remains

**Two exterior directions.** For any integer $b\ge0$ let $F$ use links of the closed interval $[0,b]$, and let $Y$ consist of the closed past through $-d$ and the closed future from $b+d$. Under the same hypotheses, with absolute constants enlarged,
$$
 \|E[F\mid W,Y]-DF\|_2\le \rho_d\|F\|_2 .                         \tag{6}
$$
Condition inside first, reducing $F$ to the function of the walls in $[0,b]$ and its two spatial end rows obtained by averaging the open interior given those data. This is exact for both means after adjoining the end rows, by the conditional Gibbs rule. For $b=0$ there is only one row. At fixed $W$ it suffices to predict from the two remote spatial rows. Again the cell paths are independent.

Use one middle strip on each side of the interval. Declare a cell bad if either strip fails. For a list of bad cells choose a failing side per cell, then at least half the cells use one side. Apply the proof of (2) on that side conditioning through one step beyond the central interval in **both** directions, and absorb the $2^{|I|}$ choices. In the two-copy argument of §3, take all the central blocks together, and both outer blocks together with a common exchange sign. With the same remote pins for both copies their exterior factors are invariant under this exchange. The two strips now form a cycle. The relative correlation is $(p+q)/(1+pq)$ for the two products of hyperbolic tangents, by multiplying the two arc weights proportional to $1+p\sigma\tau$ and $1+q\sigma\tau$ for central and exterior assignments $\sigma,\tau$. Its magnitude is at most $|p|+|q|$, and the reciprocal distance of its magnitude to one is at most $e^{C\beta r^3}$ since the two hyperbolic angles add and each is bounded in modulus by the smallest coupling magnitude on its arc. The same moment bound applies on each strip. Thus (3) holds for the pair of central rows against the pair of exterior rows.

Use (4)–(5) on the two central end rows together, integrating the private variables of just these rows in the heat baths and retaining everything else. Use one row at $b=0$ and a joint two-row heat bath even at $b=1$. Each heat bath uses at most twice the original number of incident faces even for adjacent end rows, and factors by cell. The function's extra wall parameters are fixed given $W$ and its local squared norms use only the central interval extended by one step in each direction. This proves (6) uniformly in $b$. In particular $DF$ is within the stated error of a reading of $[-d,b+d]$ alone, since the first mean in (6) depends only on its walls and the two remote boundary rows.

For an arbitrary unit $v=v(X_0)$ and any $d$ as above put $v_d=v(X_d)$. Since $D$ is an orthogonal projection, (1) gives
$$
 \|(1-D)v\|_2^2
 \le \|v-v_d\|_2^2+2\rho_d .
$$
For example expand the squared difference of the two residuals, use (1) on the cross term and drop the nonnegative second residual. The argument works on each translate of the grid. With any fixed average $K$ of these projections it controls $\langle v,(1-K)v\rangle$ in terms of the actual time loss. An upper on the return of $K$ on every slowly evolving centered state still requires an estimate on how much information the translated walls have in common. If a static bit is on every wall then (1) is exact for that bit with zero residual, while no time loss occurs. The same obstruction in the limit holds for a shared two-state coordinate with single-step eigenvalue $e^{-1/m^2}$. These are logical controls only. No physical exponential decay of the surviving wall signals, nontrivial total matching or continuum spectral edge is proved here.

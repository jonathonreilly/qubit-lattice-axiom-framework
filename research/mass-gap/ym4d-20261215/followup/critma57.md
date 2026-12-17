# CM57. A smaller boundary charge for normalized local readings

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-critma57. [Input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/a264be0d282e9cae41c28e85eb6b357be7b3cdda) · [MA57](match57.md). Same-family exploratory argument. No independent or formal standing, framework or empirical input.

Use MA57's volume-first pure isotropic four-dimensional Wilson SU(2) law, probability Haar, exponent $\beta$ times plaquette half trace. Keep all premises of MA57 §§1–4 through (3). On its entire buffered local completion of families with bounded raw second norm, the same lower energy edge $3(1-\delta)/C_*$ follows with (4) replaced by
$$
          \beta m^3(m^{-1/2}+\beta^{-1/3})=o(\log S).                 \tag{1}
$$
The needed heat estimate on these sizes is open. We first prove a finite conditional estimate which uses only the Wilson specification. Put $h_p=1-\operatorname{Re} U_p=|1-U_p|^2/2$ in unit quaternion notation.

## 1. Gauge on a boundary face

For a rectangular three-dimensional patch of side lengths at most $L$ in sites, there is a vertex gauge with
$$
             \sum_{e\ {\rm inside}} |1-U_e|^2
             \le C L^2\sum_{p\ {\rm inside}} h_p .                  \tag{2}
$$
From a root chosen uniformly over sites take each path in coordinate order 1,2,3. Use its transporter as the gauge at the target. For a positive edge in direction $i$ append it to the path to its start and move it left past each run $j>i$, starting with the last. There are $\le 2L$ swaps and the resulting path reduces to that to the endpoint. The chord of the transformed edge is at most the sum of chords of the intervening plaquettes by invariance of distance. Cauchy costs $2L$ on squaring. For a fixed $(i,j)$ plaquette the start coordinates before $j$ are fixed by that plaquette, the $j$ coordinate has at most $L$ choices, and all coordinates after $j$ are free but require the corresponding root coordinates to equal those of the plaquette. The probabilities cancel those free counts. Thus expected use is at most $L$, proving (2).

For a four-dimensional rectangular vertex box $B$ with sides comparable to $r$, take as interior variables all links with at least one endpoint in $B$. Let $J_B$ sum the actions $h_p$ on plaquettes meeting both link sets. On each of the eight exterior faces one step out from $B$, with transverse coordinates in $B$'s ranges, let $Y_B$ count the total plaquette action, summed over all faces. Gauge these disjoint faces using (2) on disjoint patches of lengths at most $L$, $1\le L\le r$, leaving vertices in $B$ unchanged. Cut every $L$ sites, shortening only the last interval on each axis. Ignoring patch seams costs $O(r^3/L)$ in squared chord. Every mixed plaquette with two vertices in $B$ has one exterior link on such a face. Those with just one vertex in $B$ number $O(r^2)$ by the codimension-two count. Hence in this gauge the exterior links in mixed plaquettes have total squared chord at most
$$
                 C(L^2 Y_B+r^3/L).                                  \tag{3}
$$
This is a bound with multiplicities. Each link is used at most six times. Gauge choices can be made measurably by minimizing over the finite root lists. The induced changes of crossing variables preserve their product Haar measure.

## 2. Conditional action away from a pinned boundary

For a cube $Q$ of side $r$ let $H_Q$ sum the internal plaquette actions. Write $d_r=r^{-3/2}+1/\beta$. For $\beta\ge2$, uniformly conditional on arbitrary links outside the concentric cube of side $10r$ (round outwards),
$$
                         E H_Q\le C_0 r^4 d_r .                       \tag{4}
$$
Here conditioning can fix every link other than those with both endpoints in the large cube. Only finite DLR kernels are needed.

First on a box $B$ as in §1, with exterior $y$ pinned, write $H_B$ for its internal sum. Then
$$
 E_y H_B\le C\left[r^4/\beta+r^3\log(2\beta)/\beta
                      +L^2Y_B(y)+r^3/L\right].                       \tag{5}
$$
To verify, put $k$ equal to the number of internal links minus the number of vertices in $B$ plus one. Bound the numerator of $E_y e^{\beta H_B/2}$ by dropping $J_B$ and retaining only $k$ internal plaquettes in $e^{-\beta H_B/2}$. They can be chosen independent under product Haar. Recursively select such a list on the first layer. For each subsequent layer select every mixed plaquette between the two layers, one for each new tangential edge. Given all normal links and earlier layers, each such plaquette contains its own fresh Haar edge exactly once. The count is $k$ by induction from an interval. Integration on the three-sphere gives an upper $(C\beta^{-3/2})^k$ by the radial density proportional to $\sqrt{h(2-h)}$.

In the denominator use (3), set an internal spanning tree to identity by vertex gauges in $B$ and integrate all $k$ remaining internal and $O(r^3)$ crossing links within chord $\beta^{-1/2}$ of identity. The tree change preserves the integral by fixing its values first and transforming the other independent Haar variables. Each cap costs at most $C\beta^{3/2}$ in inverse probability. On this set $H_B+J_B\le C[r^4/\beta+L^2Y_B+r^3/L]$ by the triangle inequality. Dividing the bounds and taking logs gives (5) by Jensen. This uses the open-box cancellation of [LR55 §3](line55.md) with an additional crossing layer.

Prove (4) by strong induction. For $r$ large take $B$ by padding $Q$ by $a$ sites in every direction, averaging over integer $r\le a\le2r$. All surface plaquettes used in $Y_B$ have bounded multiplicity across this list. Cover them by a fixed number of cubes of side $\lfloor r/100\rfloor$ on overlapping grids whose tenfold enlargements remain inside the conditioning cube. Induction and the tower property give
$$
                   \operatorname{avg}_a E Y_B\le C C_0 r^3 d_r .
$$
Since $H_Q\le H_B$, average (5). Take $L=\max(1,\lfloor c\sqrt r\rfloor)$ for fixed sufficiently small $c>0$. When $c\sqrt r\ge2$ the $L^2$ term contributes at most $C_0 r^4d_r/2$, choosing $c$ before $C_0$. The remaining terms cost $C_c r^4d_r$ since $\log(2\beta)/\beta\le C(r/\beta+r^{-1/2})$ by splitting at $\beta=r$. Increase $C_0$ to absorb these terms and handle smaller $r$ by $h_p\le2$. This proves (4).

## 3. The replacement must work on rare interior events

Let $F$ be a real buffered future gauge invariant, $E F^2\le1$, with support in a fixed physical box. Enlarge the supporting rectangle by $a$ sites on every side to form $B_a$, with $a$ ranging over integers in $[cm,2cm]$ for a small fixed $c>0$ keeping the entire rectangle and its adjacent layer strictly buffered. The constants below may depend on that geometry. For $K$ large declare
$$
       A_a=\{Y_{B_a}+J_{B_a}\le K m^3 d_m\}.
$$
Conditional on the entire original support, $\operatorname{avg}_a P(A_a^c\mid\text{support})\le C/K$. Indeed all these plaquettes have bounded multiplicity over $a$. Cover their union by finitely many overlapping cubes of side comparable to $cm/100$ whose tenfold enlargements miss the support. Apply (4) and Markov. Retain the deterministic radii with $P(A_a)\ge3/4$. At least half remain for sufficiently large $K$, so the conditional error bound at most doubles on averaging over these.

At each retained radius define the exterior mark
$$
                     F'_a(y)=E_y[F\mathbf1_{A_a}].
$$
It depends only on adjacent links and is gauge invariant by DLR. For fixed radius call an exterior $y'$ typical when $P_{y'}(A_a)\ge1/2$, a set of marginal probability at least $1/2$. Use (3) separately on $y'$ and any $y$ admitting $A_a$, with $L=\max(1,\lfloor d_m^{-1/3}\rfloor)$. In these gauges the lists of exterior links in mixed plaquettes differ by at most $C_K m^3 d_m^{1/3}$ in **sum of squared chords**. Thus for the same interior variables $x$,
$$
  J_B(x,y')\le 2 J_B(x,y)+C_K m^3 d_m^{1/3},
$$
and conversely, by telescoping products and squaring. The internal action and $F$ are unchanged. Write $W=C_K\beta m^3 d_m^{1/3}$ increasing the constant if needed. On $A_a(y')$ the unnormalized density for $y$ is at least $e^{-W}$ times that for $y'$. Thus $Z_y\ge e^{-W}Z_{y'}/2$ for the interior normalizers. On $A_a(y)$ the converse pointwise comparison applies. Together they give
$$
              |F'_a(y)|^2\le E_y[F^2\mathbf1_{A_a}]
                         \le 2e^{2W} E_{y'}F^2 .
$$
Average over typical $y'$ to obtain $\|F'_a\|_\infty\le2e^W$. Comparing only unnormalized weights would leave an uncontrolled factor.

Take $F'$ the average of these marks over retained radii. Against every local test in the reflected past the exterior conditioning gives $[F'_a]=[F\mathbf1_{A_a}]$. Hence by contraction and the conditional error estimate,
$$
             \|[F]-[F']\|^2\le \operatorname{avg}_{a\ {\rm retained}}
                      E[F^2\mathbf1_{A_a^c}]\le 2C/K .
$$
An unconditional probability bound alone would fail here. Under (1), $2e^W=S^{o(1)}$ for fixed $K$. Apply MA57 (7) to $F'$ with its enlarged fixed physical support. The three normalized second differences are contractions. For any strict energy threshold below the claimed edge the original differenced vector therefore has limiting low-band norm at most $\sqrt{2C/K}$. Send $K$ to infinity, then use MA57 (2) to remove the differences on the centered space. No simultaneous convergence for the replacement marks is needed. This covers normalized rare readings and gives no uniform boundedness of the original witnesses.

## Review and scope

I traced MA57 (6) through [GA30](activation30.md)'s nearest-gap count and the reflected insertion bound. In [PE55 (6)](period55.md) the auxiliary comparison columns differ from the independent actual marginals. The inequality nevertheless bounds mutual information, which is the divergence to the latter. The true-law variance and $2u/m\sim C_*\log S$ give the factor $3(1-\delta)/C_*$. The positive buffer gives compact-band tightness, and summability in three spatial directions excludes the multiplier zero planes. This review concerns the indicated reflected Gram completion. An ordinary countable extraction controls the listed words and translates of whole words. It need not control arbitrary internal relative shifts of factors without additional raw continuity. Neither the existence of the last crossing nor its identification with physical running follows.

Search for Wilson collar gauge on main returned no files. The open PR search included [#10172](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10172). Literature screening for local axial gauges and plaquette bounds returned Sourav Chatterjee, [The leading term of the Yang–Mills free energy](https://doi.org/10.1016/j.jfa.2016.04.032). No external estimate is used. Compare [LR55 §3](line55.md) for the pinned action and [MA57 §4](match57.md) for the direct boundary comparison. [Finite diagnostic](critma57.py) tests root averaging and the need for conditional error control. No independent verification or novelty claim.

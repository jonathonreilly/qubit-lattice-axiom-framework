# SH164i. All probabilities on complete records below the square-root scale

22 December 2026 UTC. OpenAI Codex. Working proof, verification pending. Use the ordinary volume-first four-dimensional SU(2) Wilson laws and **all** axial, momentum and whole-row hypotheses of [TF164i](turn164i.md), including its inputs [PL163i](plane163i.md) and [BX163i](box163i.md). Use [TC164i](tile164i.md), [AD164i §§3–4](adaptive164i.md) and [RT163i (1)–(2)](return163i.md). No prescribed running or continuum identification.

## 1. Claim

Fix $0<\eta<1/40$, $A,b>0$ and let $m\to\infty$, $m\le\beta^{1/2-\eta}$. On two full reflected records of width at most $A m$ with empty time gap $t\ge bm$, use the uncentered artificial transition $K_t$ of [CR60](critic60.md). For every invariant record event $E$ of ordinary probability $p>0$, there are constants $c,\sigma>0$ independent of the cutoff, event, gap and positive integer lag $j$ such that
$$
 \boxed{\qquad
        \frac{\langle 1_E,K_t^j 1_E\rangle}{p}
                       \le C p^c+C\beta^{-\sigma}.
 \qquad}                                                          \tag{1}
$$
In particular the shrinking-event coefficient is zero on this calibration, including **all** probabilities below the floor of RT (2). The same follows for raw units supported there, by [CR60 §2](critic60.md)'s double layer bound with $z=\min(1,Cp^c+C\beta^{-\sigma})$ and upper $z(1-\log z)$. The test may depend on every link in the four-dimensional record. This does not show a power of $p$ alone throughout the extreme tail, a likelihood moment above two, or the corresponding result at a growing last crossing. The scale here carries the gapless sector of [LS160i](signal160i.md).

For $m<\beta^{1/5}$ use [SR161i §1](return161i.md). Henceforth take $\beta^{1/5}\le m$. For $p\ge\exp(-\beta^{1-\eta/8})$ use RT (2) with margin $\eta/8$. It suffices to treat one step below that threshold, since $0\le K_t^j\le K_t$ as forms on the full invariant space.

## 2. Two ordinary samples and one exceptional shell

Put $d=\eta/1000$, $w=\lfloor m\beta^{-d}\rfloor$. Enclose the right record by a cube of radius $M\asymp m$ with clearance at least $5w$, keeping a time gap at least $bm/2$ to the other record. This is possible by centering the time interval of the enclosing cube so its **front** extends only $6w+O(1)$ before the record. Its center need not be the record center. Work in coordinates based at this cube center. Take the eight closed face strips of inward width $4w$ in the enclosing cube. Call the shell good if on each strip there exists a frame with shortest logs of fourth norm at most $\beta^{-\eta/2}$. No such requirement is imposed on the core.

Write $\mathcal A$ for the two reflected events together in sample one, and take sample two independent and ordinary. In this pair of ordinary fields,
$$
 (\mu\otimes\mu)(\mathcal A,\ \text{some shell bad})
                    \le C p\beta^{-\sigma_1}                        \tag{2}
$$
for some $\sigma_1>0$. For the first field and a specified failing strip use the right reading $1_E 1_{\rm failure}/\sqrt p$ on the enlarged cube. Its raw second norm is at most one. TF §3 supplies the failure probability. Apply TF (1) **in the original time direction** and reflection Cauchy against the left $1_E/\sqrt p$, then sum over the eight strips. For the second field use independence, TF §3 and $\mu(\mathcal A)\le p$. No small probability is being divided into a single-strip error here. In particular (2) does not require the tilted law to have a bounded density on this shell.

## 3. Compatibility of eight frames

On a good shell one can choose **one** frame on all links in the layer of inward depths $0$ to $3w$ with
$$
                  \|\log U^g\|_4\le\beta^{-\eta/3}.                 \tag{3}
$$
Here and below one can minimize the fourth sum measurably by compactness as in PA §3. We prove existence first. Write the eight frames as unit quaternions $g_i(x)$ with small fourth norm of $g_i(x)-U_{xy}g_i(y)$ on strip $i$. On any pair of nonopposite faces the overlap is a rectangle with two side lengths $4w$, the other two $2M$. The gradient of $g_i^{-1}g_j$ there has fourth norm $\le 2\beta^{-\eta/2}$. Its oscillation is at most
$$
                 \Delta=C(1+\log\beta)(m/w)\beta^{-\eta/2}.
$$
Indeed on a cube of side comparable to $w$ telescope point-to-average over nested dyadic radii, using first-norm Poincaré and Hölder in dimension four for cost at most $C\|\nabla f\|_4$ per radius. At an edge or corner intersect the neighborhoods with the cube, retaining comparable volumes. Join two points of the overlap by $O(m/w)$ overlapping such cubes inside it, also near the ends. This proves the estimate without assuming bounded aspect of the full overlap.

Choose one value $a_{ij}$ per overlap for this transition and $a_{ji}=a_{ij}^{-1}$. Products on triangles of three different axes differ from identity by $O(\Delta)$ by evaluating all three at a common vertex. Choose face $+1$ as base (number the four axes 1 through 4). Rotate each adjacent frame on the right by $a_{i,+1}$. These frames agree within $O(\Delta)$ on their overlaps by the triangles. For $-1$ use the path through $+2$, rotating by $a_{-1,+2}a_{+2,+1}$. Agreement with another neighbor of $-1$ follows by the triangle with $+2$ whenever these two neighbors have different axes. For $-2$ pass through $+3$ using two triangles instead. Thus every adjacent pair agrees to this accuracy after constant rotations.

At a vertex in the required layer give strip $i$ weight $(4w-\text{depth from face }i)_+$ and divide by the sum. This sum is at least $w$, so normalized weights change by $O(1/w)$ per link. Normalize the weighted average of the rotated frames to unit length. Its length before normalization is at least $1-O(\Delta)$ by their agreement. On an edge any strip used at either end contains both endpoints. The chord of the new frame is bounded by a constant times the sum of their original chords plus $C\Delta/w$, by subtracting a common frame in the weight differences. The fourth norm costs at most
$$
       C\beta^{-\eta/2}+ C m\Delta/w\le C'(1+\log\beta)
                            \beta^{-\eta/2+2d}.
$$
Shortest log lengths are bounded by a constant times chords, proving (3). The construction does not extend a frame through the enclosed event.

## 4. A more accurate restricted integral

Use TC for a tile of side $l\le C m$. Replace its two thresholds $\tau,10\tau$ by $\beta^{-\eta},10\beta^{-\eta}$. Then in both bounds of TC (1) replace $C\beta$ by
$$
                             C\beta^{1-\eta/2}.                     \tag{4}
$$
In detail, the witness, the extended boundary change and the harmonic extension give fourth norms at most $C J^{C_0}\beta^{-\eta/4}$ by TC §§2–3, $J=1+\log(2\beta)$. The relative co-closure of [PA160i §2](pinned160i.md) preserves a constant times that bound. Thus the whole restricted event is covered with chart radius $\rho=\beta^{-\eta/8}$. The Jacobian and the quadratic exponential of TC (4) cost $O(l^2)$ in log. The deterministic $B(Hb)$ costs $O(J^3\beta^{-3\eta/4})$ before multiplication by $\beta$. Each differentiated color in TC (5) costs at most $C\beta\rho^4$ in log, and likewise the quartic remainder. For the lower, $E\|X\|_4^4\le C l^4/\beta^2=o(\rho^4)$ still puts mass at least half inside $\rho/2$. The same conditional sign cancellation works. This proves (4) for the restricted old upper and unrestricted new lower, with the same harmonic quadratic form in each. No unconditioned upper for a high-energy wall is needed.

## 5. Exchanging through the good layer

In the common frames from (3) choose a uniform lattice grid shift modulo $l=\lfloor w/20\rfloor$ and a uniform integer radius $j_0$ in $[M-2w,M-w]$, independently. Use **all** side-$l$ cubes cut at that radius as in AD §3, with no subdivision. Every such tile is strictly within the layer of (3), and the number is at most $C(m/w)^3\le C'\beta^{3d}$. For each pair of good draws there is probability at least $1/2$ in this geometry of having both
* the TC test $F_T\le\beta^{-\eta}$ on both arrays of every cut tile in the chosen frames,
* the sum $D_*$ of the two-copy quadratic change bounds of [HW161i (3)](wall161i.md) at most $\beta^{-\eta/4}$, allowing arbitrary new straddling wall logs of length $\le\beta^{-1}$.

Indeed for **all** grid cubes that could be cut at any allowed radius, the expected sum over the shift of their $F_T$'s is at most $C\beta^{-4\eta/3}$ by (3), bounded incidence and wall probability $O(1/l)$ for each fixed link. The first test thus fails with probability $O(\beta^{-\eta/3})$ even when required on every candidate. For a passing shift there are at most $C\beta^{3d}$ candidates, since the interval has length $O(l)$. Average each quadratic change over the radius before selecting the cut tiles, taking zero off a cut. As in AD (4) this costs at most
$$
   C J l^{-1}\left(\sum_{\partial T}|b|^2+l^3\beta^{-2}\right)
      \le C' J(\beta^{-\eta/2}+l^2\beta^{-2})
$$
per candidate, by Cauchy with the first test and counting both copies. Since $3d<\eta/4$, Markov proves the assertion.

Fix a geometry. The integrated exchange of AD §4 on its passing portion gives
$$
 p^2\ \ge\ e^{-\beta^{1-\eta/5}}\,
       (\mu\otimes\mu)(\mathcal A,\ \text{both shells good, geometry passes}).
                                                                    \tag{5}
$$
To see the normalization, condition outside a larger finite cube containing both events and the layer in each copy. The outer variables are unchanged. The old first sample has both events, the old second has neither constraint. Exchange all retained links inside the cut between samples and integrate tile interiors and straddling walls. Every link of the right event is retained and exchanged. The left event stays in sample one. The unrestricted new event after integrating the unchanged exteriors thus has probability $p^2$. The conditional partition functions are identical before and after this comparison.

At fixed retained fields and old straddling walls, bound the old selected integral by the product of the restricted upper integrals in §4. For every draw realizing the selection those uppers hold in its boundary frames for the **entire** selected integral, as in AD (5). Use the lower on every new tile with retained links permuted and straddling walls integrated on log caps of radius $\beta^{-1}$ in those frames. New walls satisfy the required threshold since $2\beta^{-\eta}+Cl^3\beta^{-4}\le10\beta^{-\eta}$. The caps cost $O(J l^2)$ per cut tile in negative log, including both samples. With (4) and the test on $D_*$ the total log price is at most
$$
       C\beta^{3d}(\beta^{1-\eta/2}+J l^2)+\beta^{1-\eta/4}
                                       \le\beta^{1-\eta/5}
$$
eventually. Average in the old selected interiors, integrate the old straddlers against probability Haar, and restore the unchanged remainder weights. This proves (5). The capped measure on the left may be chosen anew for each witness because the unrestricted integral dominates each choice. No Jacobian for a gauge chosen from the interior has been discarded.

Average (5) over geometry, use the probability at least $1/2$ and insert (2). Consequently
$$
          \mu(\mathcal A)/p\le C\beta^{-\sigma_1}
                                    +2p\exp(\beta^{1-\eta/5}).
$$
Below the RT threshold this last term is smaller than any inverse power. This proves (1). The power gaps for the chart, the grid and the probability floor are all fixed before taking the cutoff limit.

At a proposed growing last crossing, $\sqrt\beta$ need no longer dominate the box by **any** fixed power. Small gauges on these eight whole strips are then unproved, as is a torus comparison for their insertions at the required size. Applying the estimate to subboxes separately cannot replace (2) for that full record. Neither the unrestricted physical CR60 test nor a positive continuum spectral edge follows.

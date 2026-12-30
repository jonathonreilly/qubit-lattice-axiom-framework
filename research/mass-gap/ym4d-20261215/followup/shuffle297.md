# PS297. Shuffling every link and shuffling a whole endpoint have different costs

30 December 2026 UTC. Same-family working argument, ordinary isotropic pure SU(2) with the normalization, independent stationary paths and labeled starts of [DS297 §1](decode297.md). [Tests](shuffle297.py) and [source comparisons](sources297.md). We give a two-sided comparison on **all** invariant row $L^2$, including arbitrarily rare normalized survivors after any wait, without conditioning all candidates on one common start.

## 1. Separate lists of exact raw links

At each post-start link through step $M$, including each temporal link at steps $0$ to $M-1$ and all spatial links on the **last** row, retain the multiset of the $r$ raw matrices. There is no common order even within the last row. There are $D=4MV$ lists, $V=s^3$, even $s\ge4$, $M\ge1$, $\beta>0$. Write $\mathcal U$ for this data together with the labeled starts. Another option keeps just the $D=3V$ separate final-row lists and the starts. For $F=f(Y_1)$ on the original endpoint of path 1 put $L=\|f\|^2-\|P^M f\|^2$. Define
$$
 k=\lfloor(r-1)/8\rfloor,\qquad p=e^{-12\beta},\qquad
 a=\frac{1-(1-p)^{k+1}}{(k+1)p}.
$$
Then
$$
 \boxed{(1-a)^D L\le E\operatorname{Var}(F\mid\mathcal U)\le L.}   \tag{1}
$$
In particular $r\ge1+8\lceil D e^{12\beta}/\epsilon\rceil$ costs at most relative loss error $\epsilon$ for any $0<\epsilon<1$. This replication count is polynomial in $m,s$ for $\beta\asymp\log m$ and $M=O(m)$, but each copy requires an actual length-$M$ path and a stationary initial draw.

**Proof.** Predicting from the first start gives the upper by the true transition. For the lower give the predictor extra information. Color the recorded links by direction and parity of the sum of the coordinates of the tail, eight classes. Distinct links of the same color share no face. Allocate $k$ **different** auxiliary paths per color. Extend each auxiliary path by one more step and reveal its entire extended history except the recorded links of its allocated color. Reveal unused auxiliary paths fully. No extension of path 1 is seen. The initial conditional variance still has expectation $L$. Given these data, all unrevealed auxiliary spins are conditionally independent, by the ordinary Wilson specification with the extra step restoring the last full action. Each has Haar density
$$
 g(x)=e^{h\cdot x}/m(|h|),\quad |h|\le6\beta,\qquad
                   m(t)=\int e^{t x_1}\,dx.
$$
The displayed expression also applies to a temporal link, with its six incident faces. The stationary Perron factors at the two ends of the extension do not involve any unrevealed auxiliary spin.

Process the lists in fixed order. Conditional on everything yet revealed, the current path-1 spin has a mixture density $q$ of these same six-face laws. Indeed condition on the rest of the first path and one more step, then integrate. Earlier disclosures depend on that path only through previously processed spins, starts and independent randomness. The $k$ auxiliary spins here are still independent of the first path and each other. Every auxiliary density satisfies $g\ge p q$, since $e^{t}/m(t)$ increases and $e^{-t}/m(t)$ decreases for $t\ge0$ by the logarithmic derivative bound of one.

Use the conditional decompositions $g=pq+(1-p)g'$ independently, revealing flags and the labeled failed values. This is a coupling of the already specified conditional laws. It depends on the conditional density $q$, never on the unobserved value. Given the flags, $B\sim\mathrm{Bin}(k,p)$ successes before conditioning on their count, reveal their values and the actual spin together as an unordered pool. This refines the required list because all other entries are known. The pool consists of $B+1$ independent $q$ samples with the identity of the target hidden. Thus the prediction is the average over the pool of the regression of $F$ on that spin given the previous information. The flags and failed values alone reveal nothing further about $F$. By variance of an independent average, the new explained variance conditional on the past and flags is at most the previous residual variance divided by $B+1$. Its expected fraction is bounded by
$$
                  E(1+B)^{-1}=\int_0^1(1-p+pt)^k\,dt=a.
$$
Iterating, then forgetting the extra data, proves (1). The auxiliary sampling is a proof of a bound on the raw records. It is not a claim that the conditional regressions can be computed cheaply.

## 2. Even one common order changes the conclusion

For the sparse tuple record of DS297 (not the separate lists above), an elimination step removes **every** restriction on the invariant unit $v$. On $8\mid s$ and sufficiently large $\beta$, for any fixed set of $W$ matching edges,
$$
                   L_D(v)\le C M r^4 e^{-cW\log\beta}.              \tag{2}
$$
Here $D$ in the subscript refers to DS297's record. At each step maximize the number of consistent quadruples in a full matching of the four lists. Include an arbitrary permutation on ties. Under the tilt $|v(Y_i)|^2$ all false consistency bounds of DS297 §3 hold unchanged, since every independent vertex gauge preserves the tilt. Require true consistency only for paths **other than** $i$. If all these pass and all false quadruples fail, every maximizing permutation must include the $r-1$ known matches. The last quadruple is then forced even if it failed the test.

For each unweighted path use [ST227 (2)](tilt227.md) on the $W$ distinct temporal faces of one step and pass to stationary time first. If half the chords exceed $\tau/2$ the sum of their $H_p$ is at least $W\beta\tau^2/16$. Hence the probability of true failure is $\le\exp(CW-cW\beta^{11/12})$. Apply a union bound and DS297's permutation squared-error argument. This proof needs only the weaker $\exp(C W\log(2\beta))$ moment cost, obtained by the same cell reflection proof using the crude full pressure lower from restricting all links to $\beta^{-1/2}$ caps. In the original uniformly sampled version of DS297 one can instead use its whole-matching bound on the $r-1$ unweighted paths with no ST227 input, again avoiding the band condition.

## 3. Two paths with no tuples inside

For $r=2$ keep whole unordered final rows but give only **separate individual** unordered link pairs inside a fixed $W\times M$ planar rectangle of temporal faces, $1\le W<s$. Keep labeled starts. Under ST227 the conclusion (2) without the $r^4$ factor still holds on **bounded** invariant units with an extra factor $\|v\|_\infty^2$. In this paragraph use exact links. The proof below does not extend that conclusion to arbitrary one-end tilts. It shows why an interior shuffle alone is insufficient.

Assign the two possible labels to each pair, fixing the actual labels at the bottom and requiring one whole order across the top. Minimize the number of faces failing the test that both assigned chords are at most $\tau$. Compare any minimizer to truth by edge bits $\sigma_e$ indicating swaps. The bottom bits are zero. Mark faces whose four bits are not constant and join marks sharing a vertex. Each component $C$ of marks can be removed on its own, leaving all face patterns elsewhere unchanged up to a simultaneous swap.

To see this, use the planar graph of edge midpoints joined between consecutive sides of a face. Prescribe on each such adjacency the mod-two difference of the two bits if its face is in $C$ and zero otherwise. Sums around bounded cells vanish. Around face diamonds they telescope. Around interior vertices all incident marked faces belong to one component, and an unmarked face contributes zero anyway. These cells generate cycles by summing interiors. Hence integrate the differences to bits $\eta_C$, starting at zero on the first bottom edge. Along the bottom the changes between neighboring edges sum to zero by the same component argument at their shared vertex, using the path through the vertical edge there. Likewise $\eta_C$ is constant along the top. The sum of $\eta_C$ over components is $\sigma$. Thus a wrong top order requires some $C$ changing its bit from bottom to top, hitting every column by following horizontal edges up it. In particular $n=|C|\ge W$.

Flipping $\eta_C$ restores truth up to simultaneous swaps on $C$ and preserves the objective outside. Minimality implies at least half of $C$ are bad, meaning a true chord above $\tau$ or some nonconstant mixed assignment with chord at most $\tau$. Indeed all other faces change from failing to passing. Among the bad faces at least $n/8$ are vertex disjoint by the four coordinate parities in the rectangle. For fixed such faces and choices of bad reasons the probability is at most $(C\beta^{-1/8})^{\lceil n/8\rceil}$. Use an independent Haar rotation at a switch corner of each mixed face, leaving true actions invariant. Apply ST227 (2) to the remaining true failures on each sheet. The choices of subsets and reasons cost at most $C^n$. The component hits the first column, so there are at most $M\,8^{2(n-1)}$ possibilities by a depth-first spanning walk. Summation gives $C M\exp(-c W\log\beta)$ error. Each incorrect assignment costs at most $4\|v\|_\infty^2$. No independent Wilson face probabilities were multiplied.

## 4. Controls and choice

For the endpoint-only **separate** lists, take two stationary trajectories of independent fair signs with one-coordinate interval ratios $0\le u_i<1$. For sign $i$ with $u=u_i$, the conditional loss given both starts and the unordered endpoint pair is, in expectation,
$$
                    \frac{1-u^2}{2(1+u^2)} .
$$
Equal starts give $(1-u^2)/2$ by the average of two conditional samples. Opposite starts give $(1-u^2)^2/(2(1+u^2))$ by the two possible orders, and the cases have equal probability. On the whole centered tensor product the minimum is the least of these losses, since the conditional expectation operator factors, the constant direction has squared singular value one and the other one-site direction has squared singular value one minus the indicated loss. Thus $u_i=e^{-M/m}$ gives positive loss at $M/m\to A_*>0$ independently of the number of signs or prior wait. Adding $u'=e^{-2\pi M/s}$ with $s/m\to\infty$ or $u'=(1-e^{-V})^M$ with $M e^{-V}\to0$ defeats this. A static bit gives zero. These controls are not claims about Wilson phases.

**Decision.** Keep (1) as an all-state transfer, discard raw temporal order and whole endpoint order for this proposal. On the [TA297](annulus297.md) windows bounded away from zero the true loss tends to one at physical lag and (1) preserves it to the chosen tolerance. The same conclusion on the slowest survivor requires a lower on the actual conditional spread. Even (1) is consistent with the failure of [GA30.5](activation30.md#limits-and-discrimination) in a massless comparison. Next test whether the replication cost for endpoint lists can be made independent of volume by giving the predictor the exterior of one color at a time **without** assigning a fresh copy budget to each site. A duplicated rare bit in every coordinate would survive such disclosures and must be challenged. The nontrivial total match, simple vacuum and physical gap remain open. The calculations are same-lineage, without independent or formal standing.

# ES314. A retained early Wilson row defeats the assignment test exponentially

31 December 2026 UTC. Working argument with [finite checks](short314.py). The new point is a volume exponent on **one ordinary long circle** for lags growing with the coupling, after integrating the intervening fields. Compare [SE301 (1)](separate301.md), [TC146 (1)](ten146.md), [JC254 (1)](join254.md), [HD210b](density210b.md) and [RA313](repeat313.md). We use [PR176i (1)](perimeter176i.md) and extend the proof of [JP176i §§2–4](paths176i.md). Same-family exploration, no independent verification or empirical premise.

## 1. Scope and conclusion

Use isotropic pure four-dimensional Wilson SU(2), probability Haar, $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face, both spatial half actions and integrated temporal links. On the full invariant row space of a spatial torus of side $s$ put $R=T/\|T\|$, $Z_b=\operatorname{Tr}R^b$, with the actual Perron divisor. Use Haar kernels. For integers $1\le d<b$ put
$$
 \nu(dx)=R^b(x,x)\,dx/Z_b,\qquad
 B_x(z)=\frac{R^d(x,z)R^{b-d}(z,x)}{R^b(x,x)},\qquad
 c_d(x,y)=\int \sqrt{B_x(z)B_y(z)}\,dz .
$$
These are the pin law, the conditional row at distance $d$ and its affinity. There are absolute $a,c,C>0$ such that at sufficiently large $\beta$, for
$$
      1\le d\le a\sqrt\beta,\qquad \min(s,b)\ge C d ,
$$
one has
$$
 \boxed{\quad E_{\nu^2}\, w(x,y)c_d(x,y)^2
              \ \le C\exp[-c(s/d)^3] .\quad}                         \tag{1}
$$
Use $w=1$, or $w=(f(x)-f(y))^2/2$ for **any** real centered unit of $L^2(\nu)$. No maximum or overlap bound enters. The estimate also holds after the stationary time limit at fixed $\beta,s,d$, with $\nu$ replaced by the ground state law and $B_x$ by the actual Perron transition at lag $d$. In the latter case $f$ can be the unit normalization of any nonzero centered survivor after any prior wait.

In particular an implementation of [the midpoint experiment](sources313.md) retaining a row at $d$ on each path **and exchanging it with the terminal data** has one-trial affinity at most (1), by marginalization. At even $b$ this includes retaining both that row and the midpoint. Using an early row internally to evaluate the true marginalized midpoint law does not incur this bound. We need $b\ge Cd$, so (1) does **not** upper bound the desired pure midpoint success.

## 2. An average with a small derivative cost on every row

Work first at dyadic $r\ge r_0$ with $r\le a_0\sqrt\beta$, for an absolute $a_0>0$ to be chosen small. Require $s,b\ge C_0r$. All paths below lie in a chart of side at most $C_1r$ and its translates. Choose $C_0$ large enough for the rectangle margins of PR176i including all thickenings. Pack $M\ge c_0(s/r)^3$ copies at time zero leaving disjoint enlarged spacetime boxes with at least a one-face gap. The constants do not depend on divisibility of the periods.

At $x$ uniform in the integer points of
$[2r,3r)\times[2r,2r+r/4)\times[2r,3r)$ take the positively oriented $r$ by $r$ spatial 12-square $U_x$ beginning in direction 1. Use a stem $P_x$ from zero through independent uniform waypoints in $\{h,\ldots,2h-1\}^3$, successively for dyadic $h=1,2,\ldots,r$, and then to $x$. Connect successive points by positive runs in order 123. With $L=\lceil\sqrt r\rceil$ define
$$
             Z=E_{x,\mathrm{stems}}\ P_x\frac{\operatorname{Im}(U_x^L)}{L}
                          \overline{P_x},\qquad F=|Z|.
$$
The expectation is a deterministic finite average. The power is on **one** loop. Under vertex gauges $Z$ transforms by a single conjugation at zero.

For the stems the sum of squared edge loads is $O(1)$, counting the return traversal too. In a band at scale $h$ the total load is $O(h)$ and each edge has load $O(h^{-2})$ since its two transverse coordinates are fixed from the previous or next waypoint. The bounded initial band satisfies the same bound. Sum the $\ell^2$ norms $O(h^{-1/2})$ over dyadic scales. For a single loop traversal the maximum edge load is at most $8/r^2$ by counting possible bases. The total is $4r$, so the sum of squared loads is at most $32/r$.

Extend by quaternion conjugation on reversed links in the ambient real coordinates. On every unit input for every $\ell\ge1$,
$$
 \|\partial^\ell Z\|_{\rm HS}^2
       \le \frac{C^\ell}{r}(rL^2)^{\ell-1},\qquad
 \sum_{\ell\ge1}\frac{(u/\beta)^\ell}{\ell!}\|\partial^\ell Z\|_{\rm HS}^2
       \le C_u/(\beta r)\quad (u>0\text{ fixed}).                   \tag{2}
$$
Split the derivative tensor by the subset of ordered slots hitting the powered loop. Square after splitting at cost at most $2^\ell$ by Cauchy. Within one subset expand the squared norm using two averaged words. Each slot must match the physical edge hit in the two words. Each matched pair has at most four coordinate choices, and derivatives replace occurrences by signed unit basis elements. If the subset is empty the intact middle factor has norm at most $1/L$ in each word. The first match has average count $O(1)$ from the stems, and each further one costs $O(r)$ by bounded stem multiplicity. Otherwise use the **first slot in the subset** as the first match, on the powered part of both words. Its average count $O(L^2/r)$ is divided by $L^2$. Every further match costs at most $CrL^2$ by length $O(rL)$ and multiplicity $O(L)$. These bounds also cover the conjugated word in the imaginary part. Sum the subsets. The second estimate follows from $rL^2\le4\beta$.

For every subcollection $I$ of the boxes and common $1\le d<b$ this gives
$$
 E\prod_{i\in I}|F_i(X_d)-F_i(X_0)|^2
                    \le [C d/(\beta r)]^{|I|}.                       \tag{3}
$$
Here is the extension needed from JP176i. The growing multiplicity violates its original word hypothesis. In its proof (2) above replaces its derivative estimate (3), with $v=1/(\beta r)$. Use the actual unprojected temporal gauge on the common open interval, leaving a projected seam outside it. For each active slot put $D=(Z(y)-Z(x))/\sqrt v$. The exponential Gram identity JP176i (2) applied to the tensor powers of this polynomial (first input frozen) gives positive crossing kernels after multiplication by the **one** kinetic kernel. Order zero in the Gram formula is $(-1)^j |D|^{2j}$ for power $j$. The higher orders cost at most $C_j(1+|D|^2)^{j-1}$ by (2) here and the product rule, as in JP176i (4). Constants are independent of $r,L$. Disjoint supports give the simultaneous version. Thus the even power 2 with an added constant and the odd power 3 give the removal estimate JP176i (5) unchanged.

For the second-moment coefficient use the degree-two Taylor polynomial of the exponential of a component of $z_iD_i$. In the Gram product the linear terms cancel in modulus and (2) pays every differentiated factor. The projection in JP176i §4 still has bounded degree per slot, since there is only one conjugation at the root regardless of $L$. The projection cost per step remains $C^{|I|/b}$ in the Schatten norm of order $b$. Trace Hölder as there bounds the normalized generating polynomial on $|z_i|\le d^{-1/2}$ by $C^{|I|}$. The coefficient of $\prod z_i^2$ telescopes on the open interval and gives the mixed squares divided by $(2v)^{|I|}$. Cauchy, summation over components and $||Z'|-|Z||\le|Z'-Z|$ prove (3). Thus neither the gauge projection nor a factor exponential in the number of time steps was dropped.

## 3. Independent rows cannot usually agree in most boxes

A variance lower in a single box alone need not amplify. All prices below use the following **simultaneous** convention. In each enlarged box allow a deterministic positive sum of constants and squared rectangle chords $D_R^2$ with largest side $h_R$. Charge a constant at its value and a square at $C h_R/\beta$. For any subset of distinct boxes and any selection of these majorants, the expectation of their product is bounded by the product of their prices. Expand one choice per box and use PR176i (1) at the single order two on the nonconstant choices. A quantity has cost $A$ here if it is dominated by such a sum of price at most $A$.

For a chord use $\lambda_R=\sqrt{h_R/\beta}$ and $D_R\le(\lambda_R+D_R^2/\lambda_R)/2$. For nonnegative weights use $(\sum w_R D_R)^2\le(\sum w_R\lambda_R)(\sum w_R D_R^2/\lambda_R)$. Thus a closed word of $k$ signed axis runs of lengths $O(h)$ has chord of cost at most $C k^2\sqrt{h/\beta}$ and square of cost at most $C k^4 h/\beta$. Sort by adjacent interchanges and use one rectangle per interchange. All loops for sorting and their thickenings stay inside the enlarged box, since the total lengths in use are $O(r)$.

**Correction.** Separate bounds for products of identical types used in the initial wording do not justify adding the prices. For $P(E)=1/N$ use $A_1=B_2=N1_E$, $A_2=B_1=0$. Each type separately has product bound one, but $E[(A_1+B_1)(A_2+B_2)]=N$. The simultaneous domination above is needed for the entropy and response sum.

**Generators using only held links.** Let $j$ range over three orthogonal imaginary unit quaternions. For a vertex $p$ near the support of the shift below, travel first from the root on the direction-1 line at transverse zero to the plane of its first coordinate. In this plane use coordinates $(2,3,\mathrm{time})$, with the transverse origin as base. As in [SG296 §2](shift296.md), choose a uniform offset $q\in\{0,\ldots,r-1\}^3$. Go to the ancestor $q+r\lfloor(p_\perp-q)/r\rfloor$ and descend through the dyadic ancestors to $p_\perp$, using ordered signed runs between each pair. Write $V_p$ for the full product and $G_p=E_q\overline{V_p} j V_p$. Thus $|G_p|\le1$ and the generators do not read **any** changed link.

For a transverse neighbor $p'$ with link $D$,
$$
            |G_p-DG_{p'}\bar D|^2\quad\text{costs } C/\beta .         \tag{4}
$$
Couple the offsets identically. The chance of different ancestors at scale $2^k$ is $2^{-k}$. On first agreement at level $k$ the remaining comparison has $O(k+1)$ runs of length $O(2^k)$ after the common prefix. Failure through the last level costs a comparison through the plane base at scale $r$. The conjugation difference is at most twice the path chord. Sum $C2^{1-k}(k+1)^2\sqrt{2^k/\beta}$ and the final $Cr^{-1}(1+\log r)^2\sqrt{r/\beta}$ **before** squaring.

Take a smooth compactly supported bump $0\le\chi\le1$ away from the direction-1 line in scaled spacetime coordinates. Set it to one on $[2,4]\times[2,2.25]\times[2,3]\times\{0\}$ and zero for second coordinate at least 3, with fixed bounded first derivatives. For $u_p=\chi(p/r)/(r\sqrt\beta)$ change each direction-1 link $X_p$ to $e^{\pm u_p G_p}X_p$. This preserves product Haar by conditioning on the held links. It leaves the exterior fixed.

**Entropy.** The sum of the two action increases for opposite shifts is bounded above by a nonnegative local quantity of cost $C(1+r^2/\beta)$. In fact a touched face can be written after the change as $e^{\pm A}Ue^{\mp B}$, where $U$ is the original holonomy starting in direction 1, $A=u_pG_p$ and $B=u_{p'}DG_{p'}\bar D$. Cycle the trace. The sign average of $e^{\mp B}e^{\pm A}$ has scalar part $1-|e^A-e^B|^2/2$ and imaginary part of norm at most $|A|\,|B-A|$ by the quaternion cross product. Thus the average action increase is at most
$$
          C\beta\big(|A-B|^2+|A|^2|\operatorname{Im}U|^2\big).
$$
Use (4), the elementary square bound, $|u_p-u_{p'}|\le C/(r^2\sqrt\beta)$ and $O(r^4)$ faces. This proves the cost. Relative entropy of a shifted conditional Wilson law against the original is its conditional mean action increase. Both entropies are nonnegative.

**Response.** For each signed shift the norm of the error
$$
       \sqrt\beta\,[ Z(\text{shift})-Z ]\mp j
       \quad\text{has cost at most}\quad
       C\left[(1+\log r)^2\sqrt{r/\beta}+L\sqrt{r/\beta}
                     +L/\sqrt\beta+1/L\right].                      \tag{5}
$$
Indeed, on a loop only its forward 1-run is moved. A generator at one of its $r$ positions, transported by the stem and preceding loop prefix, differs from $j$ by at most twice the chord obtained by closing that path against $V_p$. Sorting costs the first term. The rest of the once-traversed loop in the derivative costs its chord. On differentiating $U^L/L$, replacing the preceding and subsequent full copies by identity costs at most $L$ times the same chord. Take the imaginary part, which fixes the ideal increment. Taylor's second-order error for the powered loop after normalization is $O(L/\beta)$ by counting at most $(rL)^2$ ordered occurrences and using the maximal angle. Finally both changed stems cost at most $C/(\sqrt\beta L)$ by telescoping and the bounded middle factor. These proofs use only deterministic positive sums of the specified local costs. The right side of (5) can be made arbitrarily small by taking $a_0$ small and $r_0,\beta$ large.

**Condition on the exterior of all boxes.** The interiors are then independent, since no face joins two. For each box add the three nonnegative entropy majorants above. Take also the sum of the six response errors. Conditional expectations of any mixed selection retain the same product bounds by that conditional independence. Choose an absolute large entropy bound $K$ and make the response price sufficiently small. Except with probability at most $C e^{-cM}$, at least half the boxes have entropy bound at most $K$ and sum of conditional mean errors at most $1/100$. Indeed for the sum divided by its respective thresholds the product price can be made less than $1/16$. Use Markov on each subset of size $\lceil M/2\rceil$ and sum over at most $2^M$ choices.

In each such box and for **every** target scalar $t$, the conditional probability that $|F-t|>1/(10\sqrt\beta)$ is at least an absolute $\delta>0$. With probability at least $9/10$ all six scaled errors are at most $1/10$. One of the six ideal translations increases the scaled radius by at least $1/\sqrt3$ by projection on the initial direction, also true at zero. If the unshifted value lies within the stated tolerance with probability over $1/2$, one specified shift sends at least $1/20$ of the law outside it. The entropy inequality $p'\log(1/p)\le K+\log 2$ for the two event probabilities gives the required uniform $\delta$. Otherwise use $1/2$.

Consequently against **any fixed target vector** the ordinary row has fewer than $\delta M/4$ misses with probability at most $C e^{-c M}$. Given the exterior use independent indicators on the good boxes and the lower-tail bound for Bernoulli sums, then add the exterior exception. No independence between the original row boxes was assumed.

## 4. Assignments and the physical comparison

Call a pair close if it has fewer than $\delta M/4$ misses. For a true pair at lag $d$, (3) bounds the probability of simultaneous misses on any $k$ prescribed boxes by $(C d/r)^k$. Choose $r$ the least dyadic at least $K_1 d$ with $K_1$ an absolute large constant. A union bound over subsets of size $\lceil\delta M/4\rceil$ makes the probability of failure at most $Ce^{-cM}$. Choose $a,C$ in (1) so all preceding scale and packing requirements hold.

Under the two-copy law with faithful assignment, let $E$ mean **at least one** pin is close to its assigned row. Under the exchanged law each assignment compares independent rows before tilting. The two tilted laws are dominated by the sums obtained by weighting just one pin by $f^2$ at a time. This leaves one ordinary path, and each false comparison contains one ordinary row independent of the other path. The fixed-target estimate therefore gives
$$
           P_{\rm faithful}(E^c)+P_{\rm exchanged}(E)\le C e^{-cM}.
$$
Split the affinity at $E$ and use Cauchy on both events. Conditional independence gives exactly $E_{\nu^2} w c_d^2$. This proves (1). All estimates for the ordinary comparison and for matching a fixed target pass to stationary time at fixed finite side by total variation convergence of the joint two-row law. For example the remaining kernel $R^{b-d}$ converges in Hilbert–Schmidt norm to the vacuum projector and $R^d$ is Hilbert–Schmidt. Use the same domination argument there, without interchanging any survivor supremum with the limit.

Given the pins, independent conditional trials at these rows fail simultaneously with probability $(1-c_d^2)^j$ after the [assignment coin](sources313.md). Thus the unconditional all-failure probability is at least $1-Cj e^{-c(s/d)^3}$. Copying a single trial is not independent sampling. On $\beta\asymp\log m$, $s,b\asymp m$ this rules out retaining an exchanged full row through $d\le a\sqrt\beta$ even with any polynomial replication count. It leaves open the true marginalized midpoint assignment. A near-end cost is not a heat lower at period $b$.

For a falsification control take $V$ independent fair reset signs of one-step ratio $e^{-1/r}$, and tensor optionally with one more fair sign of ratio $e^{-1/m^2}$. At $d\le r$, a stationary single-sign conditional affinity is $\sqrt{1-e^{-2d/r}}$ on opposite pins and one otherwise. Thus the ordinary squared affinity is at most $(1-e^{-2}/2)^V$ in both cases. For $r\asymp\sqrt{\log m}$, $V\asymp (m/r)^3$ the first control has vanishing excess heat at $b\asymp m$. The second has a surviving arbitrarily slow level with norm ratio $e^{-1/m}$ over $m$ steps after any wait. On the actual period-$b$ midpoint test the first succeeds with probability tending to one and the second with probability tending to one half, by the product purity ratio $Z_{2b}/Z_b^2$. The near-end obstruction cannot decide between them.

**Decision.** Retire positive assignment comparisons that keep and exchange these early rows. Test a genuinely marginalized interval with the correct two independent period-$b$ pin law, either the RA313 repeated test at its paid aspect or ordinary success at least $.79$ at $s/b=2$ in [SD311](drift311.md), always at fixed positive $b/m$. The actual Wilson margin, a nontrivial total interacting match, simple limiting vacuum and physical lower edge remain open.

# KB190. A finite Wilson box test and a frustrated boundary that slows it

25 December 2026 UTC. Working argument on the supplied Wilson law. Independent verification open. The local gap in this test is for conditional link updates. It has different units from a physical transfer energy. The test uses every boundary value. We find an obstruction to that choice even after removing rotations of the interior vertices.

## 1. Statement

Use the ordinary four-dimensional isotropic pure SU(2) Wilson measure of [OL188i](link188i.md), probability Haar and exponent $\beta>0$ times the sum of plaquette half traces. For one positive link write $Q_e$ for the conditional expectation given every other link, $h_e=I-Q_e$. Use **sums** of the $h_e$, with no division by link count.

For $L\ge 3$ let $B$ contain the links with both ends in a cube of $L^4$ vertices. Fix every link outside $B$ at arbitrary values. Define $g_L$ as the infimum over such boundary conditions and nonconstant real $f$ invariant under gauges at the strictly interior vertices, of
$$
  \frac{\sum_{e\in B} E\,\operatorname{Var}(f\mid\text{all links except }e)}
       {\operatorname{Var} f}.
$$
Here the law is the normalized conditional Wilson measure in $B$. Exterior links need only be specified on its plaquette collar. Put
$$
 \begin{split}
 r&=\frac{(L-1)(L+3)}{L^2+2L+2},\quad
 u=\frac{(L-1)(L+2)(2L+1)^2}{4(L^2+1)(L^2+2L+2)},\\
 A&=\frac{625 L(L+1)^4(L+2)^3}{1296(L^2+1)(L^2+2L+2)^3},\qquad
 t_L=\frac{(1-r)u}{r A},\quad \delta=\frac{A}{u}(g_L-t_L).
 \end{split}                                                     \tag{1}
$$
In particular $L^2 t_L\to 5(6/5)^4$. On every ordinary even torus with each length at least $2L+2$, **if $\delta>0$** then the sum $H=\sum h_e$ has gap at least $\delta$ on gauge-invariant functions. For period $2j$ and the single predetermined spatial link of OL, with its signed response $A_e$ including arbitrary measurable whole-row multipliers, this gives
$$
  0\le A_e\le 2\beta^2\operatorname{sech}
     \left(\left\lfloor\frac{j-2}{16}\right\rfloor
                   \operatorname{arcosh}(1+2\delta/18^2)\right).    \tag{2}
$$
The prefactor can be replaced by $C\min(\beta,\beta^2)$ with the face moment input of [UT188i](uniform188i.md). At any fixed $L$ with $t_L<1$, the premise holds at sufficiently small positive coupling. For example if $F$ faces meet $B$, comparison of the unnormalized density with Haar gives $g_L\ge e^{-2\beta F}$. Indeed use the infimum over functions off the updated link for each conditional variance, the infimum over constants for the denominator and the orthogonal product decomposition on Haar. Much stronger small-coupling results are known in this project.

At the other end we prove with absolute constants
$$
                  g_L\le C/\beta\qquad(\beta\ge1,\ L\ge6).        \tag{3}
$$
This rules out (1)'s strict inequality for $6\le L=o(\sqrt\beta)$. It does not rule it out at physical lengths much larger than this. The slow coordinate in (3) belongs to a specially pinned law. Its weight in the unpinned periodic law is uncontrolled.

## 2. Why an inverse-square test works with these plaquettes

Use the weighted finite-size argument of Knabe and Lemm–Xiang, with an extra random variable per orientation. Parallel opposite edges of a face can have noncommuting updates. Collinear consecutive edges commute. Treating incidence at a vertex as the criterion for a negative cross term would miss the first pair.

For the $i$th direction put unit second-norm weights proportional to $c(k)=k(L-k)$ for its own base coordinate $1\le k<L$, and $d(k)=k(L+1-k)$ for each other coordinate $1\le k\le L$. Extend by zero. Use their product $w_e$, normalized separately in each direction, and translate the box by $z$. Let $B_z^w=\sum_e a_{i(e)}w_{e-z}h_e$. Independently in the four orientations take $a_i=1/\sqrt{r/u}$ with probability $r/u$ and zero otherwise. The second moments are one and the off-diagonal products average to $r/u$. This is admissible since $u-r=5(L-2)(L-1)/(4(L^2+1)(L^2+2L+2))$.

In $\sum_z E_a[(B_z^w)^2]$ each diagonal has coefficient one. For parallel edges sharing a face the overlap is exactly $r$, the normalized lag-one autocorrelation of $d$. For perpendicular edges sharing a face the unmixed overlap is $u$, the squared normalized inner product of $c,d$ with their left endpoints aligned. Aligning their right endpoints gives the same value. The randomization therefore gives $r$ for **both** pairs. All other distinct pairs have coefficient at most $r$. Indeed each univariate sequence is a positive sum of centered interval indicators, whose overlaps are maximal at closest alignment and decrease with separation. The own-axis lag-one autocorrelation is $r$ with $L$ replaced by $L-1$, smaller. There is no second wrapping overlap on the stated sizes. The formulas follow by summing the polynomials, with $\sum d^2=L(L+1)(L+2)(L^2+2L+2)/30$. The noncofacial projections commute by conditional independence, so their products are positive. Hence
$$
           \sum_z E_a[(B_z^w)^2] \preceq r H^2+(1-r)H.               \tag{4}
$$

Let $P_z$ be conditioning off the whole translated box, and $M=(L-1)L^3$. In each direction $\sum w_e=\sqrt{MA}$. For gauge-invariant $f$, with $D=\langle f,Hf\rangle$, conditional application of the local inequality gives $\sum_z\|(I-P_z)f\|^2\le M D/g_L$. Each residual $h_e$ in the box kills $P_z f$. Thus
$$
 \sqrt{r M A/u}\ D
  =\sum_z E_a\langle (I-P_z)f,B_z^w f\rangle
  \le \sqrt{M D/g_L}\left(\sum_z E_a\|B_z^w f\|^2\right)^{1/2}.
$$
Together these imply $H^2\succeq\delta H$ on the invariant space, which the projections preserve. The kernel consists only of constants by equivalence to product Haar at each finite volume. The argument uses no discrete eigenbasis.

For completeness apply one complete sweep $S$ of exact conditional projections in eight layers (orientation, parity of base). After updating $e$ there is no $h_e$ residual. A later commuting projection cannot increase the residual norm, and a noncommuting one increases it by at most the norm of the vector change at that visit. There are at most 18 such neighbors, each charged at most 18 times. Orthogonality at each visit yields
$$
 \delta\|Sf\|^2\le \langle Sf,H Sf\rangle
              \le18^2(\|f\|^2-\|Sf\|^2)
$$
on the centered invariant space. For $M_0=S^*S$ this gives a spectral upper $q=18^2/(18^2+\delta)$. Between the two time-odd marks in [OL (3)](link188i.md) the pairing is unchanged on inserting any $M_0^k$ with $16k\le j-2$. Each layer extends support by at most one in link midpoint time. Visits on the growing support leave the other mark unchanged, and the rest act trivially. Use the degree-$k$ Chebyshev polynomial $T_k(2M_0/q-1)/T_k(2/q-1)$ as in [SP185i (3)](speed185i.md). Its value at one is one. The marks are centered and bounded by $2\beta$. Gauge averaging the multipliers separately preserves the tested value since the two active rows admit independent gauges. This proves (2), including its factor of one half.

## 3. A boundary obstruction uniform in box size

Write the unscaled cost as the sum of one minus the real quaternion part on each affected face. Work with vertices $0,\ldots,L-1$ in each axis. A face meeting $B$ is either fully internal or has just one link in $B$. For every outward normal to an internal link there is one such external staple. Set the links crossing outward to the identity. For each such face the parallel exterior mate then sets the sign $\pm 1$ multiplying the real part of the internal link, independently of the other faces meeting $B$. Indeed it has a unique coordinate outside the cube, so the mate determines both normal and internal link. Use central signs everywhere in this prescription.

In the plane $x_3=x_4=0$ take the unit $12$-square $p$ based at $(2,2,0,0)$. Each square edge has two external staples. Give their sum the value $2s_e$, $s_e\in\{1,-1\}$, with $\prod_{e\subset p}s_e=-1$. On the other in-plane edges touching its four vertices cancel the two staples. Each vertex has also an inward $3$ and an inward $4$ link, each with just one exterior staple. Use either sign for all unspecified mates.

Let $C$ be the fixed list of edges of the two unit 3-cubes obtained by extruding $p$ once along 3 and once along 4. All are boundary links. We show that if every link in $C$ takes a central value, a product-Haar-preserving modification in a fixed neighborhood lowers the cost by at least an absolute constant. Only finitely many modifications are needed. The proof uses the better of the two signs of a small fixed angle, so a nonzero first variation elsewhere causes no problem. The convention below is that $Q$ is the **second derivative of cost** at angle zero.

**An unsatisfied boundary edge.** Suppose the central sign of one square link disagrees with $s_e$. Gauge transform at the four vertices on internal links only, by $\exp(t b_v X)$ for one fixed unit imaginary quaternion $X$. Around the square starting with the bad edge take $b=(1,-1,-a,a)$, $a=1/4$. Internal faces are unchanged. The four signed boundary fields contribute at most
$$
       2[-4+2(1-a)^2+4a^2],
$$
taking all the other edges to be satisfied. The remaining in-plane fields vanish, and the inward links add at most $2\sum b_v^2=4+4a^2$. Hence $Q\le -8a+16a^2=-1$.

**All four satisfied.** The base face is then negative. In each of the two cubes another face must be negative, as the product of all six signs is positive. Give each base edge a variation by right multiplication by $\exp(t w_e X)$, with $w_e=\pm1$ the coefficient of that positive edge in the oriented boundary of $p$. Its face contributes $-16$ to $Q$. Each of the four edges has five remaining faces. No such face contains two base edges. Each costs at most one and a negative lateral face of either cube saves two. Call a cube clear if all four of its lateral faces are positive. The parallel top of every clear cube is negative.

On each clear cube add the same oriented variation on the top square. Its own $-16+20=4$ upper would count its four lateral faces twice with the base. On each of those faces the two contributions cancel exactly because the opposite varied links are central and use the same signed variation in the positive labelling. Thus subtract eight per added square. No face meets both added squares in their varied edges. If $k$ cubes are clear and $m$ lateral faces are negative, we have
$$
                       Q\le 4-4k-2m,\qquad m\ge 2-k.
$$
For $k\ge1$ this is strictly negative. For $k=0$ choose one negative lateral face. Add just its top edge, opposite its varied base edge, at speed $1/6$ with sign making the two signed contributions add on this face. No other face contains both that new edge and another varied one. The extra square terms cost at most $6/36$, and the cross term is $-2/6$. This makes $Q\le-1/6$.

All variations involve boundedly many compact variables. Derivatives through order four of the affected cost are absolutely bounded for these paths. Thus a sufficiently small common angle gives a fixed positive decrease in at least one direction, uniformly in the other links. By continuity the same holds with a smaller decrease $b>0$ when $|\operatorname{Im}U_e|<\epsilon$ on all of $C$, using each nearest central sign. Each possible transformation separately is an invertible Haar-preserving map on the internal links. On the part where that transformation decreases cost by $b$, its image has density at least $e^{\beta b}$ times the original density at the source. Summing over this finite menu gives
$$
 \Pr\{\max_{e\in C}|\operatorname{Im}U_e|<\epsilon\}
                        \le C_1 e^{-b\beta}.                       \tag{5}
$$
No comparison of full partition functions of different boundaries is required.

The pinned measure is invariant under global simultaneous conjugation, since the exterior is central. For every sufficiently large $\beta$ there is therefore a link $e\in C$ and a real imaginary coordinate $f$ of $U_e$ with mean zero and variance at least $\epsilon^2/(6|C|)$. This $f$ is invariant under every strictly interior vertex gauge. We use the permitted dependence of the test link on the law. No one link was selected in advance for this local obstruction.

## 4. The update cost of that coordinate

The one-link conditional field before multiplication by $\beta$ is a vector $h\in\mathbb R^4$ of length at most six. For any internal $e$ having a second internal link $l$ on a common fully internal face,
$$
                     \Pr\{|h|<b_0\}\le C_2 e^{-b_1\beta}           \tag{6}
$$
with absolute positive constants, for any exterior. To see this, fix everything except $e,l$. In unit quaternion coordinates $u,v$ the affected log weight divided by $\beta$ is
$$
                 u\cdot a + v\cdot c + u\cdot Rv
$$
up to a constant, where $R$ is orthogonal, $|a|,|c|\le5$, since the selected links share just one face. If $|a+Rv|<1/100$, changing $u$ arbitrarily costs at most $2/100$ in that expression. Choose it so the tangent projection of $c+R^tu$ at $v$ has length at least one. This is possible by adding a unit tangent in the direction of the tangent part of $c$, with arbitrary tangent if zero. Maximizing over the new $v$ now gains at least $1/12$, by the difference between the length of the field and its component along the old $v$. The original pair thus lies a fixed amount below the maximum. A product ball of fixed positive Haar measure around a maximizer retains half this advantage by the uniform Lipschitz bound. This proves (6) on conditioning and then averaging. Every edge in $C$ has the required neighbor.

Given the complement of $e$, outside this small-field event a coordinate has variance at most $C/\beta$. Indeed its mean squared deviation from the same coordinate of $h/|h|$ is bounded by twice the mean of $1-u\cdot h/|h|$. For tilt $t=\beta|h|$, the density of the latter scalar $y$ is proportional to $\sqrt{y(2-y)}e^{-ty}$ on $[0,2]$. Compare the denominator on $[0,1/t]$ and the numerator on $[0,\infty)$ with the factor $\sqrt{2-y}$ bounded above by $\sqrt 2$ for $t\ge1$. Smaller tilts use boundedness. Thus (6) bounds the numerator of the local Rayleigh quotient by $C/\beta$, since all other update residuals are zero. With (5) this proves (3) for large $\beta$. Enlarge the constant on the remaining bounded interval using the single-coordinate quotient at most one.

For each fixed $L,\beta$, the same test quotient is continuous in the exterior links by the finite integrals and positive denominators. Thus replacing the infimum in the definition of $g_L$ by an essential infimum for the ordinary finite Wilson exterior marginal would still give (3). This observation does not give a volume-uniform lower bound on the probability of those exteriors.

## 5. A consequence for the zero sector and the order of limits

If the box premise holds, the proof of (2) works also for two **arbitrary centered gauge-invariant cylinder readings** with midpoint-time support distance $d>0$, replacing $2\beta^2$ by the product of their raw second norms, and using any nonnegative integer $k$ with $16k<d$ in the hyperbolic secant. Thus, at fixed coupling, every local weak limit of the stated periodic laws as all lengths diverge has a simple vacuum and a gap at least
$$
                \omega_\beta=\tfrac1{16}\operatorname{arcosh}
                                      (1+2\delta/18^2)             \tag{7}
$$
in the gauge-invariant reflected completion with the positive translation of OL. Indeed apply the estimate to the reflection of a centered continuous future cylinder and its translate at each fixed separation before taking the volume limit. Let the separation grow on this limiting law. Positive spectral measures preclude any weight of that vector on energies in $[0,\omega_\beta)$, by taking roots. Centered cylinders are total off the constant. This argument uses more than the odd-current inequality alone.

Suppose now there were box sizes $L(\beta)$ with $\delta\ge c a_\beta^2$ through a sequence of lattice spacings $a_\beta\downarrow0$. A sufficient local margin would be $g_{L(\beta)}-t_{L(\beta)}\ge c' a_\beta^2$. Take the volume limits just specified **before** refinement. For each lattice vector perpendicular to the constant the return after $n$ translations is at most its reflected norm squared times $e^{-n\omega_\beta}$. On a matching with convergence of centered norms and translated Gram forms at fixed positive physical separations, identifying the constants and total off the vacuum, the continuum bound follows with any positive rate below $\liminf\omega_\beta/a_\beta$. This also excludes a second zero atom on that total system. It needs no common raw norm bound in this order. The finite-volume bound alone with diverging raw norms would not justify this last step along an arbitrary simultaneous sequence. Nor does it construct a nonzero continuum vector.

For a check on discrimination, a fixed visible energy $m>0$ allows any rate through $m$. A centered spectral mass $\epsilon>0$ at $0\le m'<\omega$ adds at least $\epsilon e^{-m'T}$ to the return and defeats a rate $\omega$, however small $\epsilon$ is. A decoupled static factor invisible to the selected observables defeats totality. The massless control of [PI189i §4](pair189i.md) has a positive inverse-fourth-power return for its specified reading and cannot satisfy (7) on its entire moving space. These checks distinguish the consequence from the signed power upper. We have no lower on $g_L$ of the required size at growing inverse coupling. The local obstruction (3) leaves a potential escape by longer boxes, or by controlling only the bad conditional eigenspaces actually seen in (4) under the periodic average.

## 6. Prior work and checks

* Search of the lane index and active part, main code search and open PRs used Knabe, frustration free, finite size criterion and frustrated boundary. The related [crossover reduction §9](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/102b84c/.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_CROSSOVER_REDUCTION.md) in #10133 uses a block influence condition on a reference specification and a separate renormalization hypothesis. No matching pinned-update threshold and boundary construction was found in the material examined.
* Marius Lemm and David Xiang, [Quantitatively improved finite-size criteria for spectral gaps](https://arxiv.org/pdf/2112.07756), Theorem 2.2, §3 equations (3.4)–(3.10), especially the two different overlaps in (3.5) and Lemma 3.2. That theorem is for nearest-neighbor frustration-free spin projectors. Our conditional projections act on a continuous Wilson law and overlap by plaquettes. The direction average in (4) equalizes the two exceptional overlaps. The lower uses Cauchy over all boxes without selecting a lowest eigenvector. The recent [Hao Tan, Qimin Zhang and Yinsheng Liao abstract](https://arxiv.org/abs/2612.35848) motivated the weight comparison. Its full text was unavailable in this search. No estimate from that abstract is used.
* David Gosset and Yichen Huang, [Correlation Length versus Gap in Frustration-Free Systems](https://arxiv.org/pdf/1509.06360), pp. 2–3 equations (8)–(12), and [SP185i §2](speed185i.md) for the scan construction. We included the projection telescoping and locality proof for the actual conditional operators. No finite-spin approximation is needed.
* [Exact finite control](checks190/critic190.py) convolves the full integer link weights for $L=3,4,5$. It gives thresholds $127449/400000,123201/546875,165649/980000$. Dropping the direction average violates the equal-overlap test. The script generates the faces incident on the varied links. For every unsatisfied-edge sign pattern the worst gauge upper is $-1$. For a negative square it enumerates the eight lateral signs with both top signs fixed by cube parity, a superset sufficient for the check. The largest curl upper with zero, one or two clear cubes is respectively $-2/9,-2,-4$. Omitting either the single-edge correction or the top-square correction leaves a nonnegative upper in some case. This finite check concerns the calculations. Independent proof review remains open, and no numerical estimate of the pinned gap or physical scale follows.

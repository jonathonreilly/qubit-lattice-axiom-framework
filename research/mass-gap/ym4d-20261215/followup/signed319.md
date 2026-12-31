# LS319. Partial exchange of a Wilson row and the cost of a sweep

31 December 2026 UTC. Working argument on [HS300 §§1–3](switch300.md), [SG296](shift296.md) and their rectangle inputs. The longer bound also uses the arguments of [SH318](outside318.md) and [SH318b](outside318b.md), including PR176i through order 32. Separate [finite tests](signed319.py). Same family, no independent check or empirical input.

## 1. Loss of the best local prediction

Take the ordinary isotropic pure four-dimensional Wilson SU(2) action $\beta|1-U_p|^2/2$ once per positive face, probability Haar, integrated temporal links and both spatial half actions. Use stationary time first at even periodic spatial side $s$, the actual Perron law $\pi=\Omega^2 dX$ and Markov transfer $P$ of HS300. Norms below are on the entire centered invariant row space. Write $\Pi_D$ for conditional expectation given any specified set $D$ of spatial links. It maps invariant functions to invariant ones, by equivariance of conditional expectation and averaging vertex gauges.

For sufficiently large $\beta$ and $s\ge128\cdot 2^{\lceil\log_2\sqrt\beta\rceil}$, with $N=|D|$,
$$
              1-\|\Pi_D P\|^2\ge c\beta^{-6} e^{-CN}.                \tag{1}
$$
For the stronger version take $k=\lfloor\beta^{1/4}\rfloor$, $s\ge128\cdot 2^{\lceil\log_2\sqrt{\beta k}\rceil}$. Enclose $D$ in the internal links of a rectangular set of vertices with each axis either a full periodic direction or an interval. Put $v$ equal to its number of vertices. If every interval contains at least $\beta^7$ vertices, then
$$
       1-\|\Pi_D P^k\|^2\ge
            \exp[-C v(1+\log\beta)^C/\sqrt\beta].                   \tag{2}
$$
Here and below the centered input may be the normalization of any nonzero survivor after any prior wait. For all $M\ge k$, $\|\Pi_D P^M\|=\|P^M\Pi_D\|\le\|\Pi_D P^k\|$ by reversibility and contraction. In particular for every centered unit $f$, writing $g_D$ for either lower bound with its own $k$ and taking $M\ge k$,
$$
  1-\|P^M f\|^2
       =1-\|\Pi_D P^M f\|^2-\|(I-\Pi_D)P^M f\|^2
       \ge g_D-\|(I-\Pi_D)P^M f\|^2 .                              \tag{3}
$$
Thus a level of ratio $\rho$ must pay $1-\rho^{2k}+\rho^{2k}\|(I-\Pi_D)f\|^2\ge g_D$. No lower on its stationary visibility enters. For any sign read exactly on one transverse layer, (1) excludes loss $e^{-s^{2+\epsilon}}$ at logarithmic running for $s\gtrsim m$ and any fixed $\epsilon>0$. For thickness $m^a$, $0<a<1$, (2) replaces $s^3$ by $O(s^2 m^a)$ in SH318b. The statement also constrains the error of an approximate decoder. It gives no bound of this order for a global sign with decoding error above (3).

### Proof of (1) and the common variational step

Use two independent stationary paths of duration $2k$, at first with $k=1$. Condition on both starts and independent frame seeds. Write $A=f(X_0)-f(Y_0)$ and $w=A^2/2$ for any real centered unit in $P\ge 1-\beta^{-6}$, replacing 6 by 12 for (2). Choose $b=\Pi_D P^k f$ and $B=b(X_k)-b(Y_k)$. An invariant version of $b$ on the specified links suffices. For a product-Haar preserving involution fixing both starts and exchanging these readings, let $q=e^{-J}$ be the density at the image divided by that at the original point. Then $E_w q=1$, and the minimization in [HS300 (8)](switch300.md) gives
$$
 2(1-\|b\|^2)=E(A-B)^2
    =\tfrac12 E[(A-B)^2+q(A+B)^2]
    \ge 2 E[A^2 q/(1+q)]\ge 2 e^{-E_w J}.                          \tag{4}
$$
The last step uses Cauchy and Jensen. This estimates the loss with the unused terminal data integrated out.

In the two open temporal gauges of HS300 choose independent starting frames as in its (3). Use the same frame along each path. Exchange just the $N$ framed links at row one. Undo each frame. The unchanged ends cancel both Perron factors and the only touched faces are the two temporal crossings per changed link and at most four adjacent spatial faces per changed link on each path. All incident links, changed or unchanged, have $E_w|1-U|^2\le C/\beta$ in frame, by HS300 (2)–(3) and $w\le f(X_0)^2+f(Y_0)^2$. For a new spatial face use $|1-\prod U_i|\le\sum|1-U_i|$, and likewise on temporal differences. Old action is nonnegative. Thus $E_wJ\le CN$ regardless of ambient volume. The exchange preserves Haar conditional on the starts and the frame choices.

To extend either estimate to all centered units let $T=\Pi_D P^k$, $d(u)=\|(I-T^*T)^{1/2}u\|$. If $d(u)^2\ge a\|u\|^2$ on the slow band, $0<a\le1$, write $f=u+z$ with $z$ in its orthogonal complement. Then $d(f)\ge\sqrt a\|u\|-\|z\|$, and $d(f)^2\ge1-\|P^k f\|^2\ge\beta^{-p}\|z\|^2$, $p=6$ or 12. Split at $\|z\|=\sqrt a/4$. This gives $d(f)^2\ge a\beta^{-p}/16$. Complex units follow by real and imaginary parts. In (2) absorb the polynomial by the minimum side and volume.


### Corollary. A bound independent of the coupling for any support size

Under exactly the assumptions of (1), with a new absolute $C$,
$$
                     1-\|\Pi_D P\|^2\ge e^{-CN}.                   \tag{1a}
$$
For $N=0$ the projection vanishes on centered inputs. For $N\ge\log\beta$ use (1) and absorb its prefactor. Suppose $1\le N<\log\beta$.

Take the graph of the links in $D$ together with all spatial plaquettes incident to them. Its link set $D^+$ has at most $13N$ members, since each link adds at most four plaquettes with three additional links each. Each connected component contains a link of $D$, so at most $N$ patches are needed. The graph diameter of a component is at most $13N$. Put $L_N$ equal to the least dyadic integer at least $64N$. At sufficiently large $\beta$, $s\ge128 L_N$. Each component thus lifts to a chart of width at most $26N+1$ vertices in each direction by following paths from any one of its vertices. The possible discrepancy on an extra edge is a period vector of length at most $26N+1<s$, hence zero.

Let $h$ be the least even integer above $\sqrt{16L_N}+2$, $\eta=2^{-14}$ and use the band $P\ge1-\eta/h$. In [SG296 §§1–2](shift296.md) take scale $L_N$ for each of these single patches. Its (3) uses only the repeated rectangle bound for sides at most $16L_N$ with disjoint time thickenings and bounded inverse $P^{h/2}$ on the band, valid since $1-\eta/h\ge e^{-1/h}$. Its (4) sums the neighbor discrepancies over dyadic levels with an absolute constant. The exception in (5) costs at most $C(1+\log L_N)^{16}(L_N/\beta)^4\le C/\beta$. Thus for either $v=f$ in the band or $v=1$ the initial framed chord at each edge of $D^+$ has mean square at most $C/\beta$ under $v^2\pi$. Only the component vertices use its frame. Distinct components have disjoint vertex sets, so overlapping charts cause no conflict, and unused vertices may take the identity. No comparison across patches is needed, since each changed face lies in one component.

For a path in its fixed frame write
$$
 U_0=\sum_{e\in D^+}|1-x_{0,e}|^2,\qquad
 U_i=\sum_{e\in D^+}|x_{i,e}-x_{0,e}|^2\quad(i=1,2).
$$
There is an absolute $C_0\ge1$ such that
$$
 E[v(X_0)^2 U_0]\le C_0N/\beta,\qquad
 E[|v(X_0)v(X_i)| U_i]\le C_0N/\beta\quad (i=1,2).
$$
For the latter use the Gaussian feature bound of HS300 §2 **before** replacing the weight. The differences are unchanged by the frozen frame. On any event the change from $|f(X_0)f(X_i)|$ to $f(X_0)^2$ costs at most $\sqrt{2i\eta/h}$ by Cauchy. Apply this once for each sum, avoiding a factor $|D^+|$.

Take all six sums, three per path, at threshold $128 C_0N/\beta$. Markov and $w\le f(X_0)^2+f(Y_0)^2$ give total tilted probability of any exceedance at most $12/128+8\sqrt\eta<1/2$. On the complementary event the exchange at row one of (4) costs $J\le C_1 N$, by the face triangle inequality and bounded incidence. Consequently $1-\|b\|^2\ge 2E_w[q/(1+q)]\ge (1+e^{C_1N})^{-1}$. The extension to all centered units in §1 loses only the factor $\eta/(16h)$ here. Since $h=O(\sqrt N)$, enlarging $C$ proves (1a).

## 2. A return to the original ends for (2)

Use a separate open temporal gauge from each end toward the middle. Equivalently take two arrays of $k+1$ rows along each path with one common midpoint represented in the two frames. If its left representation is $u$, its right one is $g\cdot u$ for a vertex gauge $g$, integrated with independent vertex Haar as **reference measure**. The other rows have product Haar reference. The two half-path densities multiply with the original outer Perron factors, no Perron factor at the join, one spatial half on each side of the join and the divisor $\lambda^{2k}$ per path. Indeed the extra $g$ can be removed by a simultaneous gauge on the right half, of Jacobian one, leaving the outer Perron function unchanged. Either half alone has the ordinary stationary open law. All frame changes below depend only on the outer starts of their respective halves, and the join gauge is changed by the corresponding left and right multiplications.

On each half use the two actual starting frames of SH318b **before** the CF300 correction. Restrict the framed path to the box. Make an auxiliary rectangular torus by filling each missing wrap link by one at every time. It has $v$ vertices. Perform [CF300 (4)–(5)](frame300.md) on this array and apply the resulting start-dependent vertex correction throughout this half. Extend the correction by the identity outside. Evaluate the exact harmonic shifts $h_j$ of HS300 on the auxiliary torus separately from each end. Apply the two simultaneous left translations and exchange of HS300 §4 only on internal real links in the box for $0<j<k$ on each half. At the midpoint exchange internal links without shifts in the left representation, and exchange the two join gauges at each vertex of the box. This performs the required pure exchange on the right representation of all internal links too. Only links crossing the boundary can disagree with the unchanged exterior prescription on the right. Conditional on the outer rows all operations form a Haar-preserving involution. In particular no equality constraint on independently sampled gauge variables is imposed.

Let $J_L,J_R$ be the two formal full switches of HS300 on the auxiliary tori, including their artificial wrap links and omitting any Perron functions. They are action differences evaluated on the original samples. Put $\alpha=\sum_{i\text{ interval}}1/r_i$, with $r_i$ the number of vertices along that interval. There are $O(v\alpha)$ boundary links per time. All unaffected terms agree, the two spatial midpoint actions are charged by halves, and each changed face costs at most $2\beta$. Consequently
$$
        |J-J_L-J_R|\le C\beta k v\alpha,\qquad
        |J_L|+|J_R|\le C\beta k v.
$$
Replace the weight on $J_R$ by the square of the difference of its own outer start values divided by two. The absolute difference of the weights has mean $O(\sqrt k\,\beta^{-6})$ by Cauchy and $1-z^{2k}\le 2k(1-z)$ on the band. Thus it suffices to prove the SH318b signed upper per half, on the auxiliary array with its **actual** marginal law. There is no stationarity assumption for the artificially filled torus.

### Boundary terms in the signed upper

Here $\lesssim_*$ allows fixed powers of $1+\log\beta$. Use the summed norms of SH318 with volume $v$, and the half's own tilt. The following checks spell out where the proof there uses more than deterministic summed norms.

* The actual starting frame gives the eighth moments of the raw links and straight products through length $k$ at every real location by SH318b. The corresponding single-link temporal increments through duration $k$ are those of HS300 and SH318b. An artificial unit link has zero increment. For spatial squares, straight runs and time-by-run products of width $l\le k$, at most $C l\alpha$ of the origins see a missing wrap link. Replace the chord by two there. This adds at most $C(k\alpha)^{1/8}\lesssim\beta^{-1/2}$ to every required norm through order eight. The order-32 test is used on the ambient starting row **before** restriction. On other origins all these tests are the original ones. Product chord differences and spatial plaquette norms survive the CF300 correction by common endpoint rotations. For the single-link initial estimate after correction use the same convolution bounds on the filled array. On all links of the filled array the corrected initial chord has eighth norm $O_*(\beta^{-1/2})$ at zero, by the convolution first norm for $\nabla\phi$. No small-chord bound is used for a real link crossing the boundary of the box.
* All Fourier, heat and walk estimates of SH318 §§2–3 and SH318b apply on this rectangular torus. They use the forward-difference multipliers and projected infinite-lattice kernels, with no frequency count or equal-side assumption. Thus the harmonic terminal term, the direct Taylor terms and the deterministic estimates on the tests have the same bounds. In particular the formal auxiliary terminal term costs $O_*(v/\sqrt\beta)$ including its action factor. For the signed terms the only uses of the true density are the vertex variation [WT300 (7)](ward300.md) and the interior derivative SH318 (7).
* For the first, rotate the future of a real vertex **off the boundary** in the marginal stationary open path. All its incident links and crossings agree with the array. The start tilt and shifts are fixed. The derivative of the test uses the same incident links or plaquettes and the same color cancellation. Omit boundary vertices in this identity. To see the cost of restoring their terms to the formal sum, $\|h_j\|_\infty+\|c_j\|_\infty\lesssim_*1$ from HS300 (5) and bounded inputs. For either type in SH318 §4, $\|G_j\|_\infty\lesssim_*1$, $\|\mathcal K G_j\|_\infty\lesssim_* W$ with $W=\lceil\sqrt k\rceil$. The total crossing term omitted at $O(v\alpha)$ vertices, even estimated before tangent replacement over all $t<j$, costs $O_*(\beta k^2 W v\alpha)$. The differentiated tests cost at most $O_*(k^2 W v\alpha)$ there by bounded multiplicity and the entry bound. The dyadic tangent estimate of SH318b uses actual temporal increments, or zero increments on artificial links before the fixed correction.
* For SH318 (7), use the original interior derivative on real links whose incident faces all agree. At the $O(v\alpha)$ other links define $Y$ by differentiating the **formal** action on the array. Its local Taylor formula still holds. Pay $|Y|\le C$ in the integral against the transported $G_j$ on these links. The kernel in (6) has first norm $O_*(1)$ per time average, the total integration length for one $j$ is at most $\sqrt k$, and the kernel entry bound for a differentiated term is the same up to constants. The omitted terms therefore cost $O_*(\beta k^{3/2}v\alpha)$. Retain all endpoint terms of SH318b as there.

Since $\alpha\le3\beta^{-7}$ all these costs fit $O_*(v/\sqrt\beta)$. Applying (4) proves (2) on the stated inputs. The large minimum interval length is a sufficient choice to absorb the artificial seams. No uncontrolled estimate on a conditioned exterior is used.

## 3. The full row and the charge for changing a cut

Here is a separate bound requiring no rectangle inputs. Number the $n=3s^3$ links in any order, for example plane by plane. For independent $X,Y\sim\pi$ put $H_j=(X_{\le j},Y_{>j})$ and
$$
 L_j=\log\frac{\pi_{\le j}\pi_{>j}}{\pi}(H_j),\qquad
 L_*=\max_{0\le j<n} L_j ,
$$
with densities in the corresponding Haar measures. For every real centered unit $f$ and $w=|f(X)-f(Y)|^2/2$,
$$
       1-\|Pf\|^2\ge
         n^{-2} e^{-48\beta} E_w e^{-L_*}
        \ge n^{-2} e^{-48\beta-D}\Pr_w(L_*\le D).                   \tag{5}
$$
To prove this set $a=e^{-12\beta}$. The conditional density of one link given all other links of the spacetime path lies in $[a,a^{-1}]$ by the six incident faces. Keep the integrated temporal links available as conditioning variables. The bounds persist upon forgetting any of the conditioning data. In particular
$1-\|Pf\|^2=E\operatorname{Var}(f(X_0)\mid X_1)$ dominates the expected conditional variance given all other links around one midpoint link $e$. This is at least $a^2/2$ times the integral of the squared difference at two independent uniform values of $e$, with remaining row distributed as $\pi_{-e}$. Taking $e=j+1$, weighting the pair $(H_j,H_{j+1})$ by $e^{-L_j}$ gives $H_j$ its true law $\pi$. Its old value at $e$ given the remaining row, and the new value from $X$ given the prefix, each have density at most $a^{-1}$. Hence
$$
        1-\|Pf\|^2\ge(a^4/2)E[e^{-L_j}|f(H_j)-f(H_{j+1})|^2].
$$
Sum and telescope by Cauchy. This proves (5). For a sweep by layers with at most $b$ changed links per step replace $n$ by the number of steps and $48\beta$ by $48\beta b$, by conditioning on the changed set and counting incident faces. A subvolume upper on the required quantile of $L_*$ would improve the exponent on the full complement if it also pays the probability loss and layer size. It is open.

Two obstacles distinguish this estimate from a mere boundary action count.

1. On [ES314 §§2–4](short314.md), any exchange of a middle slab containing a cube of side $\lfloor s/4\rfloor$ at lag $1\le k\le c\sqrt\beta$, $s\ge C k$, **retaining both starts**, has affinity at most $C\exp[-c(s/k)^3]$ even on the tilted law. Pack the same $\gtrsim(s/k)^3$ boxes entirely inside that cube. The true-pair estimate and the fixed-target estimate apply to those boxes alone, and at least one path is ordinary after domination by the sum of the two squared starts. The close-pair event in ES314 §4 uses only these readings. Thus even the marginalized restrictions give that upper. Any exact change of variables producing those crossed restrictions pays $E_wJ\ge 2c(s/k)^3-O(1)$ by Jensen and marginalization. This rules out an area times polylogarithmic cost for that implementation on logarithmic running at physical sides. In (5) both starts have already been forgotten in the density ratio.
2. A forward information bound cannot replace the reverse charge. Outside Wilson let the row be an equal mixture of $n$ independent Bernoulli variables of parameter $3/4$ or $1/4$ given one common fair label. For even $n$ the information between halves is at most $\log2$ by conditional independence. With independent rows having opposite labels, $L_{n/2}/n\to(\log 3)/4$ in probability by the law of large numbers applied to the two product likelihoods. In fact deviations by a fixed tolerance have probability at most $C e^{-c n}$ by the binomial exponential bound. Under the square tilt for the normalized majority sign (zero on ties), opposite labels have probability $1-O(e^{-cn})$ by the same bound, since same-label majorities agree except on that scale. Thus $E_w e^{-L_*}\le C e^{-cn}$, using $L_*\ge L_0=0$. The independent reset transfer with this very law has gap one. Consequently (5) can lose volume even for a gapped transfer. The mixture illustrates the missing inequality, without claiming such labels occur in Wilson.

At $\beta\asymp\log m$, $M/m\to A>0$, a sign of ratio $e^{-1/m}$ gives norm ratio $e^{-A}$ in the limit. An oscillator of ratio $e^{-2\pi/s}$ gives one when $s/m\to\infty$. Both fit the growing-support lower bounds. A hidden level with loss $e^{-s^3/\sqrt\beta}$ still fits if the local errors in (3) are large enough. One such level costs at most $\log2$ in added log heat for a two-state factor. The many nonzero massless oscillators fail [GA30.5](activation30.md) as there. Neither the physical loss, the heat upper, the unselected vacuum nor the nontrivial interacting identification follows.

**Decision.** Price $\Pr_w(L_*\le D)$ with the actual stationary row, initially at $D=O(s^2\operatorname{poly}(\beta))$ on logarithmic running with $s\gtrsim m$. Retain layer crossing costs. Abandon fixed-start early slab exchanges for this particular upper on the ES314 inputs. Main and open PR searches on Wilson local exchange, Wilson harmonic shift, terminal readout and Wilson cube spectral gap returned no matching bound in the material examined. Literature queries on localized Wilson transfer gaps, observation correlation and area costs in Markov-chain mixing returned finite-volume positivity and comparisons for other dynamics. No outside result is imported. The earlier branch comparisons CR59 §3, MA59 and CR60 distinguish the two laws, the rare-direction tilt and the cost of a thin exchange. No independent standing is claimed.

# AT237. Conditional reflection on a rare event and the cost of a positive majorant

28 December 2026 UTC. On the actual isotropic four-dimensional pure SU(2) Wilson cylinder, the absolute determinant in [TP237 (6)](upper237.md) loses the entire separation even after a growing number of periods. The proof bypasses the diagonal comparison on a long line of [SP235](shuffle235.md). Instead condition on the event to be bounded. Its information cost is paid once over a plane. This gives an exponential upper on errors in distinguishing two assignments.

## 1. Scope

Use stationary time first at even periodic spatial side $s$, probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$ per face. Keep the temporal links, or integrate them to obtain the ordinary transfer with the spatial half weights and its own Perron normalization. Write $l=\log s$. For some absolute $c>0$ take, for sufficiently large $s$,
$$
             1\le\beta\le l^{1/20},\qquad 1\le b\le c\log l .        \tag{1}
$$
The claims also hold at each fixed $0<\beta<1$ with constants allowed to depend on it. Use $t$ for the time direction, $u$ for direction 3 and $z$ for the two remaining spatial coordinates. Take the spatial $12$ plaquette half trace $f$ and
$$
 F=(\tau_{-u} f-\tau_u f)/2,\qquad
 H=F\,\tau_{bt} F,\qquad A=s^{-2}\sum_z\tau_z H .
$$
The plane has fixed $u$ coordinate. Let $A'$ use independent stationary rows at its two ends. For $\delta=c_\beta^b$ with $c_\beta=\beta^4 e^{-168\beta}/2048$,
$$
 \Pr(A\le\delta/4)\le \exp[-\exp(l^{1/6})],\qquad
 \Pr(|A'|\ge\delta/4)\le e^{-s}.                                  \tag{2}
$$
The inputs are the adjacent-strip calculation and extension of [QR129i §§2–3](rigidity129i.md) and the one-step comparison [SP235 (3)](shuffle235.md), with details of the changes below. In particular $\log(1/\delta)=O(l^{1/20}\log l)$. No assumed infinite-volume convergence rate, phase choice or mass gap enters.

## 2. A local reflection bound under conditioning

Let $\mu$ be the actual stationary law and $\nu$ any law invariant under the plane translations in $z$, with $D(\nu\Vert\mu)\le s$. We use the full variation norm. On patches of radius $O(b+1)$ around an integer time plane, $\nu$ agrees with its reflection in that plane to variation at most
$$
                         \exp(-l^{1/4}).                           \tag{3}
$$
The absolute constant in (1) is chosen small enough for each of the fixed radius multiples used below. The same conclusion holds with the third spatial coordinate as normal provided the patch stays in a local lift. This version also applies to an ordinary time torus of length at least $s$.

Here are the details, since applying a large-box reflection estimate directly to the tilted law would be unjustified. Write $D_0=C(b+1)^4$ for the number of local variables and neighboring squares with all required padding. One can place $J\ge c_1 s^2/(b+1)^2$ disjoint translates in the plane with at least two spare lattice layers between them. Conditional on their exterior the reference patch fillings are a product. The chain rule of relative entropy therefore bounds the **sum** of the expected divergences of the separate conditional patch laws, given that exterior, by $s$. Reduce each conditioning to its exterior plaquette neighbors by convexity. All reduced costs coincide by translation invariance. Exact local resampling consequently changes a marginal read inside the patch by variation at most $\epsilon_0=\sqrt{2s/J}$ by Pinsker, also for the reflected law. This argument works on the stationary cylinder by its finite Wilson specification. For the infinite-time law only finite patch sets are being resampled.

For a one-step strip against the reflection plane take the difference $D$ of the two densities on the strip list after padded resampling, as in QR129i (4). These densities are locally gauge invariant and bounded by $\exp(C\beta D_0)$. With $p=\lceil l^{1/3}\rceil$, $v=s^{-1/4}$, either sign, and $\theta$ the indicated reflection, one has
$$
 J^{-1}\log E_\mu\exp\left[\pm v\sum_{j=1}^J
                       \tau_{z_j}(D-D\circ\theta)\right]
       \le v e^{-p}+ v^2 \exp(o(l)).                               \tag{4}
$$
The same bound permits different bounded scalar multiples of a fixed plaquette mark on one adjacent layer. To verify it use the QR129i two-step factorization in **one layer of placements**. With $C_E$ the product of crossing convolutions and $W$ the central spatial weight on the local slots, the unprojected kernel there is $C_E W C_E$, and the signed derivative is $L W C_E-C_E W L^*$ with $L(x,y)=C_E(x,y)D(y,x)$ in temporal gauge. All factors in $W$ lie between $\exp(-C\beta D_0)$ and one as a product, and no central plaquette meets two groups.

For clarity on uniformity, the Taylor error in $L$ at order $p$ is at most
$e^{C\beta D_0}(C\beta D_0)^{p+1}/(p+1)!$ by expanding the local Wilson exponential and crossing, with the conditional normalizers independent of the displayed variables. This is $\le e^{-2p}$ since $\beta D_0=O(l^{1/20}(1+\log l)^4)$. For the polynomial plaquette allow four extra degrees. Invert the convolution in the first argument on summed degrees at most $4p+4$ using its one-link lower $e^{-\beta}\beta^j/(4\cdot6\cdots(2j+2))$ from the sphere moments in QR129i (5). Thus $L=C_E S+O(e^{-2p})$ pointwise with
$$
 \log(1+\|S\|)\le C\beta D_0+C(p+1)\log(2+p)=o(l)
$$
for $\beta\ge1$, with an extra $O_\beta(p+1)$ at fixed smaller coupling. The error estimate is before division by any small tilted probability.

Use $B=W^{-1/2}SW^{1/2}-(W^{-1/2}SW^{1/2})^*$ between the two half weights. The replacement with middle $I\pm vB$ reproduces the derivative to error $e^{C\beta D_0-2p}$. The original second-order remainder is at most $v^2 e^{C\beta D_0}$ by the bounded mark and $v e^{C\beta D_0}=o(1)$. Relative to the positive zeroth kernel, bounded below by $e^{-C\beta D_0}$, the replacement remains entrywise positive and the comparison costs at most the right side of (4) in log after adjusting the $o(l)$ term. The operator norm costs only $\exp(v^2 e^{o(l)})$ by skewness. Conditional on the remaining central links tensor these middle operators across groups, then use the direct integral norm. After the endpoint gauge averages the two unmarked factors are the usual transfers. In stationary time test between the two unit Perron vectors and divide by the Perron root squared. For a periodic normal direction use trace Hölder charging all ordinary steps the Schatten norm at the period and the middle the operator norm. This cancels the true periodic divisor before sending the time period to infinity if required. This proves (4).

Entropy and (4) now give $|E_\nu(D-D\circ\theta)|\le s/(Jv)+e^{-p}+v e^{o(l)}\le e^{-p/2}$. This expectation differs from $\int D^2$ by at most $2\epsilon_0 e^{C\beta D_0}$. Cauchy and resampling give variation $\le e^{-p/10}$ on the adjacent strip.

Finally use the extension in QR129i (6) to enlarge the strip one layer at a time at either end. Its known-side multiplier and inverse cost $e^{C\beta D_0}$. In its moment argument the order-$j$ coefficient sum is at most $e^{C\beta D_0}(C\beta D_0)^j/j!$ and $\beta^{-k}\le1$ at $\beta\ge1$ in the degree-$k$ moment estimate. Hence one enlargement takes error $e$ to at most
$$
        2\epsilon_0+\exp(C(1+\beta D_0)^2)(e+2\epsilon_0)^{1/16}.
$$
For fixed $\beta<1$ absorb its additional exponential in $j$ into the constants. Begin with the extra spatial padding of two units per extension. There are at most $C_2(b+1)$ extensions. As in QR129i §4 the final negative log is bounded below by $16^{-C_2(b+1)}p/10-C(1+\beta D_0)^2-O(1)$ whenever this is large and positive. Choosing $c$ so $C_2 c\log 16<1/24$ proves (3). This calculation depends on the size of a **single** local mark, even when the conditioning event reads the whole plane.

## 3. From approximate translation to very small errors

Take even $a$ the first such integer at least $b+2$. Two reflections of the time coordinate through integer planes give the shift $\tau_{\pm at}$. Thus for any $\nu$ of §2,
$$
     |E_\nu(A-\tau_{\pm at}A)|\le2e^{-l^{1/4}}.
$$
Apply (3) to one translated $H$ at a time. Equivalently use invariance in the two transverse coordinates. Condition $\mu$ on any one of the four signed events where the difference exceeds $e_0=\exp(-l^{1/5})$ in that sign. Each event is invariant in the plane, so probability at least $e^{-s}$ would give a law of §2 and contradict this inequality. Consequently
$$
     \Pr\{\max_\pm|A-\tau_{\pm at}A|>e_0\}\le4e^{-s}=:\eta .          \tag{5}
$$
No local comparison on the full support of $A$ was made.

Write $p(x)=\Pr(A\le x)$ and set $G=1_{\{\tau_{at}A\le x\}}$. Under reflection $\Theta$ about $b/2$ its partner is $1_{\{\tau_{-at}A\le x\}}$. Use SP235 (3) on each $F$ with this same $G$, whose support starts beyond row $b$. Moving the two plaquettes to positions $-1,+1$ instead of $0,1$ leaves their eight distinct links, polynomial coefficients, Haar square integral and incident-face bound unchanged. That argument gives for $p(x)>0$
$$
 \delta \frac{(p(x-e_0)-\eta)_+^b}{p(x)^{b-1}}
       \le E[A(\Theta G)G]\le (x+e_0)p(x)+\eta
             \qquad (\delta/4\le x\le\delta/2).                   \tag{6}
$$
Indeed $E[(\Theta G)G]\ge p(x-e_0)-\eta$ by (5), while on $G=1$ outside the exceptional set, $A\le x+e_0$. In SP235 the denominator is $(EG^2)^{b-1}=p(x)^{b-1}$. This is important for rare events.

For large $s$, $e_0\le\delta/8$. When $p(x)\ge8\eta/\delta$, (6) gives $p(x-e_0)\le (3/4)^{1/b}p(x)+\eta$. Otherwise use $p(x-e_0)\le8\eta/\delta$. Iterate downwards from $x=\delta/4+\lfloor\delta/(4e_0)\rfloor e_0$ to $\delta/4$. The resulting upper is
$$
        (3/4)^{\lfloor\delta/(4e_0)\rfloor/b}+C b\eta/\delta.
$$
Since $\log(1/\delta)=o(l^{1/5})$, this proves the first assertion of (2).

For the mismatch condition on the second row, with arbitrary observed coefficients $a_z=\tau_z F$ there, $|a_z|\le1$. For the first field the sum $s^2 A'$ is a sum of $a_z$ times half the difference of two plaquette marks on the opposite neighboring planes about $u=0$. Partition the $z$ plane into a bounded number of classes with disjoint padded patches in each class and no common central plaquette. One may color the bounded-degree conflict graph. Apply (4) to each class in direction $u$, on the finite time torus first and then in the stationary limit. The log cost is at most $s^2(v e^{-p/3}+v^2 e^{o(l)})$ per class, absorbing constants. The mark is a gauge-invariant polynomial as required there. If $|A'|\ge\delta/4$, some signed class sum is at least $c_3 s^2\delta$. Chernoff and the union bound give probability $\le C\exp(-c_4 s^2 v\delta)\le e^{-s}$ for large $s$. The bound is uniform in the conditioning. This finishes (2).

## 4. Consequences and decision

For $N$ independent true stationary pairs, threshold the $N^2$ scores at $\delta/4$, with the second labels permuted uniformly. The probability of failure is at most
$$
              N\exp[-\exp(l^{1/6})]+N^2 e^{-s}.                  \tag{7}
$$
In particular $N$ may be as large as $\exp(\exp(l^{1/7}))$. A permutation is recovered from the unique matching when all scores separate. The scores share the $N$ original pairs. No extra independent trials are counted.

For $N=2$ the optimal success is $(1+V_b)/2$ in the notation of TP237. Hence with $b=2nm j$ in (1), $j\ge1$ integral, (7) forces
$$
 \|\,|W^j|\,\|/a_{\rm th}^{2j}\to1,\qquad
 a_{\rm th}=1/\operatorname{Tr}(T/\lambda)^{2nm},
$$
with entrywise absolute value after integration. This also applies at logarithmic running $\beta\asymp\log m$ when the spatial sides are sufficiently large as in (1). For instance at fixed $n,j$ choose even sides with $\log\log s/m$ sufficiently large. It does **not** reach $2n\sim C_*\log(s/m)$ in the usual spatial-first test. Unlike a statement for a typical fixed local field, the conclusion rules out a positive majorant of the whole signed kernel in this regime. At fixed $0<\beta<2/7$ on [IC184i §1](sharp184i.md) and [SG184i](sphere184i.md), the true transfer already has uniform exponential decay at fixed spacing. Thus even an actual gapped Wilson control can have this obstruction. The collapsing trajectory of [UC237 (5)](unequal237.md) is outside (1).

**Decision.** Increasing the number of time periods before taking absolute values cannot rescue that argument through (1). Keep the opposing permutations signed, or estimate UC237 at its later length. No physical spectral lower on the interacting trajectory, simple vacuum or total field identification is obtained. This is conditional on the indicated working lemmas, without independent or formal verification. [Finite checks](tilt237.py) test the threshold iteration, time displacements and permutation count. The comparison uses the tilted-strip proof specifically at QR129i (4)–(6), bypassing QR129i (1) on a full score support. See TP237 and [UC237 §5](unequal237.md) for the source and prior-work comparisons.

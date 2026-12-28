# AV255. The nonzero Fourier strip and the stationary vacuum

28 December 2026 UTC. Working argument using [CR113 §§2,5](critic113.md), [AD48 §2](adverse48.md) and the first twisted Cauchy step of [UF255 (4)](fold255.md). Pure isotropic Wilson SU(2) in four dimensions, normalized Haar, half trace, $\beta>0$ arbitrary at each cutoff, no empirical running. Take $m\to\infty$ through powers of two, $s=m^{12}$, $R$ the true transfer on the periodic spatial cube including gauge averaging and both spatial half actions, divided by its Perron root. Write $Z_u=\operatorname{Tr}R^u$. Distinguish the ordinary periodic $s^4$ law from the infinite-time stationary law at this same cutoff and spatial side.

On the ordinary four-cube let $\mu$ be the raw translation spectral measure of a real gauge-invariant mark $F$ bounded by one, with all widths at most $l=wm$ for fixed power of two $w\ge1$, at stride $l$. Put $J=s/l$ and use principal angles. We claim for each axis $i$ that
$$
 \sup_m Z_{s/2}<\infty\quad\Longrightarrow\quad
 \lim_{\xi\downarrow0}\limsup_m
     \sum_{0<|q_i|\le\xi}\mu(q)=0 .                                   \tag{1}
$$
The exact zero plane is omitted. In (1) use real nonnegative masses, normalized to sum to the ordinary raw second moment. In particular
$$
                   \limsup_m Z_{s/2}<2                                \tag{2}
$$
suffices for a simple vacuum on any **stationary** matched completion on which bounded buffered local families and constants are total. Require convergence of the time-translated reflected Grams at fixed physical delays and means with the constant, without changing the stationary law. This removes the need for convergence of the late trace to one in that conclusion. It does not prove (2), identify the ordinary periodic limit with this completion, or give a physical lower edge.

## 1. An angular bound with both indices active

Split into parities about the four midplanes of a containing box as in CR113 §3. A fixed factor suffices to recombine by Cauchy. Fix $j$ and write $W$ for its stride shift. On one piece take
$$
 F_L=L^{-1}\sum_{a=0}^{L-1}W^a F,\quad Y_L=(1-W^L)F_L,\quad
 d=Ll,\quad D=J/L ,
$$
for dyadic $L$. In coordinate $i\ne j$ shift the original box to center in $[0,d]$. The $Y_L$ have width at most $2d$ in $j$ and definite parity in $i$. Work at stride $d$ in all axes at this scale. On any torus used below, with the scale-dependent centering translations omitted inside norms, translation invariance and the parallelogram identity give
$\sum_L\|Y_L\|_{\rm raw}^2\le4$ since $\|Y_L\|^2=4(\|F_L\|^2-\|F_{2L}\|^2)$.

Write $K$ for the marked slab kernel over width $d$ in axis $i$, in Perron units. Diagonalize the commuting transverse translations and transfer with eigenvalues $r_b$ of the latter. To each ordered pair with $r_a\ge r_b$, $r_a>0$, assign
$$
   x=(r_b/r_a)^d,\qquad
   \nu_{ab}= Z_s^{-1}r_a^{s-2d}|K_{ba}|^2 ,
$$
where $a$ is the outer state and $b$ the inner state at the initial face. Keep the transverse momentum difference $p$ at stride $d$. Halve weights for equal eigenvalues. For each set of transverse labels the mass is bounded by the corresponding raw squared norm, by projecting the mark transversely and applying reflected Cauchy at zero gap. The weight can only decrease upon restricting to this orientation.

For each fixed $\alpha>0$ some $0<x_*<1$ and $c_\alpha>0$ give
$$
 \sum_L\nu_L\{|p_j|\ge\alpha,\ x\ge x_*\}
                  \le C_\alpha Z_{s/2}^2 e^{-c_\alpha N}             \tag{3}
$$
for every sufficiently large even $N$ with $100N\le\min_L D$. Here $\nu_L$ sums the displayed weights. The same result holds for a single $F$ at $L=1$. To prove it let $U,V$ be stride $d$ shifts in $i,j$, $A$ time reflection in $i$ at zero and $D_0$ exchange of these coordinates. Form
$$
 G=U^{3+N/2}V^{-N/2}(1-V/2)^N p_N(U)Y_L,
$$
where $p_N$ truncates $(1-z/2)^{-N}$ at degree $20N$. The supports of $G$ and $AG$ are in opposite strict halves in the level $x_i-x_j$. Indeed the $i$ coordinates before reflection are between $(3+N/2)d$ and $(4+20N+N/2)d$, while $|x_j|\le(2+N/2)d$. Use the unnormalized pairing of the two halves from UF255 §2 before dropping either mark. Cauchy removes the tangential translation, giving
$$
 0\le E_{\rm ord}[(AG)G]\le
 \frac{Z_{s/2}^2}{Z_s}
 \left(E_{\rm plain}[(D_0G)G]E_{\rm plain}[(D_0AG)AG]\right)^{1/2}.
$$
The plain torus has periods $s(e_i+e_j),(s/2)(e_i-e_j)$ and the two unchanged ones. The partition ratio bound is AD48 (3), with no bounded-trace assumption needed in that inequality itself. Reflection in either bounding plane yields the same squared integral since the two reflections differ by a period.

The plain pairings cost at most $C\|Y_L\|_{\rm raw,plain}^2$ and $C\|A Y_L\|_{\rm raw,plain}^2$ respectively. Here $A$ acts on the lifted local pattern, without requiring a symmetry of the plain torus. For the second use the reversed time filter on the lifted $AF$. The two dyadic sums telescope separately, by translation invariance also for the reflected mark. Indeed for the full series transfer the translation multipliers to one side by unitarity. Exchange interchanges the two variables, and $A$ inverts one, so the resulting product has modulus one. The truncation error in operator norm is at most $[6(2/3)^{20}]^N$ by evaluating the positive series at $3/2$, while the untruncated multiplier norm is at most $3^N$. Sum over scales on this one plain torus. On the ordinary left each retained ordered pair contributes its weight times at least
$$
             x^{6+N}|1-e^{ip_j}/2|^{2N} p_N(x)^2 .
$$
This follows directly by moving the mark away from the initial face, trading outer steps for inner steps in both copies. No division by a small eigenvalue outside the retained pairs is needed. On $|p_j|\ge\alpha$ the ratio $\sqrt{x}|1-e^{ip_j}/2|/(1-x/2)$ exceeds one uniformly near $x=1$. The same series tail proves (3).

## 2. Finite strips without replacing a tilted law by its vacuum

Here are the finite Fourier details of the passage from (3) to (1). In a given transverse projection of raw squared norm $b$, the correlation at lag $k$, $1\le k<D$, is
$$
      \epsilon_i\int(x^{k-1}+x^{D-k-1})\,d\nu_L
$$
with the same transverse restriction, where $\epsilon_i$ is the midpoint parity in axis $i$. This is the ordered two-index trace. Pair the other orientation by $(a,b)\mapsto(\bar b,\bar a)$ in simultaneous conjugate eigenbases. This preserves the momentum difference and absolute matrix entry by transpose parity in real coordinates. Equivalently sum squared norms of the entire momentum and eigenvalue blocks. The half weights avoid doubling ties. Both-zero pairs drop out for $D>2$.

Consequently on transverse labels $|p_j|\ge\alpha$, the raw mass also restricted to $|p_i|\le\xi$ is at most
$$
 C_\alpha(\xi+1/D)b+ (4/x_*)\nu_L\{|p_j|\ge\alpha,x\ge x_*\}.                \tag{4}
$$
Indeed the small-$x$ geometric sums are bounded absolutely by $2/(1-x_*)$ per Fourier label before division by $D$. For the large-$x$ part the absolute sum **after division over all labels** is bounded by a constant per unit weight. To see this, for $0<x<1$ the nonzero-lag coefficients are $x^{-1}(x^k+x^{D-k})$. Give this sequence lag zero $(1+x^D)/x$. Its Fourier transform is nonnegative by periodizing $x^{|k|}$ and multiplying by $(1-x^D)/x$. Subtract the added constant at lag zero. The resulting absolute mass is at most $2(1+x^D)/x$, also at $x=1$ by a limit.

For $0<\eta<1/8$ small use all dyadic $L$ up to the largest at most $\eta J$. Take $N$ the largest even integer $\le1/(100\eta)$. For $I=[\pi/2,2\pi/3]$ in axis $j$, apply (4) in each other coordinate, keeping any existing transverse restrictions, then sum over scales. Since $1/D\le\eta$, the mass summed over the $Y_L$ in $p_j\in I$, $|p_i|\le\eta$ for all $i\ne j$, is at most $C\eta^3+C e^{-c/\eta}$ under the first hypothesis of (1). We used (3) on each of the three pairs and the summed raw square bound. No sum of separate per-scale approximation errors enters.

Now consider $\eta/(2L)<\max |q_i|\le\eta/L$ on the original grid and take $j$ a largest coordinate. Averaging to $F_L$ costs at most a fixed factor since its multiplier has modulus at least $1/2$ there. Passing to stride $d$ gives $\eta/2<|p_j|\le\eta$ and $|p_i|\le\eta$ otherwise. Extra labels folded in only increase this bound. Use the exact finite comparison in [CR113 §5, No concentration at the common origin](critic113.md) for $F_L$, which has midpoint parity in $j$ in width $d$. At fixed transverse restriction the mass at each such nonzero angle is at most $C/\eta^2$ times its mass at **any** angle in $I$. The comparison uses the two-index geometric sum above evaluated off zero, subtracting the value at $\pi$ for positive parity. Average over the order $D$ angles in $I$ and sum at most $C\eta D$ target angles. On $I$ the multiplier $1-e^{ip_j}$ is bounded away from zero. Thus the shell costs at most $C/\eta$ times the just-estimated mass of $Y_L$. Summing gives $O(\eta^2)$ for the whole punctured cube. Indeed the remaining radius is less than $1/J$, below the smallest nonzero angle.

For the rest of the strip in (1), some other coordinate has magnitude at least $\eta$ when $\xi<\eta$. Apply (4) to $F$ alone at $L=1$ and use (3) with $N$ tending to infinity and $100N\le J$. First send $m$ to infinity, then $\xi$ to zero at fixed $\eta$, then $\eta$ to zero. This proves (1).

## 3. Remove the exact zero angle by moving a long average

Let $U$ be time stride $l$, $B_0=J/8$ and $M$ a fixed positive integer. Form
$$
        Q=(1-U^{B_0}) M^{-1}\sum_{k=1}^{M} U^k F.
$$
Its ordinary squared norm tends to zero in the upper limit $m\to\infty$ followed by $M\to\infty$. The multiplier vanishes at time angle zero, is bounded by two on the punctured strip in (1), and elsewhere costs $O(1/(M\xi))$ for fixed $\xi$. The support of $Q$ fits in the first half circle for large $m$. Its reflected return at zero is bounded by this raw squared norm, yet retains at least the ground outer contribution
$$
 \frac1{Z_s}\sum_{b>0}|(K_F)_{b0}|^2
  (1-r_b^{lB_0})^2
   \left(M^{-1}\sum_{k=1}^M r_b^{lk}\right)^2 .                     \tag{5}
$$
All other terms are nonnegative. Here $K_F$ uses the original slab starting at zero, with any fixed physical buffer included. By (2), $r_1^{lB_0}\le(Z_{s/2}-1)^{1/4}\le c<1$ eventually. Drop the difference factor at constant cost. What remains, multiplying by $Z_s$, is exactly the squared stationary reflected norm of the forward average after stationary centering. At each fixed $M$ this passes to the matched limit. Since the average acts as identity on the invariant subspace, the centered invariant projection vanishes. Totality proves simplicity.

There is a joint consequence. Set $S=s/m$, $G_u=\log Z_u$ and take even $B$ with $B/m\sim C_*\log S$. Add the three heat inputs [UF255 (1)](fold255.md) with logarithmic squared pitch and $\delta<3$. Its §4 estimate of the restricted ratio weight at zero gap is on the finite ordinary cube, before any matching. Keep just the ground outer terms. Their common divisor $Z_s$ is bounded by (2). Thus the stationary spectral weight of the time difference below any fixed $E<(3-\delta)/C_*$ vanishes as well. On the matched stationary completion that difference multiplies spectral weight by $(1-e^{-x})^2/4$ at physical energy $x$, so (5) and totality give norm retention at most $e^{-(3-\delta)t/C_*}$ on the vacuum complement over every further $t>0$ after arbitrary waits. This concerns surviving limiting vectors. In particular at $\delta<12/11$ the two bounds $G_B\le S^{\delta+o(1)}$ and $\limsup Z_{s/8}<2$ suffice on this dyadic scaling by monotonicity and $mS=S^{12/11}$. Neither bound has been obtained here. There is no uniform cutoff estimate on vectors lost in the limit.

## 4. What remains

The bound $Z_{s/2}<2-c$ alone is **not** a physical loss test. Independent fair signs with dispersion $2\pi |j|/S$, $0<|j|_\infty\le S=s/m$, have $\log Z_{s/2}\le\sum_{j\ne0}e^{-\pi|j|}$. For a strict test, multiply the speed by four. Then the sum is at most $[(1+z)/(1-z)]^3-1<\log 2$ with $z=e^{-4\pi/\sqrt3}$, yet the same inner cube as in UF255 §5, shrunk by four, still violates the early subcubic log heat upper. Adding a fixed positive mass makes the late test hold and removes that violation for large enough $C_*$. A single sign with physical energy $1/S$ also passes (2) and has a static limit. It lacks the four-dimensional angular estimates used above. These controls concern the trace hypothesis alone.

There is also a reason to keep the two limit laws separate. In the two-state chain $r I+(1-r)\Pi_\pi$, $r=e^{-1/s}$, $\pi(1)\to0$, the stationary indicator of 1 has vanishing variance while its ordinary circle mean tends to $1/(1+e)$ by the two diagonal entries of the $s$th power. This example has no Wilson geometry. The exact zero mode was removed deliberately in (5), with no transfer of a thermal variance to stationary space.

**Decision.** Use the bounded late heat for the stationary match. To transfer the conclusion to the ordinary four-cube, control the exact zero-frequency variance of centered local averages there, including pairs of thermal excited states. To obtain a physical edge still attack the early heat or the retained-wall loss of [RW255](retained255.md). No unconditional trace estimate, nontrivial interacting total matching or general group conclusion follows.

The search continues [UF255](fold255.md) and CR113, including its §5 convergence-only improvement. The new inputs are the ordinary twisted Cauchy estimate before removing either factor, the sum over all oriented energy pairs and the punctured strip in place of an estimate of the atom. [Finite checks](angular255.py) concern geometric sums and controls. A second same-family reader examined the lifted reflection, momentum orientation, angular sum and stationary extraction. No independent or formal verification.

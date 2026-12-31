# UD311. From the compact ordinary test to GA30 and uniqueness without selecting a stationary law

31 December 2026 UTC. Conditional working consequence of [SD311](drift311.md) with its transfer and enclosure inputs. [Finite checks](unique311.py). Same family only. Compare [TC310 §§2–3](twocut310.md) on the weaker late test, [VG264 §1](vacuum264.md) on stationary symmetries and [GA30](activation30.md#limits-and-discrimination). No measured input.

Use the isotropic four-dimensional pure Wilson SU(2) conventions of SD311, positive-face cost, probability Haar, periodic spatial sides, true normalized transfer with integrated temporal links and both spatial half actions. Assume the ordinary seed (1) there at one large even $M$, at a **fixed** finite $\beta>0$. All constants below are absolute apart from those explicitly indicated. Write $g(t;l)=\log\mathrm{Tr}R_{l^3}^t$.

## 1. Large-volume heat

For integers $t\ge C_0 M$ and $l\ge 2t$,
$$
              g(t;l)\le C(l/t)^3 e^{-ct/M}.                            \tag{1}
$$
Indeed SD311 §5 reaches the ordinary [DP256](drift256.md) seed at side at most a constant times $M$. DP256 §§2–3 then gives a side $n_*\le C'M$, $t_*=4n_*/7$, with $u_*=\exp g(t_*;n_*)-1<10^{-5}$. Along $t_i=2^it_*$, $n_i=7t_i/4$, it gives $1600u_i\le(1600u_*)^{2^i}$ by first enlarging all three spatial sides then squaring the excited weights. Take $t_i\le t<2t_i$. Enlarge each side at the old time $t_i$ by [CR141 (5)](critic141.md), $x=t_i$, and then use decreasing heat. The factor on $g$ is $[(l-t_i)/(n_i-t_i)]^3\le(8l/(3t))^3$. This proves (1), including arbitrary intervening sizes.

Take $m$ inverse spacing, $M/m\to A_0\in(0,\infty)$, $L=l/m\to\infty$ and $t=2u$ with $t/m\sim C_*\log L$. Then
$$
               g(2u;l)\le L^{3-cC_*/A_0+o(1)} .
$$
In particular for sufficiently large fixed $C_*$ this supplies GA30.5 with $\delta=0$, with heat tending to one. This uses the dyadic heat induction, not just one exponentially contracting level. Multiplying a fixed-energy sign by arbitrarily many independent copies preserves the first gap but need not preserve (1).

## 2. A symmetric finite-volume estimate without symmetric infinite-law input

Let $W_n$ be the full raw partition at equal side $n$ and $p_n=n^{-4}\log W_n$. Use arbitrary sufficiently large even $n\ge2C_0M$. Write $p_\infty$ for its thermodynamic limit. Bounded finite-range interactions give existence by tiling with cubes and discarding boundary faces with a vanishing density, first sending the tiled side to infinity then the tile side to infinity. Then
$$
  0\le D_n=n^4(p_n-p_\infty)\le C e^{-c'n/M}.                           \tag{2}
$$
Double the four axes one at a time. Each change of pressure is nonnegative in the decreasing direction and bounded above by the old log heat divided by the old volume. This follows by reading that axis as time and cancelling the ordinary Perron powers. Each such heat log is bounded by $27g(n/2;n)$, using time monotonicity and CR141 (5) at $x=t=n/2$ on the previously doubled sides. Thus $n^4(p_n-p_{2n})\le108g(n/2;n)$. Sum the dyadic changes with the volume factor $16^{-i}$ and apply (1).

Take any stationary (all lattice translations) Wilson Gibbs law $\nu$ with the given finite-window conditionals, and let $\bar\nu$ be its average over the sixteen coordinate reflections about the origin, reversing oriented links by inversion. Do **not** assume $\nu$ invariant under those reflections. Write $\mu_n$ for the ordinary torus law. For any real measurable $|f|\le1$ supported strictly inside a cube of side $n/2$, including both endpoints of each used link, we have
$$
                   |\bar\nu f-\mu_n f|\le\sqrt{2D_n}.                  \tag{3}
$$
Translate the support inside the first half of each axis. Let $G$ be the mean of the sixteen reflected copies of $f$ in the $n$-tile, reflecting across the middle coordinate planes. By stationarity $\nu G=\bar\nu f$ and $\mu_n G=\mu_n f$ by the ordinary Wilson symmetries.

Tilt the $n$-torus density by $e^{zG}$ for real $z$, using this mark once per $n$-tile on the larger tori of side $2^j n$. The tilted pressure per site cannot increase in these doublings. For each axis cut at the two boundary planes of a half period. The integral is a trace of $A A^*$ with the two reflected slabs, using half weights for the faces on each cut and integrating the normal links separately. The bounded insertion factors lie strictly inside their slabs. The other slab is the reflection even when the common period consists of several tiles, by periodic repetition and reflection of the half-tiles. On doubling that axis the integral becomes $\mathrm{Tr}((A A^*)^2)\le(\mathrm{Tr}A A^*)^2$. This needs neither rotation symmetry of $f$ nor a sign restriction on $z$.

Conversely the relative entropy of the restriction of $\nu$ to the positive links based in an $N$-cube against its ordinary periodic law is $O(\beta N^3)$. Condition on all exterior links. The conditional density against Haar differs from the periodic one by boundary terms only, including for the outgoing links identified with wrap links in the periodic list. The oscillation of the action difference is $O(\beta N^3)$, also bounding the log density ratio after normalization. Averaging does not enlarge this upper. Jensen with this density gives the log moment of the sum of all tile tilts under the large ordinary torus at least $z(N/n)^4\bar\nu f-O(\beta N^3)$. Divide by the number of tiles and send $N=2^j n$ to infinity **at fixed** $n,\beta,z$. Combining both bounds gives
$$
 z\bar\nu f\le \log E_{\mu_n}e^{zG}+D_n
             \le z\mu_n f+z^2/2+D_n.
$$
The second log derivative is a tilted variance of a variable in $[-1,1]$, hence at most one. Both signs and optimization give (3).

## 3. Remove the averaging before the cutoff limit

At the same fixed coupling take a subsequential local limit $\nu_*$ of the ordinary stationary cylinders as the spatial side tends to infinity. The cylinders themselves are the limits of periodic time at each fixed side by the positive simple top. Compactness of the group gives subsequential existence, and the finite-window conditional identities pass to local limits by continuity of the bounded Wilson kernels. The cylinders have all coordinate reflection symmetries, inherited from the periodic integrals. In particular $\bar\nu_*=\nu_*$.

This law is mixing under unit time translation. Indeed for any two bounded continuous local marks with disjoint support slabs separated by $h$ empty steps, the cylinder covariance is bounded by
$$
            2\|f\|_\infty\|g\|_\infty e^{-ch/M}.
$$
Condition on the full rows bounding the empty gap in stationary time. The conditional readings at the ends have second norms at most the original sup norms. Gauge averaging over the disjoint supports can first be done separately by independence of the vertex changes of frame. Alternatively the full transfer across at least one empty step contains the gauge projection and kills its orthogonal complement. Subtract the constant and apply (1) of SD311. This estimate passes to the fixed-coupling spatial limit. Local continuous functions are dense in $L^2$, so time-invariant events under $\nu_*$ have probability zero or one.

Now send even $n\to\infty$ at fixed cutoff in (3) for each fixed local continuous $f$. Both $\bar\nu$ and $\nu_*$ give the same limit, so they coincide as laws. Since the identity reflection was included, $\nu\le16\nu_*$. Its density is time-invariant by stationarity and equals one by ergodicity. Therefore **the stationary Wilson Gibbs law is unique at each cutoff satisfying the seed**. This proof does not require first proving reflection symmetry for an arbitrary stationary DLR law. It says nothing about nonstationary boundary states.

Consequently (3) holds for $\nu$ itself, simultaneously for all bounded local marks in a half cube, hence in total variation there. For $n/M\to\infty$ the error is exponentially small in $n/M$, even at changing cutoffs. For a bounded mark of growing size $B$ multiply the error by $B$. No estimate for unrestricted unbounded marks follows. With $M/m\to A_0$ and the total positive-time stationary matching hypotheses of SD311 §5, any such stationary volume-first choice gives that same simple vacuum and edge. For torus approximations of sets of bounded marks use (3) before taking the common positive-time Gram limit. A total interacting match is still needed.

## 4. Controls and decision

The rate in (2) is obtained at fixed coupling before comparing with any infinite law. Using a torus of changing side directly as the DLR reference without the larger-volume limit can leave a surface term. Omitting ergodicity after (3) would be invalid. For example the uniform mixture of the two constant sign fields is the reflection average of either pure law if reflection also reverses the sign, yet they differ. The mixture is time invariant and fails mixing. A static twofold transfer degeneracy also contributes $\log2$ to the log heat at every time. The even massless control fails the seed in SD311 §6 and the full massless oscillator gas fails (1) at the logarithmic aspect by GA30. These controls do not prescribe Wilson phases.

The pressure tilt is related to [TC310 §3](twocut310.md) and [VI263 §2](vac263extra.md). Here a vanishing total pressure difference allows a bounded reflected mark directly. The weaker late hypotheses in those arguments do not give (2) by this proof. Main code and open PR searches for Wilson reflected pressure stationary DLR returned no matches. The argument above derives the entropy and reflection steps directly. The runner tests the reflected direction of doubling, the one-step pressure accounting, the dyadic factors and the need for ergodicity. No formal verification or novelty claimed.

**Decision.** On the stronger ordinary compact test, drop separate assumptions on stationary reflection symmetry, phase selection and the early log heat. Use one margin at the physical interval for these conclusions. Keep TC310 for weaker vacuum-only hypotheses. Obtaining the margin at logarithmic running and constructing a nontrivial total continuum theory remain open.

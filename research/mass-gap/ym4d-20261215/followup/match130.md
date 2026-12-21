# RM130. One rare Wilson event can retain its exact rate in all eight directions at once

21 December 2026 UTC. Working argument on [MP112 §§1,4](match112.md)'s volume-first phases, [MA63](match63.md)'s axial transfer and [MA53 (2)](match53.md)'s cone in each ordered pair. Use ordinary isotropic four-dimensional Wilson SU(2), probability Haar, spacing $1/m$, cost $\beta_m(1-\mathrm{ReTr}\,U_p/2)$. Use the true probability law, including temporal integrations and spatial half weights in the transfer divided by its Perron value in stationary finite notation. Same-family exploration, independent verification open.

## 1. A single subset must work for every direction

At each cutoff use the links of a cube of bounded physical width, or just its tangential boundary links, modulo gauge. Denote the record by $X$, its stationary law by $\pi$. For a signed coordinate direction $i$, put its reflected copy on the **negative** $i$ side at face-to-face gap $t$ in physical units. Use even lattice rounding. Read the other copy in reflected coordinates. Let $K_i(t)$ be its conditional probability kernel given $X$, in the actual phase. Its two marginals agree and it is reversible and positive semidefinite by reflection. No finite-box boundary condition is imposed.

Take a family of events $D$ in the record of mass $p=\pi(D)>0$ with $p\to_\omega0$ on a common free refinement. For $B\subset D$ define
$$
 A_i(B,t)=\lim_\omega p^{-1}\langle1_B,K_i(t)1_B\rangle_\pi .
$$
The denominator is always $p$. Put
$$
 M_D(t)=\lim_\omega\sup_{B\subset D,\ \pi(B)>0}
 \frac{\pi(B)}p\ \mathop{\rm ess\,inf}_{x\in B}
                 \min_{i\in\{\pm e_0,\pm e_1,\pm e_2,\pm e_3\}} K_i(t)(x,B).
$$
Here $+e_0,-e_0$ denote the two time directions. The subset may depend on the cutoff and $t$. The reflected vector of $1_D/\sqrt p$ has mean zero in the limit. Write $g_D$ for its lower physical energy in positive time, infinity for the zero vector, using any strictly positive buffer. Then
$$
 \boxed{\quad \lim_{t\to\infty}-t^{-1}\log M_D(t)
      =\lim_{t\to\infty}-t^{-1}\log A_i(D,t)=g_D
                       \quad\text{for every }i .\quad}                 \tag{1}
$$
Use $-\log0=+\infty$. If $g_D<\infty$, then for each $\delta>0$ and every sufficiently large fixed $t$ one can retain a fraction $e^{-o(t)}$ of $D$ in the refinement limit with **each** conditional return to the retained set at least $e^{-(g_D+\delta)t}$ almost everywhere on it. Thus in an experiment that uses fresh conditional draws one may even choose directions after seeing the current record. These draws need not have the joint law of eight neighbors on a single field.

This is a test for the rare subspace of [PM129 §1](match129.md) for any cap $0<P_m\le1$. Take the infimum in (1) over tangential shell events of mass $o_\omega(P_m)$. On PM129 §3's inputs this gives its exact lower energy, since every shell vector belongs and that section detects each strictly larger finite energy by one normalized shell indicator. This test only sees events visible to the local records. No plane factorization is needed for (1).

## 2. A complex displacement estimate

For any one $B$ the return $A_i(B,t)$ is the Laplace transform of a positive measure of mass at most $r_B=\lim_\omega\pi(B)/p$. Use the unit raw bound of $F=1_B/\sqrt p$ on the positive side starting at its nearest face. Equivalently take the joint spectral measures of the reflected vectors at that face with scaled energy $E=-m\log R_i$ and a single scaled principal transverse momentum component $q$ along the other axis. On compact energy sets the cone gives $|q|\le E+o(1)$. Take a weak limit there against compactly supported continuous functions, losing at most mass at infinite energy. At every positive gap the tails are uniformly negligible. This gives a finite measure supported on $|q|\le E$. A positive buffer only multiplies it by a strictly positive exponential. This argument also gives cross measures by polarization or Cauchy, with variation at most the product of the raw bounds. In particular rounding any fixed physical displacement inside a positive normal gap has vanishing effect.

Use different underlying axes $i,j$, either sign. At fixed gap $t>0$ let $C(z)$ be the limiting reflected $i$ pairing of $F$ with an extra transverse displacement $z$ of the positive-side mark along $j$. It is real and even for real $z$ by reflection and interchange. On $|\Im z|<t$ it is holomorphic with modulus at most one by integrating $e^{-tE+izq}$. For $x=\Re z>W$, where $W>0$ strictly exceeds the physical cube width, the **same real pairing** instead separates the marks along $j$. Now $F$ is the late mark and the early mark is its $i$ reflection, with the $i$ displacement tangential. This gives a holomorphic continuation throughout $x>W$ using the $j$ transfer with complex normal displacement. Assign the entire real gap to $F$ and use Cauchy on the other mark of norm at most one. The imaginary normal displacement is unitary on finite energy. Thus
$$
       |C(x+iy)|\le\sqrt{A_j(B,2(x-W))}\quad(x>W).                  \tag{2}
$$
Indeed one can take the limiting width along $\omega$, then replace it by $W$ by monotonicity. Equality of the analytic formulas on their overlap follows from equality on the real interval. Evenness gives (2) with $|x|$ on the other half-plane, with the **same** $j$.

Let $D$ have lower energy $g_j$ along $j$. At every $s>0$, positivity of the underlying probability gives $A_j(B,s)\le A_j(D,s)\le e^{-bs}$ whenever $0\le b\le g_j$ is finite. On
$$
      \Omega_t=\{|\Im z|<t\}\cup\{|\Re z|>W\}
$$
use the principal root $Q(z)=\sqrt{t^2+z^2}$. Then
$$
             |C(z)e^{bQ(z)}|\le e^{b(W+\sqrt{Wt})}.                \tag{3}
$$
In fact $u=\Re Q$ satisfies
$$
 u^2=\tfrac12(t^2+x^2-y^2+|t^2+z^2|)\le t^2+x^2.
$$
So the weighted function is bounded throughout by $e^{b(t+W)}$. For $|y|\ge t$ the displayed formula decreases in $y^2$, hence $u^2\le x^2+t|x|$. All finite boundary points have $|x|\le W, |y|\ge t$. The asserted bound follows by the maximum principle. To justify infinity, multiply the modulus by $(d/|z-z_*|)^\epsilon$ for a point $z_*$ strictly inside the omitted set at distance $d>0$ from the domain. This is subharmonic, tends to zero at infinity and costs nothing on the boundary. Then let $\epsilon\downarrow0$.

With $B=D$ and $z=0$ this gives $g_i\ge b$ by the Laplace principle. Exchange axes, using a third direction for opposite signs of one axis. All $g_i$ are the same, including infinity. The argument also applies to $B$ with its own mass normalization when $r_B>0$. The essential extra estimate for moving subsets comes next.

## 3. A strict improvement in one direction propagates without losing the initial rate

Put $g=g_D<\infty$. For each $d>0$ there are $\eta>0,t_0<\infty$ depending only on $d,g,W$ such that for all $t\ge t_0$ and every family $B\subset D$,
$$
       A_j(B,t)\le e^{-(g+d)t}
       \quad\Longrightarrow\quad A_i(B,t)\le e^{-(g+\eta)t}
                           \quad\text{for all }i.                  \tag{4}
$$
The family can change at each $t$. Equality of fixed-family thresholds alone would not justify this.

First take perpendicular axes and put $f(w)=C(tw)e^{g Q(tw)}$. By (3) its log modulus is $o(t)$ from above uniformly in the domain. Center a disk of fixed small radius $a>0$ at $1/2+2a+iL$, with $a<1/40$. Throughout it $t\Re w>W+t/2$ for large $t$. By (2) the unweighted log modulus is at most $-(g+d)t/2$. Choose $a$ small and $L$ large so that on this disk
$$
             g\Re\sqrt{1+w^2}\le g/2+d/4.
$$
Indeed $\sqrt{1+w^2}=w+O(1/L)$ uniformly there. Thus $\log|f|\le-dt/4$ on the disk. Travel vertically to the real axis and then horizontally to zero. Every disk of radius $4a$ centered on this path lies inside the scaled domain for large $t$. Take finitely many steps of length at most $a$. Hadamard's three circles at radii $a,2a,4a$ propagates the log bound to the next radius-$a$ disk with half the previous saving and an $o(t)$ upper error. The number of steps is fixed before $t$ grows. This gives (4) at zero. Two such applications compare opposite directions, decreasing the saving if needed.

## 4. Prune all eight directions until stable

Fix $\delta>0$, $t$ large and $h=e^{-(g+\delta)t}$. At each cutoff start with $B_0=D$. From $B_n$ delete every record with $K_j(t)(x,B_n)<h$ for at least one $j$, assigning it to the first such $j$ in a fixed order. Iterate countably. On $B_*=\bigcap_n B_n$, continuity from above gives all eight inequalities with threshold $h$. For the union $E_j$ of the deletions assigned to $j$ one has, **at the cutoff**,
$$
              \langle1_{E_j},K_j(t)1_{E_j}\rangle
                       \le2h\pi(E_j).                             \tag{5}
$$
Charge a pair by its first deleted endpoint, breaking ties by allowing both charges. Its partner was still in the set tested at deletion. Reverse the ordered pair for the other endpoint by reversibility. No iteration count enters.

By (5) each $A_j(E_j,t)\le2h$. Apply (4) with $d=\delta/2$. For a fixed $i$, reflected Cauchy gives
$$
 \sqrt{A_i(B_*,t)}
   \ge \sqrt{A_i(D,t)}-\sum_j\sqrt{A_i(E_j,t)}
   \ge e^{-gt/2-o(t)}-8e^{-(g+\eta)t/2}.
$$
Since $A_i(B_*,t)\le r_{B_*} e^{-gt}$ by spectral support (domination by $A_i(D,s)$ at **every** $s>0$), $r_{B_*}\ge e^{-o(t)}$. Thus $M_D(t)\ge h e^{-o(t)}$. Conversely $M_D(t)\le A_i(D,t)$ by integrating over any proposed subset and enlarging both slots. Let $\delta\downarrow0$. The upper alone handles $g_D=\infty$.

## 5. Tests and limits

A sufficient new target for the rare edge is to empty the repeated deletion at threshold $e^{-ct}$ for one common $c>0$, along arbitrarily late fixed $t$ for each shell family. It suffices that the remaining fraction have strictly positive exponential decay there. The threshold $c$ must be common. The exponential saving in the fraction may depend on $D$. Indeed if $g_D<c$, use $\delta=c-g_D$ in §4, a contradiction. Conversely if the rare edge exceeds $c$, at **every** fixed $t>0$ the retained fraction $r$ after deletion at threshold $e^{-ct}$ is zero in the refinement limit, since $re^{-ct}\le A_i(B_*,t)\le re^{-g_Dt}$. Thus the supremum of successful common thresholds, including zero, is the rare edge. No statement at the endpoint is needed. One can certify a fraction bound with arbitrarily small positive slack by a finite deletion order depending on the cutoff, using only the failing direction at each removal. Indeed the finite-stage masses decrease to the final mass at each cutoff. Keep the conditional probabilities against the **current** set. A prospective mixed test uses histories with changing signed directions, which (1) allows even when a single easy direction depends on the record. The needed Wilson upper is open. The bounded sector, calibration and total interacting identification remain separate.

A stationary rare bit of mass $p\to0$ with persistence $e^{-gt}$ in all kernels gives both limits $g$. A product of such coordinates of rates $1/k$ tested separately for fixed $k$ has infimum zero, although every single fixed coordinate moves. Adding a slower invisible bit does not change any kernel of the stipulated record. If instead one of eight unrelated reversible kernels refreshes always and the others keep the bit, all give positive semidefinite matrices but the common survival vanishes in the refinement. The common axial continuation matters. [Finite checks](match130.py) test the deletion charge and controls. They certify no Wilson asymptotics.

**Reading.** [MAT50 §§3–6](mat50.md), [MC55 (6)](mass55.md) and [MS116 §§1–3](matched116.md) already treat axial analytic domains, comparison of invariant mass selections and momentum sampling. Here the saving is uniform on subsets selected anew at every late time. Compare Alexander Logunov and Eugenia Malinnikova, [§4.1, p. 11](https://arxiv.org/pdf/1711.10076#page=11), where propagation from a cube to a compact set uses a chain of three-sphere estimates for solutions of a Lipschitz elliptic equation. We start the chain in an open complex disk after removing the common exponential rate. No elliptic equation for Wilson correlations is assumed. Compare also Jacques Bros and Henri Epstein, [Property C, pp. 14–16](https://arxiv.org/pdf/hep-th/0204118#page=15), on extension along complex hyperbolae from momentum tubes. Their causal hypotheses are not used here. Targeted searches on main and open PRs for Wilson rare sector, Reeh Schlieder and Wilson hypercontractivity supplied no replacement estimate.

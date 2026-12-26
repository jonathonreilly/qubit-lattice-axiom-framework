# DS214. Dense local tests on an ordered match

26 December 2026 UTC. Working consequence of [MC214 §§1–4](match214.md), conditional on its full hypotheses, including (1). Use that same spatial-volume-first isotropic four-dimensional SU(2) Wilson phase and the same subsequence. Its transfer includes the actual Perron normalization, temporal integrations and both spatial half weights. Here $H$ acts on the matched completion, $\Omega$ is the constant, and $D$ is the algebraic span of $\Omega$ and positive-time words with strictly ordered centers. No equality to an intended larger Hilbert space is presumed.

## 1. A common domain

Let $h$ be a mark, $h^\sharp=\theta_0\bar h$ its time-reflected conjugate about the center. For $l,r>0$ and $x\in\mathbb R^3$ define on word representatives
$$
  A_{l,r}(h,x)[P]=[(\tau_{(l,x)} h)\,(\tau_{(l+r,0)}P)].
$$
The insertion is earlier than every factor of the shifted word. On the constant it gives the single insertion. No equal-time multiplication is required. The reflected Gram identity gives
$$
 \langle [Q], A_{l,r}(h,x)[P]\rangle
       =\langle A_{r,l}(h^\sharp,x)[Q],[P]\rangle.                 \tag{1}
$$
Indeed on the right the reflected insertion is $h$ at $(-r,x)$ and the reflected $Q$ has shift $(-(l+r),0)$. Translating all factors by $(l+r,0)$ gives the left side. Use additive lattice shifts before the limit, whose rounded choices give the same answer by MC214 §3. The spatial argument keeps its sign. Extend sesquilinearly. A null input pairs to zero with every word on the left by (1), so its image in $D$ is null. Thus the maps descend to a common invariant dense domain. Their adjoints extend the indicated reflected maps and are densely defined, so each map is closable. Every ordered word is obtained by successive insertions on the constant, splitting each positive time gap into $r_j+l_{j+1}$ and taking $l_1$ equal to the first time. No bound on operator norms or essential self-adjointness is claimed.

## 2. Which configurations have to see the edge?

For each ordered list of $k$ mark types let $\mathcal O_k$ be the open convex set of configurations $0<t_1<\cdots<t_k$, $x_j\in\mathbb R^3$. Choose **any** measurable subset of positive $4k$-dimensional Lebesgue measure in this set, independently for each list. The corresponding word vectors and $\Omega$ span densely. In particular all centers can be restricted to a single prescribed nonempty open future box, or to any fixed open pattern of strictly separated small boxes for each list. One can even take a countable product grid inside such a pattern with an interior accumulation point in each coordinate.

Here is a direct proof. On any real line segment inside $\mathcal O_k$, let $v(t)$ be the word vector at parameter $t$. The kernel $\langle v(t),v(s)\rangle$ is real analytic by MC214 §3, including at $s=t$, since the positive and reflected copies lie on opposite sides of zero. Near $(t_0,t_0)$ extend it to a bounded holomorphic kernel on two disks of radius $a>0$. Take distinct real nodes $t_j$ within $a/8$ of $t_0$. For any $t$ in that same interval, interpolate $v(t)$ from $n$ such nodes with real Lagrange coefficients. As in MC214 §4, the squared error applies the remainder in both variables. On circles of radius $3a/4$ each node ratio is at most $(a/4)/(5a/8)=2/5$. Thus the norm error is $\le C(2/5)^n$ independently of the node spacing. The coefficients themselves can be arbitrarily large. This is a statement after the limit.

Consequently a closed subspace containing vectors at a set of parameters with an interior accumulation point contains them on a neighborhood of that point, and then on the whole connected segment by repeating the argument at any interior endpoint. For a positive-measure set take a compact rectangular box inside $\mathcal O_k$ where its intersection still has positive measure. Fubini gives a positive-measure set of the other coordinates with positive-length first-coordinate slices. Fill those intervals, then use induction in the remaining coordinates for each fixed first coordinate. The same argument fills a box from the specified product grid by accumulation one coordinate at a time. Finally extend from the box to any configuration by a segment starting inside the box. Apply this to the closed span of the chosen words. Subtracting the vacuum component gives density in $\Omega^\perp$.

For example it suffices to prove, for a single $g>0$ and every **centered** word $v$ from these sets,
$$
       \langle v,e^{-T H}v\rangle\le \exp((-g+o_v(1))T)             \tag{2}
$$
along an unbounded sequence of waits which can depend on $v$. Positive mass in $[0,g-\eta]$ for any $\eta>0$ contradicts this by a spectral lower bound. The bounded spectral projections vanish by density. Equivalently it suffices to use one fixed interval $h>0$ and common $q<1$, testing $F_v(T+h)\le qF_v(T)$ after all prior waits, where $F_v(T)$ is the left side. This gives $g=-\log(q)/h$ by iteration. For nonzero $v$ the ratios are nondecreasing by spectral Cauchy, so even an unbounded sequence of tested waits per word suffices. All lengths and a common positive rate are necessary for this argument. There is no uniformity required of the prefactors. The time limits here follow the volume and refinement limits. This does not justify ignoring a tiny cutoff overlap or an invisible sector in a separate full cutoff test. No estimate (2) is proved for the interacting theory.

## 3. The cost of a joined walk

The subexponential normalization in MC214 (6) need not be beaten by the straight-connector error in [MX213x (1)](matching213x.md). Here is an alternative on the logarithmic tuning. Represent the marks by normalized traces of based covariant matrices $A_j$ as in MX213x. Assume for fixed length $k$ that $\|\prod_j\|A_j\|_{\rm op}\|_{2,\mathrm{raw}}\le\exp(o(m))$, uniformly on each compact separated configuration box. For the scalar in MC214 §5 use the 24 based plaquette matrices with the same scalar subtractions. Its matrix norm is at most $2\beta/\sqrt{C_\beta(2m)}$, which suffices at $\beta\asymp\log m$.

Inside each time gap of length $\ge\delta m$ between centers reserve an empty interval of $\ell=\lfloor\delta m/4\rfloor$ time bonds strictly away from all insertions for large $m$. Use $J$ parallel temporal columns of length $\ell$, where $J$ is the least odd integer at least $\beta$. Separate consecutive columns by two spatial links along one axis. Traverse them alternately up and down, connecting successive tips by the two spatial links. Enter the first bottom and leave the last top from outside the reserved interval. Join to the bases using no selected column links. This connector remains in the future and is retraced on the return exactly as in MX213x. The $O(\beta)$ extra width is $o(m)$, and the number of outward steps per connector is $O(m\beta)$ on compact boxes. Volume first avoids wrap-around.

Every selected temporal link appears once outward. No two selected links share a plaquette, including between gaps and across the time reflection. Condition away from all selected links in the two copies before any gauge fixing. Their one-link laws are independent under the ordinary conditional Wilson specification. Reversing orientation transposes the adjoint rotation, so the same one-link contraction as MX213x §1 applies to all $J\ell$ factors interspersed with fixed rotations. The trace projection commutes with all these rotations. Thus for the decorated retraced walk $L$ and product $P$ of MX213x,
$$
      \|[L-P]\|\le(k-1)\exp[-J\ell/(6e\beta)+o(m)]
                       \le (k-1)\exp[-c_\delta m+o(m)] .          \tag{3}
$$
For instance use $c_\delta=\delta/(30e)$ eventually. The bound also holds centered. The true exterior law and the reflected square are required. This permits testing MC214 (1) on the joined walks under the stated matrix assumption. It does not control an unreflected difference. In a matched return each fixed further wait costs no increase in this norm error by contraction. One must not divide this absolute error by an arbitrarily small late return.

**Decision.** On an admitted match one open region per ordered list suffices for a common physical decay test, even if the selected configurations omit all coincident spatial positions. Continue the test at every length, retain the separate calibration and totality obligations, and use the longer connector only when the raw cost would defeat a straight one. [Finite diagnostics](dense214.py) exercise the orientation, interpolation and column separation.

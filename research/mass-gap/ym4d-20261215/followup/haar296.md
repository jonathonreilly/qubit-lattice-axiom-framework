# HA296. Simultaneous suppression of transported color, including adjoint winding loops

30 December 2026 UTC. Working Wilson argument on [TW295 §§1–4](wind295.md), including [ST227 (2)](tilt227.md), and [MT295](mobile295.md). [Exact finite controls](haar296.py). Same-family exploration only.

## 1. A common cut average

Use TW295's stationary ordinary isotropic four-dimensional SU(2) Wilson row, probability Haar, both spatial halves, integrated time links, actual Perron normalization and vacuum conjugation. Time goes to infinity first at each fixed spatial side and coupling. Keep the time links in conditional laws. Use TW295's blocks, minimizing comb, internal transports $G_v$, widths $a,b$, $N=ab$, $d=\max(a,b)$ and length $t$. For $q\in{\rm SU}(2)$ define $S_q$ on a row by replacing every **outgoing** longitudinal link at the terminal section by
$$
             x_{vw}\ \longmapsto\ G_v^{-1}q^{-1}G_v x_{vw}.                \tag{1}
$$
Use the inverse for reversed traversal. All other links stay fixed. Use **one** $q$ on the entire cut. On gauge-invariant readings $F$ ignoring all lateral exits of this block, impose
$$
                  \mathcal H F(x)=\int F(S_q x)\,dq=0                       \tag{2}
$$
for almost every row, with probability Haar $dq$. This mean uses neither the conditional Wilson density nor independent rotations on the links. At fixed cutoff and side the row law has a positive continuous density on a compact space, so Haar null sets suffice. For measurable readings take vertex-gauge averages of support-restricted representatives. This preserves their support since the gauge acts link by link.

In [MT295 (1)](mobile295.md) allow each required block of each test to satisfy either (2) with this support condition or the original oddness under its fixed TW295 internal rotation. With absolute constants enlarged, the **same bound** holds on their joint closed linear span, with no cost per spin, representation coefficient or summand. In particular for $\beta\asymp\log m$, $8\mid s$, $s\ge c_0 m$, $Nd=o(\sqrt\beta)$, $t=\lceil\sqrt\beta/d\rceil$, the simultaneous family of MT295 §2 has one-step norm $\le C\exp[-s^{1-o(1)}]$ with these new choices. Any normalized late output with squared survival at least $1/2$ has projection norm at most $\sqrt2$ times that bound, by self-adjointness moving one step. This is an estimate for the original transfer on this subspace.

## 2. The frame when a path uses the tree

For $z$ imaginary with $|z|\le\pi$, use the internal transformation $T_z$ of TW295 with section rotations $d_l(z)=\exp(l z/t)$. Choose a measurable shortest log for $q$, taking the old fixed imaginary direction at $-1$, and write $T(q)=T_{\log q}$. Each map preserves internal product Haar. In the chosen tree coordinates it sends $G_v$ to $d_l(z)^{-1}G_v$ and leaves all $H_e$ fixed. The minimizing choice and tie rule are unchanged by every internal gauge, as in TW295. The interpolated maps need not form a representation.

Undo the internal gauge through a full vertex gauge on the row. The initial section contributes identity. Only lateral exits and (1) can change outside. Consequently $F(T(q)x)=F(S_qx)$ under the support condition. In particular a fixed path crossing the outgoing cut exactly once and avoiding lateral exits has, in a closed trace, just one factor of the form $G_v^{-1}q^{\pm1}G_v$ between factors evaluated at the **original** $x$. Internal detours may follow the tree or leave it. The transporter can depend on all the internal links. At fixed $x$ it is fixed before the Haar integral. A nontrivial irreducible representation of that path averages to zero since the integral of its representation matrix projects onto the invariant vectors. This covers the adjoint and all positive integer spins despite their trivial center character. Multipliers unchanged by (1) are allowed if the full test is gauge invariant and ignores the lateral exits. A selection of the path depending on the changed links needs its own verification of (2).

For a general test obeying the support condition, $\mathcal H F$ is gauge invariant by conjugating the common $q$ at the root. It ignores the same exits. Since (1) leaves the tree unchanged, $\mathcal H^2=\mathcal H$, so $F-\mathcal H F$ is a valid single-block test. More explicitly, the transported frame after $T(q)$ at the terminal section is $q^{-1}G_v$. Undoing its gauge after applying $S_p$ gives
$$
              F(S_p T(q)x)=F(S_{qp}x).
$$
Indeed the new left factor becomes $G_v^{-1}q^{-1}(q p^{-1}q^{-1})G_v$. Thus the singlet term stays fixed under $T(q)$ even with these field-dependent transports. For multiple crossings it is the common tensor singlet that must be removed. For instance $(\operatorname{Tr}U)^2=1+\chi_{\rm adj}(U)$ keeps a constant one on a singly crossing loop. Separate rotations of its factors would discard it.

## 3. One conditional submeasure for the whole span

Fix the exterior and write $w(x)\,dx$ for the true conditional probability on internal links against product Haar. Put $A_-=T(-1)$, $R_{z,e}=A_-^e T_z$ for $e=0,1$, and
$$
       b_*(x)=\min_{|z|\le\pi,\,e=0,1}w(R_{z,e}x),\qquad
       \sigma=\frac12\sum_{e=0,1}\int (R_{\log q,e})_*(b_*\,dx)\,dq .
$$
The minimum is measurable by continuity in $z$ at fixed input and the finite measurable tree choice. On an old odd reading the two summands cancel pointwise before integration. On a reading of (2), $R_{\log q,e}$ has terminal rotation $q(-1)^e$ in the original frame, so each summand integrates it to zero by Haar invariance. These statements apply for almost every fixed value of the other links by Fubini and Haar preservation.

For every map $R$ used above, $b_*(R^{-1}y)\le w(y)$. Conversely, for every $R'$ also included in the minimum, $R'R^{-1}$ has section rotations in the original frames given by a product of at most four such rotations or inverses. Their neighboring chord changes are bounded by $4\pi/t$ by telescoping. The tree and its $H_e$ never change. Thus TW295 (3) applies with an enlarged constant, and the geodesic and score comparison in (4) starts at $y$ itself. On good $y$ it gives $w(R'R^{-1}y)\ge\delta w(y)$ uniformly, with $\delta=\exp[-C(\beta N/t+Nd^2t)]$. Taking the minimum then averaging proves
$$
       \delta\,1_{\rm good}(y)\, w(y)\ \le\ d\sigma/dy\ \le\ w(y).        \tag{3}
$$
No group law on the interpolations, or assumption that goodness is preserved, enters.

Choose the separated subcollection of MT295 §1 before observing a field. Expand each conditional block law into $\sigma$ and its positive residual. Any product term with a $\sigma$ block on every retained list annihilates the combined reading against a previous-row test. For each summand integrate one such block first, with every other link held fixed. Even when its outgoing cut meets the internal links of a neighboring block, (1) is only a way to **evaluate** a single gauge-invariant function. Every map used in the product measure changes only its own internal links. All factors have densities and no selected blocks share an incident face. Thus no simultaneous commutation of external cut projections, or independence of their transporters, is required. The hypotheses must hold separately for the final test at every required block.

On the remaining terms take absolute values after combining, as in MT295. On at least $L/2$ good blocks per retained list the missed-list probability is at most $H(1-\delta)^{L/2}$ for $H$ lists of retained size $L$. The original spatial action and score tails of TW295 §3 cost $C H e^{-c L Nt}$ in transfer norm. This proves the asserted estimate by duality and closure.

## 4. Checks and limits

The finite checks use the eight quaternion units acting on a 48-element group. They verify an adjoint average, a repeated-character singlet, a tree and a chord path, the order of two noncommuting rotations, and the conditional density comparison on two coordinates. Omitting the transporters changes a singlet. Directly averaging the original density can exceed it. These are algebra checks only.

Compared [CT230 §§1–2](charge230.md) on charged matrix products and [LP292 §3](paths292.md) on private edges. Here the cut is common, arbitrary internal detours are allowed and one conditional submeasure handles the combined input norm. A targeted main and open PR search for Wilson adjoint winding heat Haar singlet and SU(2) block rotations minoration returned no matches. A targeted literature search for adjoint Wilson loop weak coupling bounds supplied no estimate used here.

**Decision.** Keep the common singlet as a possible slow component, including tests with two or more crossings. The independent neutral massless or static factors of TW295 still pass this test unchanged. Seek the ordinary [GA30.5](activation30.md#limits-and-discrimination) heat upper or [PP295 (6)](pairs295.md) return on the remaining directions. No all-state loss, matching, vacuum simplicity or positive physical edge follows.

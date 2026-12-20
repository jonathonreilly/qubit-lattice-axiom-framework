# SA114. A superlinear heat allowance on the moving volume-first Wilson law

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same-family argument from [round 113](sources113-slow.md) at 26cf3066d. Independent verification open. No empirical input or framework premise.

## 1. Changing the allowed exponent on the actual calibration cube

Take isotropic pure Wilson SU(2) in four dimensions, probability Haar, action per plaquette $\beta(1-\operatorname{ReTr}U_p/2)$. Use the **separate** moving crossing [RC113 (1)–(2)](robust113.md) with its stated finite inputs. First, at each such fixed coupling, take **any** volume-first translation-ergodic phase with the Wilson DLR law and all axial and diagonal reflection properties of [MA54 §§1–4](match54.md). Use its positive axial contraction $R_\mu$ with $R_\mu[1]=[1]$, $H=-m\log R_\mu$. Independently use the **same coupling and side as the crossing** for the thermal test, dyadic inverse spacing $m$, $s=m^{12}$, $S=s/m=m^{11}$. On this spatial torus use the full transfer $T_s$ including temporal link integration and both spatial half weights. Write
$$
 G_B=\log\operatorname{Tr}(T_s/\|T_s\|)^B,\qquad
 B=2u,\quad B/m\sim C\log S,\quad 0<C<\infty.
$$

Suppose along some refining sequence
$$
        G_B=o(mS/\log S),\qquad G_B\le S^{\gamma+o(1)},\qquad
                 0\le\gamma\le12/11 .                              \tag{1}
$$
The first bound alone gives $\gamma=12/11$. With [PE55 (1),(6)](period55.md) and [MA63 (1)–(2)](match63.md), the volume-first completion in [MP112 §4](match112.md) restricted to uniformly bounded buffered local families has a simple vacuum, a nonempty complement and physical edge at least $(3-\gamma)/C$. Uniformly integrable raw squares are included by clipping. The first bound gives $21/(11C)$ even when a **linear** upper would be false. This statement uses no late heat bound. It is about the selected phases, with no assertion that they agree. It does not give the unselected diagonal matching of [CR113 §5](critic113.md). The early upper (1) remains unproved.

Here is the finite lower behind (1). At any positive coupling in such a phase, take real $|F|\le1/2$ with bounded physical widths, gauge invariant, supported at times in $[b,W-b]$ in physical units for fixed $b>0$, positive integer $W$. Fix $0\le\chi\le1$ smooth compactly supported in $(0,E)$. Uniformly for $4\le B\le C_0 m\log S$ even, at sufficiently large sizes,
$$
 \langle[F],\chi(H)[F]\rangle\ge\sigma>0
 \quad\Longrightarrow\quad
 G_B\ge c_\sigma\min\left\{\frac{m S}{\log S},
                   \frac{S^3 e^{-EB/m}}{(\log S)^3}\right\}.         \tag{2}
$$
Constants may depend on the fixed widths, buffer, filter and $C_0$. This improves the first term of [LM113 (1)](motion113.md) on the RC113 running at a logarithmic period, with a logarithmic loss in the second. For the RC113 reading use any $E$ with $e^{-17E/4}<\delta$. Indeed in the phase the two-delay difference is at least $\delta-o(1)$ by RC113. Below $\eta$ its contribution is at most $4\eta$ and above $E'<E$ at most $e^{-17E'/4}$ by retracting the $1/8$ buffer. Choose $E'$ sufficiently close to $E$, then $\eta$ small. Use a filter equal to one on $[\eta,E']$ and divide the reading by two. Thus $CE<21/11$ actually **forbids** (1) there. Motion on the original periodic crossing alone does not justify this application.

## 2. Keep the analytic argument inside a rectangle

Put $D=\kappa\log S$ rounded to lattice spacing and $L=\lfloor S/(64D)\rfloor$. Take a spatial grid of pitch $D$ in the volume-first law, with $L$ positions along each of $x,y,z$. The constant $\kappa$ is sufficiently large for PE55 §3 and for the two-axis information cuts below. At fixed $y$ partition the $z$ positions into consecutive groups of $K=\lfloor c_0 m\rfloor$, discarding an incomplete final group. A rectangle uses one such group and **all** the $x$ positions. There are $R=L\lfloor L/K\rfloor$ rectangles and $n=RLK\asymp L^3$ sites. Order by $y$, then group, then $x$, then $z$.

Draw independent private signs given the field with means $F_i$, the translated readings. Write $p_i$ for the conditional mean of sign $i$ given all its predecessors, $l_i$ given just its predecessors in its own rectangle. Use $P_i,L_i$ respectively for their averages over coins at fixed field. Then
$$
                \sup_i |\langle [L_i],\chi(H)[F_i]\rangle|=o(1).     \tag{3}
$$
This holds for any bounded predictor of the earlier signs in the rectangle. To verify the size dependence, apply [PE55 §3](period55.md) only inside this rectangle. The signs at smaller $x$ may form an arbitrary joint function. The expansion in products of signs involves **only** the at most $K$ earlier signs at the current $x$. Each coefficient is bounded by one by averaging against the corresponding product under uniform signs. After averaging over the actual private coins this is a sum of at most $2^K$ products for the reflection argument, with no independence assumption on the field.

For clarity the estimates used from PE55 are as follows. Translate the current center to zero. For a single product the three diagonal cuts in $t+x,t+y,t+z$ at $-D/8,-D/4,-D/2$ work also with the middle group empty. Only the current mark remains near time zero after the cuts. On the real shift mesh $|t|\le d=2^{-96}D$, annihilating the first $k$ Taylor terms at coefficient cost one therefore costs at most $[2(16d/D)^k]^{1/8}$. The degree $\lfloor md/10\rfloor$ polynomial obtained there, summed over products, has log bound $C_1(1+K)$ on the disk of radius $2d$ and mesh error at most $\exp(C_1(1+K)-c_1md)$. In each of the two time orders interpolate in the corresponding half-plane, first on $[r,3r]$, $r=d/32$, using nodes in $[1.9r,2.1r]$. The vertical through $2r$ to heights $r/2$ retains an error $\exp(C_2(1+K)-c_2mr)$. The harmonic barrier to the axis of that time order retains a fraction at least $c_b/r$ of the negative exponent up to heights $r/4$, since the buffer permits continuation to real part $-b/4$. Thus on the verticals at $0,-2W$ the error is at most
$$
                       \exp(C_3(1+K)-c_3 m).
$$
All $c_j>0$ here are independent of grid cardinality. Choose $c_0>0$ so small that $2C_3 c_0<c_3$. Between these verticals the horizontal edges contribute $O((1+K)e^{-c_W r})$ to the log bound up to height $r/8$, which tends to zero for large fixed $\kappa$. Thus the polynomial is uniformly bounded there. Shift the integral with the inverse Fourier kernel of $\chi$ from one vertical to the other as in PE55. Horizontal tails vanish by rapid decay. The reversed time integral tests $\chi(-H)=0$, giving (3). In particular PE55's restriction on the square of the **full** grid side was used only for the number of terms and these errors. Extending the expansion to all earlier signs of the full plane would lose (3).

## 3. Pay for the other rectangles once

Use [AR60 §1](array60.md) and PE55 (6). The relative entropy of the full sign law to the product of its rectangle marginals is at most $29(L+R)G_B$. First split into $y$ planes, then in each plane marginal split into consecutive $z$ groups. Each current slab and the earlier slabs have a gap at least $u$ in the relevant axis and fit into the PE55 comparison, enlarging a record by empty padding when necessary. Here the sign arrays lie in a box of side at most $s/16$ for large sizes, and $mD$ exceeds $u$ plus every fixed physical width in lattice units. The reflected comparison can include both record shapes and private coins and then project. The entropy chain against the product of rectangle marginals and binary Pinsker give
$$
 \frac1n\sum_i\|P_i-L_i\|_{\rm raw}^2
     \le\frac1n\sum_i E(p_i-l_i)^2\le \frac{116G_B}{LK}.             \tag{4}
$$
This step uses the marginal law of each plane at the second split, without conditioning the Wilson action on the other planes. Within the chain the predictor $p_i$ keeps the full actual history.

Put $D_i=F_i-P_i$. Its raw second norm is at most one by conditional projection and averaging the coins. The same information estimate in **time**, applied to the whole sign array and the opposite array of real readings across gap $u$, gives as in AR60
$$
        \sum_i\langle[D_i],R_\mu^u[D_i]\rangle
                         \le \sqrt{58nG_B}.                        \tag{5}
$$
Indeed the opposite array determines the reflected $D_i$ after coin averaging. Subtract $p_i$ from the current sign, condition on both the earlier signs and the opposite record, and use binary Pinsker followed by Cauchy over sites. This costs the mutual information of the full array once. The real opposite record is allowed by finite partitions and passage to their supremum.

Under (2)'s signal hypothesis, (3), (4) and Cauchy give average $\langle [D_i],\chi(H)[F_i]\rangle\ge\sigma/2$ eventually unless $G_B\ge c_\sigma LK$. In the former case the average $\langle[D_i],\chi(H)[D_i]\rangle$ is at least $\sigma^2/4$ by Cauchy. But $R_\mu^u\ge e^{-uE/m}\chi(H)$, so (5) gives $G_B\ge c_\sigma n e^{-EB/m}$. This proves (2).

If $CE<3-\gamma$, (1) contradicts (2) for any fixed positive $\sigma$. Compact filters pass to the matched completion by polynomial approximation in $e^{-H}$ as in MP112 §4, taking the common limit of fixed-delay Grams before any arbitrarily long wait. Use a subsequence for countably many generators or a common free ultralimit for all the indicated families. MA63 (2) makes the limiting centered returns of each fixed-width word $O_F((1+T)^{-2})$ at physical delay $T$, excluding zero weight. Density, polarization and the spectral theorem give the uniform norm factor at most $e^{-(3-\gamma)t/C}$ on the vacuum complement for every additional physical interval $t>0$, including after normalizing any nonzero survivor of any earlier wait. The RC113 difference supplies a nonzero positive-energy vector. No fixed lower bound on disappearing cutoff states follows.

## 4. Adverse tests and choice

At $S=m^{11}$, $G_B\asymp S^{23/22}$ passes (1) and fails the sublinear line test. A massive Bose control with mass $\mu$ strictly between $21/(11C)$ and $2/C$ realizes this separation in powers for suitable $\mu$: its zero-mode-inclusive log heat has exponent $3-C\mu$, by the upper of [AR60 §3](array60.md) and retaining $|p|\le1/\log S$ for a lower. A massless Bose field without its zero oscillator fails (1) by the cube in [GA30](activation30.md). An independent two-state bit of energy $S^{-2}$ adds at most $\log 2$ and passes the scalar budget, but a surviving centered bit violates the MA63 bound. This is why the phase hypotheses cannot simply be dropped. There is no proof here of (1), uniqueness before selection, interacting continuum identification or group generality.

**Decision.** For the selected RC113 construction test (1) first, including via the history estimates. For the unselected construction keep EP113 and the late test. To increase the rectangle size further one must beat the $e^{C_3 K-c_3m}$ error after continuing to the two verticals, or control the actual inter-rectangle entropies in (4). The subcubic result of [CR62](critic62.md) at fixed coupling uses an exterior approximation with a separate size requirement on refinement. The present proof uses neither its exterior input nor a new assertion of real-time locality. Prior comparisons were PX51, PE55, AR60, CR62, MA63, MP112, RC113, EP113 and LM113. Main search for Wilson prefix heat transfer gave no code hit. Open Wilson mass-gap PRs included #10133 and #10114. A search on reflection positivity, spacelike continuation and lattice transfer supplied no external estimate used here. [Finite checks](rectangles114.py) · [output](RECTANGLES114.txt). Same-family only.

# WH129. A heat test on the entire raw completion without a separate escape premise

21 December 2026. Working implication on the supplied four-dimensional isotropic Wilson SU(2) action with probability Haar and plaquette cost $\beta_m(1-\operatorname{ReTr}U_p/2)$. Use [MP112 §§1,4](match112.md)'s volume-first phases with the same coupling on each auxiliary torus. Retain [MA63](match63.md)'s reflection, ergodicity and spectral inputs, [PE55](period55.md), [TL124 §1](lifts124.md), [TT62 §§3–4](tensor62.md), [OC128 §§2–4](octaves128.md) and [PI129](pins129.md) on their stated premises. No empirical input or independent verification. The heat upper here is open.

## 1. The alternative

Choose even spatial side $s$ divisible by 64, $S=s/m\to\infty$, now allowing
$$
 W_m=o(\log S),                                                     \tag{1}
$$
with $W_m$ from PI129 (2). For instance $\log S\sim m^{32/9}\log^2(2m)$ works uniformly. Take the symmetric transfer $R$ with both spatial half-weights and temporal integrations divided by its actual Perron value, and the average $P_0$ over all eight flat center signs. Set
$$
       g_j=\log\operatorname{Tr}P_0R^{2j},\qquad
       2d\sim Cm\log S,\qquad C>0.
$$
At one common refinement assume, for some $0\le\delta<3$, $\epsilon>0$,
$$
 \boxed{\quad g_d\le S^{\delta+o(1)},\qquad
         g_u=o(s),\qquad (u/m)^2 g_d\le S^{3-\epsilon}
                            \quad(d\le u\le s/4).\quad}             \tag{2}
$$
Here one choice of integer $u=u_m$ suffices. Then on the **full** buffered local completion of bounded raw second norms the centered physical edge is at least $(3-\delta)/C$. In particular
$$
                   g_d=o(s)\quad\Longrightarrow\quad
                         H_{\rm centered}\ge 2/C                   \tag{3}
$$
since $m=S^{o(1)}$ by (1), and one can use $u=d$, $\delta=1$. This uses no separate estimate on almost absorbing levels. The cost is a much larger auxiliary side than in OC128. It allows the endpoint exponent one in place of a strict power below one in [AR60](array60.md) for the full raw space, and a smaller required size in (1).

The finite torus supplies only the comparison prices. Only fixed-window Gram limits enter the answer. For any vector in the centered limit and any prior physical wait, the surviving norm falls by at least the fraction $1-e^{-t(3-\delta)/C}$ over a further fixed time $t>0$. One does not normalize cutoff-dependent outputs whose norms disappear. Vacuum simplicity on this completion and the nonzero motion witness retain the inputs of MA63 and MP112. No total identification as interacting continuum Yang–Mills follows.

## 2. Uniform first test on indicators

Fix a physical support and clearance bound as in PI129 (3), with a strictly positive lower bound on the clearance. All constants below may depend on that fixed box. For an event $A$ of mass $a>0$ there put $F=1_A/\sqrt a$. When $a<e^{-K W_m}$, with $K$ sufficiently large for the box, PI129 makes the reflected norm of $F$ tend uniformly to zero. Centering can only decrease it. Otherwise the mark has a single nonzero height $J=a^{-1/2}\le e^{K W_m/2}=S^{o(1)}$. We prove that for each $0<E<(3-\delta)/C$,
$$
      \sup_A\|1_{[0,E]}(-m\log R_\mu)[F-E_\mu F]\|=o(1),          \tag{4}
$$
where $R_\mu$ is the actual phase transfer. Use the sign label of OC128, here just the binary indicator. Opposite marks use the true reflected array.

We detail the change of sizes in OC128. Choose
$$
   0<\zeta<\min\{1/4,\epsilon,(3-\delta-CE)/3\},\quad
   D=\lceil S^\zeta\rceil,\quad v=mD,\quad w=1+g_u .
$$
The phase information cost between a preceding array and the next copy at separation $j$ and width at most $j$ is at most $B_j=g_j+3j d_s$ by TL124 (1). Its extension is on an arbitrary even side. By PE55 (1), $s d_s\le14(\log 8+g_{s/4})=O(w)$, where the untwisted integral is one of the eight nonnegative terms in the projected trace. Hence for $d\le j\le s/4$,
$$
                   B_j\le C_1 w+1_{j<u}g_d ,
       \qquad B_d\le g_d+O((d/s)(1+g_d))\le S^{\delta+o(1)} .
$$
Put $K_1=\min(\log S,\sqrt{s/w})$, $L=\lfloor c v/\log(2J)\rfloor$ with $c>0$ sufficiently small, $N=\lfloor s/(64v)\rfloor$. Take the first dyadic multiplier $k$ with $P=kd\ge v$, $r=\lfloor s/(64P)\rfloor$ satisfying $r^2\le L J^2/K_1$. Since $m=S^{o(1)}$, $L=S^{\zeta+o(1)}$, one has $r=S^{\zeta/2+o(1)}\to\infty$, $P=o(s)$ and
$$
 Nr^2\asymp\frac{c sJ^2}{K_1\log(2J)},\qquad n=N(kr)^2=S^{3-\zeta+o(1)} .
$$
In fact the count at the first pitch reaching $v$ is of order $S^{1-\zeta}$ before squaring and exceeds the threshold. Each doubling thereafter loses at most a factor of two and a rounding unit.

Order the same $(N,kr,kr)$ array at pitches $(4v,4d,4d)$ and split by the two transverse residues modulo $k$. For the dense and own-class past predictors $q_i,l_i$ of the binary label, [OC128 (4)](octaves128.md)'s entropy argument now gives
$$
 \frac1n\sum_i E\operatorname{kl}(q_i\Vert l_i)
   \le \frac{C_2}{N}\left(\frac w{r^2}
                            +g_d\frac{u^2}{s^2}\right).            \tag{5}
$$
Indeed at step $j=d,2d,\ldots,P/2$ use $H_{2j}=krd/(2j)\asymp s/j$. The three insertions cost at most $3 B_j/(NH_{2j}^2)$ per sign and deletions only help. Sum the geometric squares over all $j$ for $w$, and only $j<u$ for $g_d$. There is no independence of the classes or choice of different past histories across comparisons.

The class prediction calculation OC128 (5)–(7) still applies. In particular the overflow of active sites costs at most
$$
  C L^{-1}\{r^2/J^2+(m/P)^2\log(2r)\}=o(1)
$$
with the current activity included. The number of retained same-plane words has log $O(c v)$ and $\log J=o(v)$. Thus the three cuts in TT62 have the required mesh margin, the final chronological bound after stopping at radii in $[\sqrt D,2\sqrt D)$ is $O(D^{-1/2})$ by MA63, and $(1+mD+\log S)e^{-c'\sqrt D}=o(1)$ controls the horizontal error. The large class-forecast contribution there still vanishes since every fixed power of $J$ is $S^{o(1)}$. On the remaining levels use the entropy curvature $c_\zeta\log(2J)$ of OC128 §4. Thus the dense mean-square prediction cost for the centered normalized mark is bounded by
$$
  o(1)+ C_3\frac{J^2}{N\log(2J)}
          \left(\frac w{r^2}+g_d\frac{u^2}{s^2}\right)
 \le o(1)+ C_4 K_1 w/s+ S^{\zeta-\epsilon+o(1)}=o(1).
$$
The last fourth-power term in OC128 (8) is $2J^2 e^{2dE/m}B_d/n\le S^{\delta+CE-3+\zeta+o(1)}=o(1)$. This proves (4) uniformly. It does not require a rounding comparison for an adjoint wall at this enlarged side.

## 3. Centered levels avoid a growing range count

At any fixed physical delay $t>0$ let $z$ be the supremum of the centered indicator returns divided by their **uncentered** mass, for this box at this cutoff. By (4), $\limsup z\le e^{-Et}$. For two events of masses $p,q$ the absolute centered pairing is at most
$$
                      \min(p,q,z\sqrt{pq}).
$$
Indeed both the joint mass and $pq$ belong to $[0,\min(p,q)]$, and reflection Cauchy gives the third bound. For a nonnegative mark $f$ with $L(x)=\mu(f>x)$ integrate the pairing on $y<x$. On $y<zx$ integrate $L(x)$, and on $zx<y<x$ substitute $y=rx$ and use
$$
 \int_0^\infty x\sqrt{L(x)L(rx)}\,dx\le \|f\|_2^2/(2r).
$$
Including the other triangle gives a centered return at most $z(1-\log z)\|f\|_2^2$, continuously zero at $z=0$. Truncate first and pass in raw norm if needed. For a real signed mark apply reflected Cauchy to the centered positive and negative parts, losing at most a factor two. This is the centered version of [RS117 §2](surfaces117.md). In particular it avoids carrying over an $O(\log m)$ count of amplitude ranges to exponentially large sides.

After fixed-window refinement a real centered generator of unit raw bound therefore has return at most $2(1+Et)e^{-Et}$. Send $t$ to infinity in that order. The spectral theorem excludes all weight below $E$. Take $E$ up to the threshold and use real and imaginary parts and closure. This proves (2)–(3)'s implications.

## 4. Decision and controls

For (3) use [LP129 (6)](lifts129.md) at $2p=2d$ with $d$ even, on the **complete** rows. That exact integral applies at any side. One sufficient target is a joint four-row information density $\le b$ on a set of probability at least $e^{-u'}$ with $b+2u'=o(s)$. No extrapolation of polynomial-side cell errors or tube erasures is needed. Independently trying the event by direct sampling can cost $e^{u'}$ ideal circles in mean at the stated lower threshold, and assessing it requires the marginalized kernels. A normalized product of $S^3$ binary modes of fixed energy $g>2/C$ has $g_d\le S^{3-Cg+o(1)}=o(s)$. A zero-deleted free massless Bose gas violates every early strict power below three by [GA30](activation30.md). A single added collapsing binary mode costs at most $\log2$ and passes the price. It would still need to meet the local and spatial hypotheses used above, including PI129 on every rare support. The example alone cannot disprove (3).

This alternative trades scale for the removal of the rare-sector premise. On the polynomial side retain the one-sided conditional variance of [PM129](match129.md). A bound on one side does not imply the other by this proof. [Finite checks](whole129.py) test the centered tail inequality and both exponent budgets. Neither establishes the required Wilson heat upper.

**A necessary size of the constant on the calibrated Wilson sequence.** Let $\Delta>0$ be the MP112 §4 lower on the moving vector's return difference at times four and eight, and $M$ a common finite upper on its raw norm. Use the same calibration at every cutoff. If $M^2 e^{-8/C}<\Delta$, then
$$
                    \liminf_m g_d/s>0 .
$$
Otherwise take a subsequence with $g_d/s\to0$, and refine it in common. By (3) the difference on the centered vector is bounded by $M^2 e^{-8/C}$ by the spectral theorem, a contradiction. The constant component contributes zero. This uses the motion lower on every such refinement, not an identification from a finite spectrum. In particular at these $C$ the exact LP129 (6) event with $b=o(s)$ has probability at most $e^{-c s}$ for some $c>0$. This is a restriction on where to seek the upper, with no converse for larger $C$.

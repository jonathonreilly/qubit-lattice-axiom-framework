# VT226. Motion of a Wilson vacuum label forces many low scalar levels

27 December 2026 UTC. Same-family working argument for the ordinary isotropic four-dimensional pure SU(2) Wilson theory with probability Haar and action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$. Use stationary infinite time on periodic spatial cubes at fixed $0<\beta<\infty$, then a locally convergent subsequence of sides $s\to\infty$. Put $V=s^3$. All energies below, except where explicitly converted, are in lattice units. The estimate uses [VL220x §1](lag220x.md) and has a finite comparison [test](tower226.py). Independent verification is open.

## 1. A finite inequality

Write $P$ for the stationary reversible row transition, unitarily equivalent on physical functions to the positive Wilson transfer with both half weights and integrated temporal links divided by its true Perron value. Write $Y_j$ for the row at time $j$. Use the invariant sector $\mathcal S$ of spatial translations. One can also impose the 48 signed permutations of the spatial axes, and optionally trivial spatial center character, throughout, using the corresponding invariant coordinates. Denote by $1=\lambda_1\ge\lambda_2\ge\cdots$ the ratios in this sector, with multiplicity. Put
$$
 r=r_s(E)=\operatorname{rank}_{\mathcal S}\mathbf1_{[0,E]}(-\log P),
 \qquad 0<E\le1,\qquad L=L_s(E)=\sqrt{VE}/r.
$$
The vacuum counts once. The rank is finite by compactness. A zero ratio has infinite energy.

Let $H$ be any fixed real, gauge-invariant, even time-bond mark of [SA219p (5)](skew219p.md), rescaled to $|H|\le1$. For the scalar sector take the average under spatial signed permutations. Use
$$
 Z_j=V^{-1}\sum_x U_x U_0^j H,\qquad X_j=f_s(Y_j)=E[Z_j\mid Y_j]
$$
with $x$ spatial and $U_0$ the time shift. A center seam can be moved off a contractible local support by vertex rotations for large $s$. The row law and the transition are equivariant, so $X_j$ is invariant under the chosen symmetries and every function of it belongs to $\mathcal S$. The following bound holds for all sufficiently large $s$, all the indicated $E$, $0<d\le2$ and integer $B\ge1$.
$$
 \boxed{\displaystyle
 \Pr\!\left(\max_{|j|\le B}|X_j-X_0|>d\right)
 \le {C_H B\over V d^2}\exp\{-c_H dL\}.}                     \tag{1}
$$
Here and below $c_H,C_H$ may depend on the cutoff and fixed mark. There is no assumption on $\lambda_2$, the limiting phase distribution or the positive local edge. The bound holds after any deterministic shift of the starting time by stationarity. It is a statement about the stationary law. It does not give a worst-initial-row estimate.

In particular, if for fixed $K,p,d>0$ the left side at some $B\le KV$ is at least $p$, then on every such large side **simultaneously at every threshold**
$$
 r_s(E)\ge a\sqrt{VE}\quad (0<E\le1),\qquad
 -\log\lambda_j\le a^{-2}j^2/V\quad (1\le j\le a\sqrt V)             \tag{2}
$$
for $a>0$ depending on $K,p,d,H$. Indeed (1) bounds $dL$ by a constant, and then one takes $E=j^2/(a^2 V)$. Thus if $b_s\ge1$ is integral and $b_s=o(V)$, the sector heat at $b_s$ is at least $e^{-1}a\sqrt{V/b_s}$ on these sides by taking $E=1/b_s$. This bounds the heat itself from below.

## 2. Killing at the edges of intervals of values

The proof works for any stationary reversible chain with $0\le P\le I$, the given rank on a reducing subspace of functions invariant under a symmetry group, and an invariant coordinate $X_j=f_s(Y_j)$ satisfying for integers $T\ge1$ and $a>0$
$$
 \Pr\!\left(\max_{0\le j\le T}|X_j-X_0|\ge a\right)
       \le C_H\exp(-c_H Va^2/T).                                    \tag{3}
$$
Use [VL220x (1)–(2)](lag220x.md), enlarging the prefactor for small $a$. For Wilson the normal skew difference of two successive even marks inserts an anti-selfadjoint operator between full transfers. Coloring disjoint supports and trace Hölder give the quadratic exponential cost for sums over times and positions. The conditional expectation onto one row costs the same order by reflection and conditional independence of the two adjoining bonds. Summing dyadic increments gives the maximal version (3). Only the stationary law enters. The one-step consequence includes $\mathbb E W^2\le C_H$ for $W=V|X_1-X_0|^2$.

Let $\pi$ be the law of $X_0$, and take half-open cells $I_i=[ih,(i+1)h)$, $i\in\mathbb Z$, with $h=d/(72r)$. For a set $A$ of cell indices let $N_k A$ be its integer $k$-neighborhood. Identify an index set with its union of cells in probabilities and integrals. Put $J_i=N_1\{i\}$. Let $D_i$ denote multiplication by $\mathbf1_{J_i}(f_s)$ in the row space. This projection preserves $\mathcal S$. The operator $D_iPD_i$ describes a chain killed on leaving $J_i$. Its powers count paths that stay inside at every observation time.

Call $i$ good if $\|D_iPD_i|_{\mathcal S}\|>e^{-E/4}$. There are at most $6r$ good cells. Indeed, for each choose a unit vector $u_i\in\mathcal S$ supported in $J_i$ with $\langle u_i,Pu_i\rangle>e^{-E/4}$. This follows by positivity and restriction to the range of $D_i$. For $Q=\mathbf1_{[0,E]}(-\log P)|_{\mathcal S}$,
$$
 \|(I-Q)u_i\|^2\le {1-\langle u_i,Pu_i\rangle\over 1-e^{-E}}
       < {1-e^{-E/4}\over 1-e^{-E}}\le\tfrac12                      \tag{4}
$$
since $0<E\le1$. Within each residue class modulo three the supports are disjoint, so Bessel gives at most $2r$ vectors. A sum of Rayleigh quotients on the individual vectors is enough. Cross terms of $P$ need not vanish.

Let $G$ be the good indices. For a bad $i$,
$$
 \Pr(X_0\in I_i,\ X_j\in J_i\text{ for }1\le j\le T)
  =\langle\mathbf1_{I_i}(f_s),(D_iPD_i)^T\mathbf1_{J_i}(f_s)\rangle
  \le\sqrt{\pi(I_i)\pi(J_i)}e^{-ET/4}.
$$
Any trajectory starting in $I_i$ and leaving $J_i$ changes by at least $h$. By Cauchy and $\sum_i\pi(J_i)=3$, summation over all bad cells gives
$$
 \pi(G^c)\le\sqrt3\,e^{-ET/4}+ C_H e^{-c_H Vh^2/T}
             \le C_H e^{-c_H h\sqrt{VE}} .                          \tag{5}
$$
For the last bound take $T=\lceil h\sqrt{V/E}\rceil$ if $h\sqrt{VE}\ge1$, so $T\le2h\sqrt{V/E}$. Otherwise use $\pi(G^c)\le1$. There is no union cost on the maximal displacement term because the initial cell is unique. In particular, at **any** cell width $h>0$ at most $6r$ intervals of width $h$ carry all but $C_H e^{-c_H h\sqrt{VE}}$ of the coordinate distribution.

Define $A=\mathbb Z\setminus N_1 G$ and $g(x)=\int_0^x\mathbf1_A(t)\,dt$. The removed length is at most $18rh=d/4$. Thus $|(g(y)-g(x))-(y-x)|\le d/4$ for all $x,y$. If $X_0$ is in a good cell and $|X_1-X_0|<h$, the whole segment misses $A$ except possibly endpoints. For $F=g(f_s)$, (3) and (5) now give
$$
 \begin{split}
 2V\langle F,(I-P)F\rangle
 &=V\mathbb E|g(X_1)-g(X_0)|^2\\
 &\le (\mathbb E W^2)^{1/2}
       \big(\pi(G^c)+\Pr(|X_1-X_0|\ge h)\big)^{1/2}
 \le C_H e^{-c_H dL}.                                              \tag{6}
 \end{split}
$$
In the last step $Vh^2\ge (h\sqrt{VE})^2$ and small exponents are paid by constants. The case of a jump across a full interval is included.

For $F=g(f_s)$ let $v=(I+P)^{-1}F$. The forward differences $v(Y_j)-Pv(Y_{j-1})$ and the backward differences $v(Y_{j-1})-Pv(Y_j)$ are martingale differences in their respective orders by reversibility. Their difference is $F(Y_j)-F(Y_{j-1})$. Each full sum on $[0,B]$ has second moment
$$
 B\langle F,(I-P)(I+P)^{-1}F\rangle
 \le B\langle F,(I-P)F\rangle .
$$
A backward sum over a prefix is a total minus a backward partial sum. The two $L^2$ maximal inequalities, also applied on the other time half, bound the expected squared maximum of the change of $F$ by $C B\langle F,(I-P)F\rangle$. A change of $X$ exceeding $d$ requires a change of $F$ exceeding $3d/4$. Equation (6) proves (1).

## 3. Which part of the spectrum carries the vacuum?

Now allow one choice $0<E_s\le1$ per side. Suppose
$$
      r_s(E_s)=o(\sqrt{VE_s}),\qquad L_s=L_s(E_s)\to\infty .        \tag{7}
$$
The two conditions are equivalent. A sufficient upper is
$\operatorname{Tr}_{\mathcal S}P^{b_s}=o(\sqrt{V/b_s})$ for some integers $1\le b_s=o(V)$, since $r_s(1/b_s)\le e\operatorname{Tr}_{\mathcal S}P^{b_s}$. This allows divergent heat at that time.

Let $\rho$ be the ergodic decomposition of the limiting law on local gauge-invariant observations. Use the identification and support properties in VL220x §§1,3, in particular the spatial average convergence of [VC220x (1)](critic220x.md). They give joint convergence of the row coordinates to the lists $\xi(H)$ with $\xi$ distributed as $\rho$. Their linear span is dense in $L^2(\rho)$. Indeed the invariant projections of continuous local words are dense by conditional expectation, and the last-bond replacement [NZ218 (2)](neutral218.md) followed by projection approximates each of them to arbitrary accuracy. The odd time-bond part has vanishing invariant projection by reflection. For the scalar restriction use in addition the symmetry argument of [SR225 §6](scalar-rank225.md), including [QR129i (1)](rigidity129i.md) for a coordinate swap in the limiting law. Spatial reflections and swaps fix the invariant vectors pointwise by taking the axial or diagonal midpoint reflection of two remote copies of an odd word. Thus averaging the mark over the finite group preserves its invariant projection. These extra swap inputs can be dropped if only spatial translations are imposed.

For every $0<q_s<1$ with $\log^+(1/(Vq_s))=o(L_s)$ we obtain the exact limit
$$
 \lim_s\left\|\mathbf1_{(0,q_s]}(I-P) f_s\right\|^2
       =\operatorname{Var}_{\rho}(\xi(H)).                          \tag{8}
$$
For fixed $d$ use $g$ of §2. Since $g(0)=0$, $\|f_s-g(f_s)\|_\infty\le d/4$. By (6),
$$
 \left\|\mathbf1_{(q_s,1]}(I-P) f_s\right\|
 \le d/4+\left({C_H\over Vq_s}e^{-c_H dL_s}\right)^{1/2}.
$$
First take the side limit, then $d\downarrow0$. The finite Perron eigenspace consists of the constants, so the remainder has squared norm converging to the right hand side of (8). No minimum overlap is required.

More quantitatively, if $\dim L^2(\rho)\ge k$ for any fixed $k\ge2$, then for some $c_k,C_k>0$ and all large sides
$$
              1-\lambda_k\le C_k V^{-1}e^{-c_k L_s}.               \tag{9}
$$
Choose $k$ fixed coordinates with linearly independent projections, including the constant. Their Gram matrices have smallest eigenvalues bounded below eventually. For a sufficiently small fixed $d>0$ the same holds for the $k$ primitives $g(f_s)$ using their own good cells, by the uniform approximation. Each has Dirichlet form at most $C V^{-1}e^{-c L_s}$ by (6). Cauchy in the form gives the same order on every normalized combination, so min-max gives (9). Even without (7) this bound with bounded $L_s$ follows from (3) and the same Gram argument.

Rank (7) alone does **not** give an unselected simple vacuum. With (7), vanishing of the left side of (8) for the countable determining family is necessary and sufficient. An alternative sufficient condition is
$$
       \log^+\!\left({1\over V(1-\lambda_2)}\right)=o(L_s).         \tag{10}
$$
It contradicts (9) for $k=2$. In particular it suffices that $\limsup_s\operatorname{Tr}_{\mathcal S}P^{B_s}<2$ at a single sequence $B_s\ge V$ with $\log(B_s/V)=o(L_s)$, since then $\lambda_2^{B_s}\le1-\epsilon$ and $B_s(1-\lambda_2)\ge\epsilon$ eventually. One may instead require the following weaker mixing input for each member of the determining family with positive limiting variance. Along some further subsequence the probability of a change larger than some fixed $d>0$ by time $B_s$ stays bounded below, with the same growth restriction on $B_s$. This contradicts (1) without testing any other row directions. All tests refer to the same limiting law. The premises (7) and (10) must be combined on common sides.

To see why the invariant projections decide the *whole* vacuum, raw time averages of any bounded local future word converge in second norm to its time-invariant projection. Time and joint invariants agree by [NZ218 §2](neutral218.md) on these limits. Passage to reflected norm is contractive, and a raw time-invariant projection is fixed by time reflection by the same midpoint argument. Its reflected squared norm is therefore its raw squared norm. Mean ergodicity and density identify the time-fixed subspace with the invariant functions. In particular distinct projections cannot become a single vacuum by reflection.

Even without (10), under (7) every supported phase can be selected as in [VL220x (8)](lag220x.md) over **any** integer horizons $B_s\ge V$ with $\log(B_s/V)=o(L_s)$. Indeed (1) makes the maximum variation of each fixed coordinate on this horizon tend to zero in probability. For a fixed box in a finite coordinate list with marginal continuity endpoints and positive limiting probability, membership is then unchanged up to an event of vanishing probability. Shrink such boxes to the desired support point by a slow diagonal, so that the failure is little-oh of the event probability and the probability is at least $1/R_s$ for any prescribed $R_s\to\infty$. The continuous coordinates separate the compact support by the uniform replacements of VL220x. Joint convergence gives weak convergence under the event and its stability lets one condition instead at a time outside each fixed observation box. The fixed-cutoff Wilson specification inside that box has uniformly bounded equicontinuous densities under arbitrary exterior data. This upgrades the convergence on each fixed window to total variation as in VL220x §3. No discreteness of the phase support is needed. Selection still changes the ensemble.

## 4. Combining the two spectral tests

At fixed cutoff take a constant $0<E_*\le1$, the scalar sector, and (7),(10) at $E_s=E_*$. By [SR225 (1)](scalar-rank225.md) with two copies, positive local spectrum in any open $(a,b)\subset(0,E_*/2)$ would force order $V$ scalar levels in $(2a,2b)$ in lattice units, contradicting (7). Thus on those inputs we have a simple vacuum and local positive edge at least $E_*/2$. The two uses of rank concern distinct issues. For the positive edge alone, an $o(V)$ bound here would suffice. For the vacuum one may use (7) at a shrinking threshold with (10), and test the positive edge separately by SR225 (12) or (13).

For example, at integer inverse spacings $m\to\infty$ with $\beta_m\asymp\log m$, take $E_*=2M/m$ for a common $M>0$ at every large cutoff on a chosen sequence. The stationary and spatial limits precede refinement. On (7),(10) and the cited inputs the local transfer $P_\infty$ obeys
$$
       \|P_\infty^{\lceil mt\rceil}v\|\le e^{-Mt}\|v\|,
       \qquad v\perp\Omega,\quad t>0 .
$$
This includes every centered direction after every earlier wait at fixed cutoff. For a total nontrivial match on these very laws with converging vacuum, centered norms, fixed positive-time pairings and strongly continuous time, the bound passes by density and the spectral theorem. No matched construction is supplied here.

At a logarithmic period $b_s\sim C_*m\log(s/m)$ a scalar heat upper $o(\sqrt{V/b_s})$ would suffice for (7) with $E_s=1/b_s$. With (10) this settles the vacuum question conditionally. The same heat upper supplies [SR225 (13)](scalar-rank225.md) at any $A>C_*/3$ by $[x(1-x)]^j\le x^j$ on $[0,1]$, $x=P^m$, $j=\lceil A\log((s/m)^3)\rceil$, and $mj\ge b_s$ eventually. Hence it also suffices for the positive edge at least $3/C_*$ on those inputs. The upper here is stronger than just a subpower bound on **log** heat. The scalar rank, mixing or weighted estimates and the interacting match at logarithmic running remain open.

## 5. Controls, including sharpness for the chain assumptions

The following are comparison chains. They do not satisfy all the Wilson hypotheses just by satisfying (3).

**A moving coordinate.** Take a uniform lazy path on $0,\ldots,2n$, with probability $1/4$ on each available neighboring step and the rest on holding. Use $V=n^2$, $X=(i-n)/n$. The ratios are $(1+\cos(k\pi/(2n+1)))/2$ for $0\le k\le2n$, by the cosine eigenvectors with argument $k\pi(i+1/2)/(2n+1)$. The first nonconstant mode has nonzero limiting overlap with $X$ by the Riemann sum against $\cos(\pi u)$ on $[0,1]$. Its ratio to power $V$ tends to $e^{-\pi^2/16}$. Thus the mean squared change after $V$ has a positive lower limit and the count has exactly the order $\sqrt{VE}$ for $1/V\le E\le1$. The weak limiting label is static at every fixed lag. A volume-time gap of order $1/V$ alone fails to exclude it.

**Two wells.** On the same path put $\pi_i\propto4^{-\min(i,2n-i)}$ and nearest-neighbor edge conductances $c_i=\min(\pi_i,\pi_{i+1})/4$ with holding for the remaining probability. Both paths are reversible with holding at least $1/2$. Both have (3) with uniform constants. Indeed in the martingale decomposition of §2 take $v=X$ as a function of the row. Each forward or backward difference is bounded by $2/n$. The decomposition now controls the changes of $(I+P)X$ and $\|PX-X\|_\infty\le1/n$. The exponential martingale bound for differences bounded by $2/n$ gives a one-sided maximum tail $\exp(-a^2n^2/(8T))$ for each martingale by optimizing the exponential parameter. Use both signs, the backward prefix argument and absorb changes of order $1/n$ by constants.

For the second path $1-\lambda_2\asymp4^{-n}$. An indicator of the left half gives the upper. Cauchy along the path bounds the squared range of a function by its Dirichlet form times $\sum_i c_i^{-1}=O(4^n)$, giving the lower. Also $1-\lambda_3\ge1/16$. On the codimension-two subspace with both endpoint values zero, write for $1\le i\le n$
$$
 \sqrt{\pi_i}\,u_i=\sum_{j=1}^i 2^{-(i-j)}
                   \sqrt{\pi_j}(u_j-u_{j-1}).
$$
The geometric kernel has sum two, so the squared norm on this half is bounded by 16 times the edge Dirichlet form there. Reflect for the other half, counting the midpoint at least once. Min-max proves the claim. At $E=1/25$ the rank is two for all large $n$, yet the limiting label is a fair static sign. This demonstrates the need for an extra hypothesis beyond (7) in the chain class. It also shows that $L=\sqrt{VE}/r$ in (9) cannot generally be replaced by a growing multiple of $L$ at this fixed threshold. If (3) were replaced by a one-step second moment alone, even the fair bit flipping with probability $1/(2V)$ would qualify, move on volume time and have just two levels. That would contradict (2).

**Positive and zero edges.** For independent site signs with one-step ratio $e^{-M/m}$ the full heat at $b$ is $(1+e^{-Mb/m})^V$ and every nonconstant direction contracts at least at the stated rate. At $b\sim C_*m\log(s/m)$, $C_*M>3$, the heat tends to one at fixed cutoff and the scalar tests pass. For the free massless Bose comparison with zero oscillator removed, take nonzero grid momenta with lattice frequency $\omega(p)\asymp|p|$ near zero. A pair at $p,-p$ gives a neutral two-quantum excitation. Cubic averaging gives one nonzero independent scalar per orbit (at most 48 momenta). At fixed small $E>0$ this gives at least $cVE^3$ levels through $E$, violating (7). At the indicated logarithmic time even the one-pair heat lower is $cV/b^3$, larger than $\sqrt{V/b}$ eventually. Opposite-momentum pairs have been used here to avoid counting charged single quanta.

**Small overlaps.** A sum with return $e^{-t}+\epsilon e^{-\alpha t}$, $0<\alpha<1$, $\epsilon>0$, has arbitrarily little slow weight at fixed times as $\epsilon\downarrow0$ and late ratio $e^{-\alpha}$ at every fixed $\epsilon$. It is realized by two independent sign chains and coefficients $1,\sqrt\epsilon$. The count in (7) includes a level even when the chosen reading misses it. The constants for nonconstant projections in (9) may deteriorate arbitrarily as their Gram matrix degenerates. This is why no cutoff-uniform estimate of that form was used in §4.

The Python test computes finite matrices for both paths, compares the spectrum to cosines or resistance bounds, measures killed survival and the maximum displacement by different restrictions, and checks the Dirichlet cost including long segments. It also checks the bit and small-overlap controls. These tests do not verify the Wilson inputs.

## 6. Primary comparisons and next test

The following papers motivated comparisons. No result about the Wilson law is imported from them.

* Paul Hege, Massimo Moscolari and Stefan Teufel, [Computing the spectrum and pseudospectrum of infinite-volume operators from local patches](https://arxiv.org/pdf/2403.19055v2), Theorem 1.1 and §5, especially Definition 5.1 and Lemma 5.3. Their bounded operator on $\ell^2(\Gamma)$ has finite range $m$ on a uniformly discrete $\Gamma\subset\mathbb R^n$. For patch width $L>m$ their lower bound loses $C/L$. In the proof, tent multiplication costs an integrated squared commutator of order $L^{-2}$ by finite propagation and packing. The Wilson transfer on the values of $f_s$ has neither property. Here the three-cell cut is imposed on intermediate states, and the stationary maximum controls exits.
* Nathaël Gozlan and Ronan Herry, [Multiple sets exponential concentration and higher order eigenvalues](https://arxiv.org/pdf/1804.06133), Theorem 3.1 and its proof, pp. 12–13. Their finite irreducible reversible chain uses distance in the positive-transition graph, the mass constraint $\Delta_k$, and enlargement up to half the separation. They apply min-max to separated indicators and iterate expansion. The Wilson row kernel is strictly positive. Equation (4) uses projections of test vectors with disjoint supports, allowing nonzero cross terms, and (5) estimates survival directly.
* Hal Tasaki, [Long-range order, “tower” of states, and symmetry breaking in lattice quantum systems](https://arxiv.org/pdf/1807.05847v6), §3.1 (A1)–(A5), Theorem 3.1, Corollary 3.2 and §4.4, especially (4.47)–(4.61). The neutral-ground-charge estimate is quadratic in charge shift through order $\sqrt V$. Its hypotheses include local Hamiltonian terms commuting with a bounded-density charge, local order operators with the specified three commutators, a unique finite-volume charge eigenstate as ground state and uniform second-moment long-range order. Orthogonal charge sectors and double commutators of powers give that estimate. In (2) the states can all belong to one scalar sector. The premise is measured motion of an invariant row observable.

A main-branch search for tower vacuum, tower Wilson, volume time and vacuum Tasaki returned no matching files. The open Wilson mass gap search included #10132 but supplied no such estimate. See also [the complementary operator comparison](bond226.md).

The finite-side decision is to estimate (7) and the much later weighted survival (8) on common Wilson sides. A thin low spectrum forces long stability of a label. If one finds macroscopic motion on volume time instead, (2) rules out that thin count. A two-well split escapes any inference from thinness alone. Neither alternative has been established at the intended coupling.

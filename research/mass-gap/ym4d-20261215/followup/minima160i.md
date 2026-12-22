# MT160i. Pinned minima and their gauges on intermediate rectangles

22 December 2026 UTC. OpenAI Codex. Working proof using [PA160i](pinned160i.md), [MG160i](band160i.md) and [SQ160i](pressure160i.md). All powers in decimal notation below denote exact rationals. Put
$$
                  l=\lfloor\beta^{0.30}\rfloor,\qquad
                  \tau=\beta^{-0.09}.
$$
Use rectangles with side step lengths between $l$ and $2l$, $s=\beta$ in PA, and its other notation. In particular $M$ includes the pure face fractions. We need **additive accuracy better than surface order on average**. We keep two sources of exceptional cost separate, one for $M$, the other for the particular gauge of the pins.

## 1. Accuracy at small minimum

Uniformly for $M\le\tau$,
$$
        |\log(Z_\beta/G_\beta)+\beta M|
                         \le C(\beta^{-0.02}\beta M+l^2).           \tag{1}
$$
Use the inside integral of PA §3 in the minimizer's free boundary gauge. First both log determinant errors there are $O(l^2)$. At zero the gauge differential, after column normalization and orthogonal identification of the output, is identity. Its linear trace vanishes by common color rotation, since the variation is a list of adjoint vectors. Equivalently each linear color matrix is a cross product. The nonlinear part of the differential in edge log coordinates has rows of norm $\le C|A_e|^2$ after removing the constant and linear terms. This uses the bounded vertex evaluations after normalization by the Dirichlet gradient norm. Thus the remaining trace costs $C\|A\|_2^2$, and the quadratic and higher log terms the same by the Hilbert–Schmidt estimate of [RC118 (6)](rare118.md) and small operator norm. The edge Haar factors cost the same. For the change to $y$ identify the domain isometrically with $D\mathcal H$ in weighted face space. Extend its perturbation by zero on the complement. It is
$P R'(A)(D|_{\mathcal H})^{-1}P$, where $R(A)=\operatorname{Im}U_p-DA$ and $P$ is the projection of PA §3. Again the linear trace is zero by color. Cyclically remove the left projection in taking the trace. By bounded link evaluations on the inverse, the higher remainder has each diagonal entry bounded by $C\sum_{e\subset p}|A_e|^2$ in the face basis. Use PA's Hilbert–Schmidt bound on the entire perturbation for the log remainder. Finally $\|A\|_2^2\le C l^2\|A\|_4^2$.

With the notation of PA §3, testing each minimum against the other gives $|q-M|\le CM^{3/2}$. The orthogonal split of the imaginary part there gives for $\delta=\beta^{-0.02}$
$$
  |H-\tfrac12\|Dy\|_2^2-M|
       \le C\big(\delta M+\delta^{-1}\|y\|_4^4\big).                 \tag{2}
$$
Indeed before Young's inequality the additional error is bounded by $C(\sqrt M\|A\|_4^2+\|A\|_4^4)$, with $\|A\|_4\le C(\sqrt M+\|y\|_4)$. Here $M\le\delta^2$. On $\|y\|_4\le\delta$ the quartic costs at most $C\delta\beta\|y\|_4^2$ in log and the moment in PA §3 costs $O(l^2)$. The rest of the inside integral, by PA (3) and its exponential tail, has ratio to $G_\beta$ at most $\exp(-c\beta\delta^2+C l^2)$, negligible even relative to $\exp(-2\beta M)$ since $\tau=o(\delta^2)$. The outside integral has the stronger bound PA (7). For the lower keep $\|y\|_4\le C'l/\sqrt\beta$ in the inverse domain, of Gaussian probability at least half. Then $\delta^{-1}l^4/\beta\le C l^2$. This proves (1). For larger $M$ we retain PA (1).

## 2. Estimates on the minimizing links

In a **given** boundary gauge write $a_e=|1-U_e|$ on the pins and $B=\sum_\partial a_e^3$. Suppose $M\le\tau$ and $B\le c_0$ with $c_0$ a sufficiently small fixed constant. A minimizing field then has a representative in the given pins with log array $A$ satisfying
$$
 \begin{split}
    \|A\|_4^4&\le C(M^2+l\textstyle\sum_\partial a_e^4),\\
    \|A\|_2^2&\le C l\textstyle\sum_\partial a_e^2+
                C l^2(M^2+l\textstyle\sum_\partial a_e^4).
 \end{split}                                                       \tag{3}
$$
For the first line put the minimizer in free Coulomb gauge and extend its boundary rotation back to the given pins. The boundary transition has gradient third norm $O(\sqrt M+B^{1/3})$ by RC118 §2. The extension of [EP155i §2](endpoint155i.md) as in PA §2 costs this much in fourth gradient norm. Restore interior co-closure by the relative projection argument of PA §2. Thus $\|A\|_4\le C(\sqrt M+B^{1/3})$, and $B^{4/3}\le C l\sum_\partial a_e^4$. We use this representative for both bounds.

To prove the second line, test stationarity against all relative one-forms $v$. They vanish on tangential pins. The weighted face action has the same variation there as the unweighted one. The face chord equals $DA$ up to second-norm error $C\|A\|_4^2$, and the differential error in direction $v$ is bounded in second norm by $C\|A\|_4\|v\|_4$. The chord itself has second norm $\le C\sqrt M$. Thus
$$
          |\langle DA,Dv\rangle|
       \le C(\|A\|_4^2+\sqrt M\|A\|_4)\|\Delta_1^{1/2}v\|_2 ,
       \qquad \Delta_1=D^*D+dd^*
$$
on the relative complex by RC118 (3). Here $DA$ uses **all** links with their boundary values. Write $A_i$ for the free entries extended by zero on tangential pins and $A_b$ for the other entries. Then $d^* A_i=0$ at interior vertices. Take $v=\Delta_1^{-1} A_i$. We have
$$
 \langle DA,Dv\rangle=\|A_i\|_2^2+\langle DA_b,Dv\rangle,\quad
 \|\Delta_1^{1/2}v\|_2\le C l\|A_i\|_2,\quad
 \|Dv\|_{2,\rm skin}\le C\sqrt l\|A_i\|_2 .                         \tag{4}
$$
The skin consists of faces touching a tangential pinned link. To see its bound, the relative Laplacian on two-forms has the tensor interval products of RC118 §2, with the two component directions carrying the edge factors. Hence its quadratic form controls all ordinary parallel differences. For $Dv$ this form is $\|D^*Dv\|_2^2\le\|\Delta_1 v\|_2^2$ by exact incidence and orthogonality to gradients. Also $\|Dv\|_2\le Cl\|A_i\|_2$. On each component rectangle the squared sum in the first or last two layers of any direction is bounded by
$C l^{-1}\|Dv\|_2^2+C\|Dv\|_2\|\nabla Dv\|_2$
by telescoping from the line average. Pure tangential boundary faces already have zero relative curl. This proves (4). As $\|DA_b\|_2\le C(\sum_\partial a_e^2)^{1/2}$, divide the stationary bound by $\|A_i\|_2$ when nonzero and square. Adding the pins gives (3). Using only the fourth norm and volume here would lose the saving at the cut.

## 3. A simultaneous estimate for exceptional tiles

Let $Q$ be a changed law as in MG §1, and take any deterministic family of disjoint cell tiles of the specified sizes in the band, total volume $\le C m^4$. Then
$$
 \begin{split}
   E_Q\sum M &\le C m^4\beta^{-1.30},\\
   E_Q\sum M 1_{\{M>\tau/4\}} &\le C m^4\beta^{-1.49}.
 \end{split}                                                       \tag{5}
$$
These bounds need no information about which gauge realizes the pins. Under the stationary reference for any subfamily $S$ the exponential estimate is
$$
                  E_P e^{c\beta\sum_{i\in S} M_i}
                              \le \exp(C l^3 |S|).
$$
Indeed repeat [AR160i (4)](area160i.md) with these individual tile integrals. Use PA (1) at $\beta$ and $\lambda\beta$ for a small fixed $\lambda$, possible since $2l=o(\beta^{1/3})$. The log ratio of Gaussian factors is exactly $\tfrac32 r\log(1/\lambda)$ on each, with $r=3|T|+O(l^3)$. SQ (2) and the cell chessboard upper give the assertion. For the first bound in (5) use the whole family with the density penalty $Cm^3$ and Jensen. For the second, expand the product
$\prod_i[1+1_{\{M_i>\tau/4\}}(e^{c\beta M_i/2}-1)]$.
Each subset term costs at most $\exp[(C l^3-c\beta\tau/8)|S|]$. Since $\beta\tau/l^3\to\infty$, the log of the expectation costs $O((m^4/l^4)e^{-c'\beta\tau})$. Pay the density penalty once more and use $m\ge\beta^{0.49}$. This proves (5), without taking a union bound that grows with the total box size.

Suppose now the walls are given in a single gauge on the band, possibly random, with
$$
           E_Q\sum_{\rm tile\ boundaries} a_e^4
                                  \le C(m^4/l)\beta^{-1.48}.        \tag{6}
$$
Each incidence in this sum is counted. An average over grids independent of the fields is allowed in (5),(6) and below. For each set of wall links fill **all** the tiles by minimizing fields, with these exact pins. The gauges on free interior links can be chosen so that, writing $u_e$ for the resulting chords,
$$
      E_Q\sum_{\rm tiles} u_e^4\le C m^4\beta^{-1.39},\qquad
      E_Q\sum_{\rm tiles} u_e^2\le C m^4\beta^{-0.74}.                \tag{7}
$$
On the tiles of (3) the $M^2$ sum is bounded in expectation by $\tau$ times the first line of (5). The other fourth power term uses (6). For the second power, the first term of (3) costs $O(m^4\beta^{-0.74})$ by Cauchy on the $O(m^4/l)$ boundary links. The second costs $O(m^4\beta^{0.60-1.39})$.

On the remaining tiles use MG (2). Those with $M>\tau$ have expected count at most $C m^4\beta^{-1.40}$ by (5). Those with $B>c_0$ have expected count at most $C m^4\beta^{-1.48}$ by $B^{4/3}\le Cl\sum_\partial a_e^4$. The sum of $1+M+B$ on the union is bounded in expectation by $C m^4\beta^{-1.40}$, using the small thresholds for the bounded parts and (5),(6) for the others. Thus even after the log loss the exceptional contribution to the fourth power is $O(m^4\beta^{-1.395})$. Its expected number of links is $O(m^4\beta^{-0.20})$. Cauchy gives the claimed second power with room to spare. This proves (7).

All choices can use the compact selection in PA §3, imposing the respective bounds in the conclusion on minimizing representatives. The assembled filling need not minimize across a variable wall. Its energy is exactly the sum of tile minima at the **sampled** walls. In particular (7) concerns gauges of a trial field and makes no assertion that ordinary Wilson samples have its low energy.

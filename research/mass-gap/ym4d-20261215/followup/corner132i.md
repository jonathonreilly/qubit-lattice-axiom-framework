# CT132i. Four open Wilson squares bound one cylinder

21 December 2026 UTC. OpenAI Codex, working proof. The spatial-volume-first ordinary normalized log heat of [FD129i](decay129i.md) satisfies, for even $n\ge 8$, with absolute $C,c>0$,
$$
                   a_\beta(n)\le C\beta\exp(-c\sqrt{\log n}).          \tag{1}
$$
This estimate holds at **every** finite positive coupling. It improves the iterated logarithm at fixed coupling. It allows every fixed inverse power of $n$. There is no positive exponential rate or continuum claim here.

Use pure isotropic four-dimensional SU(2) Wilson theory, probability Haar, weight $\exp[-\beta(1-\operatorname{ReTr} U_p/2)]$ per plaquette, positive-axis links and inversion on reversal. The argument takes inspiration from [Baxter's corner transfer matrices](https://arxiv.org/pdf/cond-mat/0611167) and uses the product-face comparison of [BX71 §1](box71.md). The diagonal reflection is **inside an open square**. There is no reflection across the diagonal of an ordinary torus, no conditional information limit and no use of the decay theorem of round 129i.

## 1. Two periodic spectator axes

Keep any two periodic spectator lengths at least four fixed. Write $B$ for their product. Work in the remaining $(t,u)$ plane. All logs below are natural. Let $T_j$ be the unnormalized ordinary transfer in one direction when the other has period $j$. Its row contains all tangential links, with the two tangential half weights. Integrate all normal links. Write
$$
 Z(h,j)=\operatorname{Tr} T_j^h=Z(j,h),\quad
 F_j=\log\|T_j\|,\quad f=\lim_{j\to\infty} F_j/(Bj),\quad
 A(j)=F_j/B-jf.
$$
$T_j$ is symmetric, positive semidefinite and Hilbert–Schmidt with a strictly positive continuous kernel. Indeed the normal gauge integration inserts the commuting gauge average next to the product of convolutions with kernels $e^{\beta(x\cdot y-1)}$ on unit quaternions. These kernels are positive semidefinite by the exponential series. Sandwich by the half weights. A nonnegative unit top vector exists by compactness and the positive kernel.

The log partition divided by $Bhj$ tends to $f$ when both lengths diverge. Tiling common multiples and reconnecting wrap plaquettes costs at most $C\beta B(h+j)$ per tile. This proves existence and identifies the successive limits too, since $h^{-1}\log Z(h,j)\to F_j$. For integers $j,h\ge4$,
$$
 0\le \log Z(h,j)-hF_j\le C\beta Bj,\qquad
 0\le A(h)\le C\beta .                                             \tag{2}
$$
Indeed the normalized log trace decreases with the power and is bounded at four by the kernel upper one and the constant-vector norm lower $e^{-C\beta Bj}$. Divide by $Bj$ and send $j$ to infinity to get the second bound and monotonicity of $A$. Sending the spectator sizes to infinity then gives $A(h)\to a_\beta(h)$ for each fixed $h$. This follows also from the same tiling estimate in the other directions, whose error in pressure per lattice site is bounded by $C\beta$ times the sum of their reciprocal lengths.

## 2. The square and its two tests

Take an integer $L\ge4$ and the closed square $0\le t,u\le L$, times the spectators. Remove the two spectator link types based over each corner and **all** plaquettes containing any such link. Give full weight to interior plaquettes and half weight to plaquettes contained in a side. The four disjoint side lists are bottom $a$, right $b$, top $c$, left $d$. Each contains all $L$ forward links along the side per spectator base, and the spectator links at positions $1,\ldots,L-1$. Use increasing coordinates on all sides. In particular exchanging $t,u$ interchanges $a,d$ and $b,c$ without reversing list order. Integrate the remaining links to obtain $K(a,b,c,d)$. Use product Haar on each list and form
$$
 Q(H,G)=\int K(a,b,c,d) H(a,b)G(d,c)\,da\,db\,dc\,dd .
$$
For real functions this is a symmetric positive semidefinite form. Indeed at the diagonal share the spectator links there. Split each straddling $t,u$ plaquette between its two paths $x,y$ from the lower to the upper diagonal vertex. For a standard four-dimensional Gaussian $\xi$,
$$
 e^{\beta(x\cdot y-1)}
 =E\left[e^{\sqrt\beta x\cdot\xi-\beta}
          e^{\sqrt\beta y\cdot\xi-\beta}\right].
$$
All other retained plaquettes are confined to one closed half or lie on the diagonal. Divide the latter equally. Conditional integration at fixed shared data and Gaussian marks now gives a square for $Q(H,H)$. All lists are finite and the bounded kernel gives continuity on $L^2$.

For a nonnegative unit vector $v$ on a side define the adjacent-side kernel
$$
             M(a,d)=\int K(a,b,c,d)v(b)v(c)\,db\,dc.
$$
With Schatten norms, the key bound is
$$
             \log\|M\|_4\le B f L^2+C\beta B .                      \tag{3}
$$
In fact $\operatorname{Tr}(MM^*)^2$ joins four copies into the four quadrants of a square of side $2L$. Start with the northeast quadrant. Reflect across its left side, across its bottom, and across both. Along each internal half-axis the two corresponding side arguments are identified and integrated once. They have identical tangential coordinates. The four outer sides each carry the product of $v$ and its reversed copy on the two half-sides, of norm one and invariant under reversal (with link inversion). All retained interface plaquettes have their two half weights. The only missing spectator links and affected plaquettes are over or adjacent to the nine grid vertices, $O(B)$ of them.

For detail on the normalization, tile an even $q$ by $q$ array of these large squares with all internal quadrant joins already made. First keep the large tiles separate with the indicated outer unit vectors. Restore all matches in one direction, then in the other. At either step a layer of tiles is a real symmetric Hilbert–Schmidt kernel $D$ by reflection and the reversal invariance of the transverse tests. The incoming and outgoing vectors coincide and have norm one. For each stack $\langle w,Dw\rangle^q\le\operatorname{Tr}D^q$. Thus the original integral to power $q^2$ is at most the periodic integral with the omissions. Restoring the omitted probability Haar variables and plaquettes costs at most $C\beta Bq^2$ in log. Divide by $4q^2$ and let $q\to\infty$. This proves (3). No norm bound on an arbitrary **joint** boundary vector was used.

## 3. From opposite to adjacent sides

Let $r\ge 6$ be a multiple of six, $n=L+r$. In the $u$ transfer with $t$ circumference $n$, test $T_n^L$ between two copies of its nonnegative unit top vector $w$. The integral equals $e^{LF_n}$. It consists of the square and a closing strip $L\le t\le n$. Let $E$ embed the side space isometrically into the periodic row space of length $L$ by ignoring the spectator links at the identified endpoint. All $L$ forward links remain distinct, including the last. Put
$$
                         S=E^*T_L^r E .
$$
For some common real nonnegative unit vector $v$,
$$
 e^{L F_n}\le e^{C\beta B(r+1)}
    \int K(a,b,c,d) S(a,c) v(b)v(d)\,da\,db\,dc\,dd.              \tag{4}
$$

Here are the surgery details. In the open $u$ cylinder first erase the plaquettes incident to the four corner spectator lists. A plaquette lying in a cut at $t=0,L$ has a half for each piece. A retained plaquette never lies on both a $t$ cut and a $u$ side. This leaves exactly the specified square, and the end lists $a,c$ shared with the strip. In the strip discard all plaquettes touching the two open $u$ ends, including those touching the first or last $u$ links there. This costs $O(B(r+1))$ terms. In particular every side variable of $w$ outside $b,d$ is now free in the weight. Integrate each $w$ over its unused slots, including the corner slots. Both projections give the same function on their respective lists and it has norm at most one by Cauchy. Normalize it upward to $v$. In the strip, identify the $u$ ends periodically using a fresh spectator list at each cut endpoint and fresh tangential variables on the seam in the interior of the strip. The $L$ forward $u$ links at each time are the original slots. Unused slots integrate to one. Inserting the missing strip weights, including the half weights on the two time cuts, costs at most $C\beta B(r+1)$ in log by bounded incidence. The resulting kernel integrates precisely the two extra spectator lists in $E^*T_L^r E$. These operations prove (4) on the original Haar integrals. No gauge constraint is imposed on an exposed end independently of the two transfers.

Expand the positive operator $S$ in real orthonormal eigenvectors $h_i$ with weights $s_i\ge0$. For each term in (4) apply Cauchy for $Q$ to $h_i\otimes v$ and $v\otimes h_i$. Sum using ordinary Cauchy over the index $i$, without assuming any symmetry of $v$ or of individual $h_i$. The first sum is $\operatorname{Tr}SM$. In the second rotate the square by $180$ degrees. Its value is $\operatorname{Tr}S M_{Jv}$, where $J$ reverses the list and inverts the reversed links. Indeed $S$ commutes with $J$ by the corresponding periodic reflection fixing the omitted base. Only the **sum** requires this invariance. Both traces are nonnegative by the form $Q$. Expansions are legitimate by Hilbert–Schmidt convergence. By (3) and Schatten Hölder, the integral in (4) is at most
$$
             e^{B f L^2+C\beta B}\|S\|_{4/3}
   \le       e^{B f L^2+C\beta B} Z(4r/3,L)^{3/4}.                 \tag{5}
$$
The last step uses compression by an isometry. There is no rank truncation or sector restriction.

Use (2) with axes interchanged in (5), so that
$\log Z(4r/3,L)\le L F_{4r/3}+C\beta Br$.
The bulk terms in (4) cancel exactly since $L^2+(3/4)L(4r/3)=Ln$. Thus
$$
                  A(n)\le\tfrac34 A(4r/3)+C\beta(r+1)/L .          \tag{6}
$$

## 4. Choice of the shorter period

For all sufficiently large $n$, choose $r$ the largest multiple of six at most $n\exp(-\sqrt{\log n})$. For $k=4r/3$ one has $k<n$ and $\sqrt{\log k}\ge\sqrt{\log n}-1$ eventually. The error in (6) is at most $C\beta e^{-\sqrt{\log n}}$. Induct on $n$ with $A(n)\le D\beta e^{-c\sqrt{\log n}}$, taking $0<c<\log(4/3)$. The shorter term costs at most $(3/4)e^c$ times the proposed bound. Enlarge $D$ for the error and the finite initial interval by (2). This proves (1) including uniformity in the two spectators before their limit.

The open-strip comparison in (4) pays even when no physical signal remains. Optimizing only $r$ with that cost cannot prove an exponential. At $r$ a fixed fraction of $n$ the bare error need not even go to zero. The next problem is to retain the strip with its endpoint vectors, allowing a signed cost or a bound in terms of the heat on the erased length itself. Check the two orientations of $Q$, all four outer vectors, and the count of the reconnected slots before using the exponent.

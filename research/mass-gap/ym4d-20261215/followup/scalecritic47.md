# SC47. Diagonal transfer with a longer time period

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, scalecritic47. Same-family working argument from [24b21d33](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/24b21d33760ca0aebd9414447609fb7cdbce11a3). The input estimates are [RP47 §§2–3](rect47.md), [DT40 §2](diagonal40.md), [GA30.3](activation30.md) and [ZC46 §2](zcritic46.md). Independent and formal review remain open.

## 1. Only time needs the large factor

Use the ordinary isotropic pure Wilson SU(2) theory, half trace, probability Haar and the same $\beta>0$ on every box. Use ordinary physical heats $Z_i(B)$ including the vacuum with the true Perron top for each spectator triple $B$, as in RP47. Take even $n,j$, $4\le j$, $p=6j<n$, and **any integer** $b\ge1$. Put
$$
 N=2bn,\qquad B=(2n,p,2n),\qquad C=(N,2n,2n),\qquad
 g=\log Z_j(n,n,n),\qquad \alpha_a=\frac{an}{n-j}.
$$
Only at the original cube do we use $g\le\log(8H_j)$ from [J9](joint9.md). The coarser bound obtained by enlarging all three long directions to $N$ can charge $O(b^3g)$ in log heat. We keep $x,z$ at $2n$ and obtain $O(bg)$, with the same probability root as RP47.

Write $Q_{t,x,y,z}$ for ordinary periodic probability, $P$ for the original stationary cylinder. For any gauge-invariant event $A$ in a time interval of width $\le bn$ fitting in spatial intervals of width $\le n/2$ in $x,z$, including all link endpoints,
$$
 P(A)\le \exp\!\left(\tfrac12[1+\alpha_{2b}(1+\alpha_2/4)]g\right)
                 Q_{N,2n,n,2n}(A)^{1/32}.                         \tag{1}
$$
Here after enlargement the same event is embedded using those intervals. To see the heat bounds, hold two spectators fixed and use RP47 §2 with $E(s)=s\ell+\kappa(s)$ the log Perron top. When only length $s$ is displayed, for integer $a\ge1$,
$$
 \log Z_j(an)-\log Z_j(n)
 \le (a-1)n\kappa(j)+j\kappa(n),\qquad
 (n-j)\kappa(j)\le\log Z_j(n).
$$
These follow by crossing, $Z_{an}(j)\le Z_n(j)$ and $\kappa$ nonnegative nonincreasing. Thus $\log Z_j(an)\le\alpha_a\log Z_j(n)$ with fixed spectators. Each enlargement starts with its own current spectators.

By [TR42 (1)](tensor42.md), applied to the width-$bn$ half of time period $N$ using those vacuum vectors, $P(A)^2\le Z_N(n,n,n)Q_{N,n,n,n}(A)$. Next double $x$ with spectator triple $(N,n,n)$, then $z$ with $(N,2n,n)$. At either step take the current transfer $R$ and pad the width-$w$ insertion to $V=K_A R^{n/2-w}$. Then
$$
 Q_{\rm before}(A)=\frac{\operatorname{Tr}(R^{n/2}V)}{Z_n}
 \le Z_{2n/3}^{3/4}\big[Z_{2n}Q_{\rm after}(A)\big]^{1/4}.
$$
Hölder uses $4/3,4$ and spectral powers for the empty gap. The trace of $(V^*V)^2$ has four reflected nonnegative indicators, so dropping three suffices. This costs at most $\exp(\alpha_{2b}g)$ and $\exp(\alpha_{2b}\alpha_2g)$ respectively. The second cost is under the first fourth root. This proves (1).

For a nonempty set of gauge-invariant events $A_i$ in width-$j$ strips normal to $y$, with successive strip starts at cyclic spacing at least $4j$, [RP47 (7)](rect47.md) applies with these spectators and gives
$$
 Q_{N,2n,n,2n}(\cap_i A_i)
 \le Z_j(C)\prod_i \left[Z_p(C)Q_{N,2n,p,2n}(A_i)\right]^{1/2},
 \qquad \log Z_j(C)\le\alpha_{2b}\alpha_2^2 g.                    \tag{2}
$$
Indeed padding by $j$ on each side leaves one trace gap of at least $j$, other gaps of norm at most one, and the squared Hilbert–Schmidt norms come from period $6j$ by reflection. No change to the other lengths occurs at this step.

## 2. Diagonal geometry on the short circle

Set $Q=Q_{N,2n,p,2n}$ and
$$
 D_b=\frac{Z_n(B)^{2b}}{Z_N(B)}\ge
        \frac{Z_{bn}(B)}{Z_N(B)}\ge1 .
$$
For $i=x,z$ and sign $\sigma$ put $u=e_0+\sigma e_i$, $v=e_0-\sigma e_i$. The diagonal level is $t+\sigma x_i\bmod 2n$. There are **$n$ two-level steps** by $u$ and the tangent period is **$Nv$**. In fact the actual period lattice in this pair of directions has basis
$$
 Nv,\quad nu-nv=2\sigma n e_i .
$$
It contains $N e_0=Nv+b(2\sigma n e_i)$ and conversely. At closure $nu$ thus agrees with translation by $nv$, a unitary shift on the tangential circle. Its sign in the trace depends on the action convention. For $b>1$ it is not a half turn.

Use the positive two-level transfer $S$ of [NT39 §1](tensor39.md) on the cylinder with only the tangential and spectator periods imposed. The middle-level reflection fixes the tangent and carries the starting plane to the ending plane by translation $u$. It descends to this cylinder even when it does not preserve the final rectangular quotient. The private Gaussian at a split plaquette and all half-transfer weights are the same as in DT40. Thus $S$ has nonnegative kernel, is positive semidefinite and dominates insertions of bounded marks by its unmarked powers as there. Retain the actual unitary shift in marked traces.

The plain trace $W=\operatorname{Tr} S^n$ instead has periods $Nv,nu$. These generate $nu,2\sigma N e_i$ because $2b\,nu-Nv=2\sigma N e_i$. Read in time with the skew spatial translation at closure, discard this unitary in a positive trace, then use the sequence norm inequality on the spatial period $2N=2b(2n)$. With $\mathcal Z$ the ordinary raw partition, interchanging $x,z$ when necessary,
$$
 W\le\mathcal Z(n,2N,p,2n)\le \mathcal Z(n,2n,p,2n)^{2b}
       =\lambda_B^N Z_n(B)^{2b}.                                  \tag{3}
$$
Dividing by the **actual** $\lambda_B^N Z_N(B)$ costs at most $D_b$.

There is a useful exact cancellation with (2). Fix $2n,2n$ as the two spectators in $\kappa$. Write the raw partition with remaining lengths $p,s$ in the two orientations to obtain
$\log Z_s(p)=\log Z_p(s)+p\kappa(s)-s\kappa(p)$. Consequently
$$
 \begin{split}
 \log[Z_p(C)D_b]
 &=2b\log Z_p(n,2n,2n)+p[2b\kappa(n)-\kappa(N)]\\
 &\le 2b\left(1+\frac p{n-j}\right)\alpha_2^2 g .                 \tag{4}
 \end{split}
$$
Here $Z_p\le Z_j$ at fixed spectators and $\kappa(n)\le\kappa(j)$. The cancellation removes $\kappa(p)$ exactly. It leaves the stated top correction. These comparisons also bound each factor separately since both are at least one.

## 3. The fixed-time plane moment

Let $|F|\le1$ be real and gauge invariant with endpoints in $[0,d]\times[-d,d]^3$, $d$ even, $2d+2<p$. Let $h\ge2$ be an even **stencil stride**. Take $w=16(d+h)$ in two-level steps, an even spatial pitch $p_0\ge100w$ and $r\ge1$ with $p_0(r-1)+2d<n/2$. Let $G$ be the mean on the $x,z$ grid $p_0\{0,\ldots,r-1\}^2$ at one $y$. For every integer $k\ge1$,
$$
               Q |(1-U_0^h)^8 G|^{2k}
                      \le D_b(C_0 k/r)^{2k} .                     \tag{5}
$$
$C_0$ is absolute. The stride in this estimate stays short even when the eventual lag is much larger than $n$. A translated grid works by stationarity. In particular one may use $8d\le h\le16d$ throughout with $p_0\ge27200d$. Time reflection about $d/2$ preserves the support, so the even and odd parts of $F$ also qualify.

Here are the occupancy details for this aspect ratio. We can take $k\le r$ and $r\ge2$ by the trivial bound in the other cases. Expand $2k$ independent uniform grid labels in the power, on a **single** field. In coordinate $i=x,z$ write $d_{i,l}$ for the nearest other cyclic index distance of label $l$ on the length-$r$ grid, zero at ties. Each projected separation from a singleton in transfer steps is at least $p_0d_{i,l}/2$ for either sign by the span condition. All anchors are even after centering the grid at the origin.

For axis $i$ use $A_\pm=U_{e_0\pm e_i}^{h/2}$ and expand
$(1-U_0^h)^8=((1-A_+)+A_+(1-A_-))^8$ at each label. In a fixed term with $k_l$ plus differences, keep those at singletons for the plus estimate, expanding the rest as ordinary translations. At coincident projections combine the translated marks in one slab. All endpoints have displaced levels between $-d$ and $2d+8h$ relative to the anchor. Thus a width-$w$ slab centered there suffices, with the coefficient sum bounded by an absolute constant per label.

As in ZC46 §2, vary the adjacent empty powers by opposite complex displacements at each moved singleton with radius $p_0d_{i,l}/32$. Each neighboring pair loses at most one eighth of its center separation, so even after subtracting $w$ the real gap exceeds $2w$. A seam stays in an empty gap. Reserve $n/s-w<w$ in each following gap for the largest dyadic $s\le n/w$. The padded norms from GA30.3 cost $W^{1/s}$ each. The remaining real gap lengths $a$ contribute $W^{a/n}$ by Schatten Hölder. The exponents sum to one by telescoping and the shift has norm one. Positive real gap lengths give holomorphy. Up to eight shifts of $h/2$ stay in half the indicated radius. Cauchy and integration give $C(1+d_{i,l})^{-k_l}$ per singleton. When all projections are tied simple domination suffices.

The minus estimate on the same term has exponent $8-k_l$. Geometric mean before summing terms gives exponent four for that axis. Take the geometric mean of the bounds on the original fixed-label product for the two axes. By (3) the result is bounded by
$$
 D_b C^{2k}\prod_{i=x,z}\prod_l(1+d_{i,l})^{-2} .
$$
The two coordinate lists now average separately. In either one, order cyclically from the first label. There are at most $r(2k-1)!$ choices of start and order with nonnegative gaps summing to $r$. Replace each nearest weight by the sum of its two adjacent gap weights. Each of $2^{2k}$ terms uses at least $k$ distinct gaps. Keep $k$ such weights, sum each over all nonnegative integers, and count the other $k$ gaps by at most $\binom{r+k-1}{k-1}$. The resulting average is at most
$$
 r^{1-2k}(2k-1)!4^k\left(\sum_{j\ge0}(1+j)^{-2}\right)^k
                   \binom{r+k-1}{k-1}\le (Ck/r)^k .
$$
This proves (5) including arbitrary repetitions. Neither this moment alone nor the price comparison is a Wilson heat upper or a proof of simplicity.

[Finite controls](scalecritic47.py) · [output](SCALECRITIC47.txt). Integer vertex charts test both signs. An ordinary row sum and a separate integration of odd-level spins on a two-state toy test the closing shift on square and unequal periods. A symmetric two-length rational partition tests (4), including a planted loss of the residual top factor. These are controls on geometry and algebra only. I used the [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round47.md) and the linked same-family sources. The main code search for “tangential” with “diagonal transfer” and open PR search for “diagonal transfer” found no matches. A short literature search on unequal-period Wilson diagonal transfer and reflection positivity supplied no extra input.

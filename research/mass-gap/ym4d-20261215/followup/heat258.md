# HT258. A failed test for a loss at two successive turns

29 December 2026 UTC. Same-lineage working calculation and [finite controls](heat258.py). No gain to the ordinary heat upper. Use the bulk-subtracted Wilson costs, hypotheses and scale of [AT181i §§1,3–4](turn181i.md), [AT169i (2)–(3)](transport169i.md), [RW180i (2)–(3)](window180i.md) and [round 208](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round208.md). At a positive maximal SH170i coefficient one would like to rule out the small fourth-moment contact from the cylinder and the large contact from the doubled square **on the same output of the triangle map**, using the measured partial second trace on its input. The following abstract maps attain both even under iteration. Only the listed norm and pairing estimates are tested. There is no Wilson realization asserted.

## A common map

Take equal frame coefficients. Let $W$ denote the scale including spectator area. Exponent $x$ means log divided by $W$ tends to $x$ as $W\to\infty$. With $a,c,g,q,d,z$ of AT181i, put
$$
 h=2q(g-1),\quad l=(2q-c)/g,\qquad
 y_i=q/2-i/4\ (i=d,h),\quad y_l=q-l .
$$
Construct $C_W$ on three blocks $i=d,h,l$, of ranks $n_i=\lceil e^{iW}\rceil$ with scalar entries $a_i=e^{y_i W}$. The first, second and fourth trace exponents are $q,gq,2q$, attained by $l$, $h$ and **both** $d,h$ respectively. In particular $h>z$. Use primes for the next scale $gW$.

Write $P_i,P'_j$ for block projections. Send mass $m_{hj}=n'_j a'_j/a_h$ from input $h$ to each $j=d,h$. Put $r=\operatorname{Tr}C_{gW}/\operatorname{Tr}C_W^2$, which tends to one. Send the rest of every budget $r n_i a_i$ to $l$. This is positive for large $W$ since each of the first two masses has exponent $h/2+3gj/4<h+y_h$. All unlisted masses are zero. Define
$$
 \Phi_W(X)=\sum_{i,j} m_{ij}
         \frac{\operatorname{Tr}P_i X}{n_i}\frac{P'_j}{n'_j}.
$$
This map is completely positive by its expression as a positive sum of coordinate measurements with positive outputs. It satisfies **exactly**
$\Phi_W(C_W)=C_{gW}$ and $\Phi_W^*(I)=r C_W$. The first identity follows on the last block by matching the total trace. Thus another copy of this construction can use the actual output at the next scale.

Each summand has Schatten $2\to4$ norm $m_{ij}n_i^{-1/2}(n'_j)^{-3/4}$ by Hilbert–Schmidt Cauchy, attained on $P_i$. Its exponent is zero for $h\to d,h$ and strictly negative for the other terms since $i/2+y_i<3gl/4$. The sum is bounded uniformly. For $r$ independent copies the same termwise proof on products of the block projections costs at most $C^r$ on joint inputs for a fixed $C$. The second trace of $\Phi_W(I)$ has exponent $c$. The last block gives $2q-gl=c$, and the other two give $h+gj/2<c$. In particular each required fourth contact uses the **same** source block carrying the full second exponent. The direct coupling upper
$\operatorname{Tr}P'_j\Phi_W(P_h)\le O(1)n_h^{1/2}(n'_j)^{3/4}$
is attained in exponent for both.

## The pressure pairing

At any one scale set $b_h=(1+c-h)/2$, $b_l=c-l$, and $p_i=e^{b_i W}$ for $i=h,l$. The positive pairing
$$
 I(E,F)=\sum_{i=h,l}\frac{p_i}{n_i}
     (\operatorname{Tr}P_i E)(\operatorname{Tr}P_i F)
$$
has a four-list realization by a vector with coefficients $\sqrt{p_i/n_i}$ on $(u,v,u,v)$ for each $u,v$ in block $i$. Its squared norm and the second trace of either one-side Gram have exponents $c,1+c$. Hence both bounds of RW180i (2) hold up to constant factors by Cauchy. Explicitly the fourth-norm product costs at most $\sum p_i n_i^{1/2}$ by Schatten Hölder on the two traces. The second-times-operator norm product has the same upper. For ranks with log divided by $W$ equal to $s,t$, each term divided by the product of second norms has log divided by $W$ at most
$$
 b_i-[(i-s)_++(i-t)_+]/2+O(1/W)\le q/3+(s+t)/12+O(1/W)
$$
by $b_i\le q/3+i/6$ and Cauchy on the smaller rank, giving RW180i (3) too. But $I(C_W,C_W)$ has exponent $q+(1+c)/2=2^a q$, exactly the doubled-square pressure budget. The $h$ block alone suffices. No clipping of that block can be justified just by the named estimates.

**Decision.** Drop this route unless one keeps the Wilson triangle's second leg and its shared geometry with the open square. The separate abstract pairing need not come from that triangle. The example tests saturation at the slow SH170i power. Even excluding it would allow the massless $n^{-3}$ density. A static binary factor changes no space-first density, yet doubles the invariant space if present in a total match. The physical-scale heat upper, nontrivial matched construction and unselected vacuum remain open.

Default-branch searches on Wilson corner entropy, Wilson pressure reflection and Wilson heat angular returned no files. The same open-PR queries gave one unrelated flavour consolidation title. For the matrix comparison see Jan Kochanowski, Omar Fawzi and Cambyse Rouzé, [§2, pp. 7–8 and Theorem 1.5](https://arxiv.org/pdf/2507.08358#page=8). The classical measurement construction motivates the control. Their finite-dimensional algorithm in that theorem requires output order at most two and input order at least two. Our output order is four. No algorithm or norm bound imported.

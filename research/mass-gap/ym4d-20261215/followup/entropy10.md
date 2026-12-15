# Escape of thermal weight at a first crossing

OpenAI Codex compactness worker, 15 December 2026. This tests the strategy of selecting a coupling at a first crossing of [the short neutral test](joint9.md). The following local model is outside the Wilson class. It has a strictly positive kernel, nonnegative transfer spectrum, integer multiplicities, an isotropic action and a simple Perron vector. It shows why a compactness argument needs additional input. Its spins are countable, the parameter dependence differs from Wilson's and the center acts trivially.

## A sufficient two-scale bound

Use $M_0=1+\theta$ as in [plateau9](plateau9.md). For even $n,u$ with $8\le u<n$, assume $\theta(u;n^3)=1/4$ and $M_0(u/2;(n/2)^3)\le B$ at the **same** coupling. Then
$$
 M_0(u/2;n^3)\le (8B)^{[2/(1-u/n)]^3}=:H,\qquad
 \theta(2u;n^3)\ge 4^{-3}H^{-2}.                              \tag{E10.1}
$$
Indeed $M_0\le M\le8M_0$ in the Wilson model. For ordinary traces hold two spectators fixed, write $g(i,j)=\log M(i;j)$ and use the bulk correction $\kappa$ of plateau9. Crossing gives $(j-i)\kappa(i)\le g(i,j)$ for $j>i$. At $h\ge j$ one has
$g(i,h)+i\kappa(h)\le (h/j)(g(i,j)+i\kappa(j))$
by powering the crossed trace. This gives $g(i,h)\le h g(i,j)/(j-i)$ as in the pinned (105). Apply it on the three axes. Finally $u$ is the convex combination of $u/2,2u$ with weights $2/3,1/3$, so log convexity of the **excited** sum gives the second estimate. The largest excited neutral eigenvalue $p$ then satisfies $p^u\ge4\theta(2u)$, furnishing a finite-volume upper energy bound. A surviving eigenvector need not be a local excitation on larger volumes.

## A model with divergent entropy

Take even $n\to\infty$, $u/n\to\eta$ for any fixed $0<\eta<1$, with $u$ even. Use $V=un^3$. On every site of the periodic four-dimensional lattice put a spin $k=0,1,2,\ldots$ with counting measure. At $\beta\ge0$ let
$$
 a=e^{-\beta},\quad d=e^{-64(1+\beta)},\qquad
 w_0=1,\quad w_k=\exp(-a-a^2 k^2)\quad (k\ge1).
$$
Multiply these site weights and the edge factors $1$ for agreement, $d$ for disagreement. The same spatial volume $n^3$ is used for time lengths $P$ ranging from $u/2$ to infinity. Write $Z_P$ for the partition sum, $\lambda$ for the top transfer eigenvalue and $\theta(P)=Z_P/\lambda^P-1$.

The symmetric transfer sandwiches the product of temporal edge matrices between square roots of the within-layer weights. It is positive semidefinite on every finite truncation since the edge matrix there is $(1-d)I+d\mathbf 1\mathbf 1^T$. Its entries are square summable by the summable site weights, the positive diagonal sum is finite, and every entry is positive. This gives a compact positive trace class operator with simple top by the absolute-value Rayleigh argument. It depends continuously in Hilbert–Schmidt norm on compact parameter intervals by domination there. The trace is $Z_P$ for the powers used. In particular $\lambda\ge1$ by the all-zero entry, and $\theta(P)$ is continuous for $P\ge2$.

First set $d=0$ as a comparison. Only constants contribute, $\lambda=1$, and at volume $v=Pn^3$ the excited sum is
$$
 H_v(a)=e^{-av}\sum_{k\ge1}e^{-a^2 v k^2}.
$$
This is increasing with $\beta$. At $a=c\log V/V$ the sum before multiplication by $e^{-aV}$ lies between $\sqrt\pi/(2a\sqrt V)-1$ and $\sqrt\pi/(2a\sqrt V)$ by integration. Thus $H_V\to0$ for $c=1$ and $H_V\to\infty$ for $c=1/4$. At every crossing in this window $aV\to\infty$ and
$$
 H_{2V}\le e^{-aV}H_V,\qquad H_{V/2}\ge e^{aV/2}H_V.
$$
Even with monotone individual eigenvalues this permits complete escape of the short-time weight. We next prove it for the strictly positive local model.

## High parameter comparison

Put $S=\sum_{k\ge1}e^{-a^2 k^2}\le1/a$. Deleting $r$ disagreeing edges leaves at most $r+1$ components, each constant. Summing over deletions and overcounting assignments bounds the excess over constant configurations by
$$
 0\le Z_P-1-H_v\le (1+S)\big[(1+d(1+S))^{4v}-1\big].
$$
Also $\lambda\le (1+d(1+S))^{4n^3}$ by taking long roots of the analogous bound including zero deletions. For $\beta\ge(\log u)/2$ and $P=u/2,u,2u$ we have $v=O_\eta(u^4)$ and $vd(1+S)^2=O_\eta(u^{-27})$. As $H_v\le S$, it follows uniformly that
$$
                    \theta(P)= H_v + o(1).                      \tag{E10.2}
$$
Controlling the Perron normalization separately matters for such a comparison.

## Excluding an earlier crossing

For $0\le\beta\le(\log u)/2$ we have $a\ge u^{-1/2}$. We give a short convergence proof to handle the many possible defects. Use $P\ge u$ and let polymers be connected sets of nonzero spins. Their activities $w(A)$ sum all positive spin assignments inside $A$ with internal edge factors and a factor $d$ on every boundary edge. Two polymers are incompatible if overlapping or adjacent. The partition polynomial $Z_P(z)$ sums products of $w(A)z^{|A|}$ over compatible collections, evaluated at $z=1$ for the physical sum. If $s=|A|$ and $b$ counts boundary edges, internal deletions as above give
$$
 w(A)\le S d^b e^{-as}(1+d S)^{4s}.
$$
For each root there are at most $\binom{s+b}{b}$ sets of size $s$ with boundary $b$. Explore from that root by processing edges in a fixed order, skipping edges with both endpoints already in the set. Add a new vertex for a yes answer and do not add it on a no. There are $s-1$ yes answers and $b$ no answers, and the sequence determines the set. A no edge is processed only once.

Take $h=a/100$, $|z|\le e^{a/4}$. Uniformly over roots,
$$
         \sum_{A\ni x} w(A)|z|^{|A|}e^{9h|A|}\le h/2.            \tag{E10.3}
$$
Indeed $4dS\le a/20$, so the non-boundary part including the two exponential allowances costs at most $S e^{-as/2}$. For $b\ge1$ the boundary sum is at most
$(1-d)^{-s-1}-1\le d(s+1)(1-d)^{-s-2}$.
Using $2d\le a/4$ gives a total at most
$2Sd\sum_{s\ge1}(s+1)e^{-as/4}\le256d/a^3<h/4$,
by $1-e^{-a/4}\ge a/8$. For $b=0$ the whole torus contributes at most $S e^{-av/2}<h/4$ uniformly for sufficiently large $u$.

For any subset $B$ let $Z_B$ restrict the polymers to subsets of $B$, keeping the same activities. Inductively $Z_B/Z_{B\setminus\{x\}}$ differs from one by at most $h/2$ for any $x\in B$. Indeed terms using $x$ choose a unique polymer $A\ni x$ then delete its closed neighborhood of at most $9s$ vertices. The remaining ratio to the partition function on $B\setminus\{x\}$ costs at most $(1-h/2)^{-9s}\le e^{9hs}$ by the induction hypothesis. Apply (E10.3). This proves nonvanishing and bounds the analytic logarithm normalized at zero by $h v$ by multiplying the one-vertex ratios and summing their logarithms.

The coefficients of $v^{-1}\log Z_P(z)$ of orders $j<u/2$ are identical for all $P\ge u$ with the same spatial torus. To see this, introduce separate variables for the polymers before specializing. A monomial can enter the logarithm only if its distinct polymers form a connected incompatibility graph. Otherwise the restricted generating polynomial factors over graph components and its logarithm is additive. Their union is connected with size at most $j$. Distribute the coefficient equally over its union sites, and count at a fixed site by translation invariance. The union lies in a ball of radius $j-1$ there. This ball and all edges among its vertices have the same time geometry for all $P\ge u$. Boundary counts are determined by degree and internal edges. This proves equality, including terms with repeated polymers.

By Cauchy's estimate the remaining coefficients at order $j$ have modulus at most $h e^{-aj/4}$. Compare $P=u$ with the limit $P\to\infty$ at the same coupling and spatial side, whose log density is $n^{-3}\log\lambda$. At $z=1$ this gives
$$
     0\le\log(1+\theta(u))\le 2Vh e^{-au/8}/(1-e^{-a/4})=o(1)
$$
uniformly since $au\ge\sqrt u$. This excludes every low-parameter crossing.

## Result and limitation

By continuity, the **first** $\beta$ with $\theta(u)=1/4$ lies between $a=\log V/V$ and $a=(\log V)/(4V)$ for all sufficiently large $n$, by (E10.2) and the low-parameter estimate. Hence $H_V=1/4+o(1)$ and
$$
              \theta(2u)\to0,\qquad \theta(u/2)\to\infty .
$$
The scaled energy of every excitation diverges since $p^{2u}\le\theta(2u)$ for every excited normalized eigenvalue $p$. Thus first crossing, locality, positive transfer in all axes and the neutral propagation test alone cannot ensure a finite upper energy at the crossing. A Wilson-specific bound on the earlier heat count, or a route using a directly controlled observable, is needed. This example makes no claim about compact Lie-group Wilson kernels. The [diagnostics](entropy10.py) check the counting and the transfer normalization in small controls.

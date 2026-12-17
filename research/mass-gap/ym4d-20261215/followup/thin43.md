# AT43. Narrow detours and the short side of a rectangle

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, spread43. Working proof using [FC43](fancheck43.md), [YS43](yshift43.md), the path construction and derivative estimate of [SP43 §3](spread43.md) and the winding comparison [FW43](fan43.md). It replaces the rectangle iteration of SP43 §§2,4,5. Only one long path is averaged per side inside the iteration. In particular there are no block-period divisibility conditions, auxiliary lifted returns, or bounded heat assumptions.

## 1. Statement

Use the ordinary periodic four-dimensional Wilson SU(2) law with isotropic action $\beta\sum_p(1-\operatorname{Re}U_p)$, probability Haar and half trace. Assume three spatial sides all have the same even length $n\ge4$, and let the fourth side $u\ge4$ be arbitrary. Put $L=\log(2\beta)$, $\beta\ge2$. For every fixed nonnegative integer $k$ and $q>0$ there exists $C_{k,q}$ such that for every spatial coordinate rectangle with integer sides
$$
                         1\le l\le b\le\min(n/4,\beta)
$$
and holonomy $W$,
$$
 \Pr\left\{|1-W|> C_{k,q} L^{k+3}
                 \sqrt{b/\beta}\ l^{1/(2k+2)}\right\}
                      \le \beta^{-q}.                             \tag{1}
$$
This is a per-rectangle bound, uniform in its placement and the periods. It also holds on the stationary cylinder by taking the fourth period to infinity for each fixed $n,\beta$. The claim concerns a chord upper bound. It does not give a Wilson perimeter law at fixed coupling.

Consequently for every fixed $0<\epsilon<1$ and every sequence $n,\beta\to\infty$ with even $n\le\beta^{2-\epsilon}$ the trial space and all-wait conclusions of FW43 (10) hold with
$$
 w=\lfloor\min(n/8,\beta^{1-\epsilon/2})\rfloor,\qquad
 D_*=\exp[C_\epsilon(n/w)\log(2w)/\beta]-1,\qquad d_*=2304D_*/n .
                                                                    \tag{2}
$$
In particular $\liminf Z_{n/2}\ge8$ with all seven nontrivial electric sectors present as trial directions independently of the size of the heat. This does not bound the bottom of the local neutral theory from below.

## 2. A single short spread on a long side

Call the long axis $x$, the short axis $y$ and the remaining spatial axis $z$. For an integer $1\le s\le l$, take a path over the whole interval $[0,b]$ in $x$. Let $D$ be the largest power of two at most $\min(s,b/2)$ when $b\ge2$, so $D\asymp s$. Use the SP43 §3 construction with precisely this $D$. Start at zero height in $z$. At each dyadic distance $d=1,2,4,\ldots,D/2$ from the left endpoint, choose the jump column uniformly in $d,\ldots,2d-1$. Change there from height $h_d$ to $h_{2d}$, with independent uniform $h_i$ on $0,\ldots,i-1$ and all choices of columns independent of those heights and of each other. Keep the *same* height $h_D$ from column $D$ to column $b-D$. Reflect the first part in the midpoint to finish at zero. For $b=1$ use the straight line. The exact path average $Y$ has norm at most one without normalization. All these paths have length $O(b)$ with distinct links. Their unoriented edge weights obey
$$
       \sum_e p_e^2 \le C\big(\log(2s)+b/s\big)\le C (b/s)L.      \tag{3}
$$
Indeed the two ends cost $O(\log(2s))$ by SP43 (4). Each horizontal column in the middle has $D$ equiprobable heights. The long central run has only one height for each path, so independence between columns is neither used nor true.

Apply the reasoning of YS43 to a coordinate $F$ of this single $Y$ displaced by $l$ in $y$. The random set $S$ in YS43 (2) is just one sampled path. Its size is $O(b)$, the sum of squared inclusion probabilities satisfies (3), and each derivative list costs at most the probability that all required links occur, since a path uses each link at most once. Repeated differentiation on a link vanishes. The subgroup invariance at the two endpoints holds. The changed parameters in YS43 (3)–(4) are
$$
       t=\frac1L\sqrt{\frac{\beta s}{b l}},\qquad
       J=\lceil A(t+L)\rceil,\qquad
       d=C\big(\beta^{-12}+t^2 (b/s)L/\beta\big).
$$
If $t<L$ the threshold below exceeds two for large enough constant. Otherwise $J=O(t)$, and the same differentiated Taylor estimate applies since $t^2 b/\beta=s/(l L^2)\le L^{-2}$. Also $ld\le C$ since $l\le\beta$. These are precisely the two bounds needed for the nonempty contraction sum and the circle exponent in YS43. Its closing comparison at threshold $L^2/t$ per coordinate gives in $y$ temporal gauge
$$
 \Pr\left\{|Y_l-Y_0|>C L^3\sqrt{b l/(s\beta)}\right\}
                       \le C e^{-cL^2}.                            \tag{4}
$$
The endpoints can equally be joined by the two original $y$ rails. All constants here are independent of $n,u$. Using $s\le l$ matters in the differentiated Taylor bound.

## 3. Iteration on the short side

At $k=0$ use FC43 (1) in the spatial direction $y$, with the straight open path of length $b\le\beta$. This proves (1), with more logarithmic slack than needed. Assume (1) at $k$ and put
$$
 \gamma=\frac1{2k+2},\qquad
              s=\lfloor l^{1/(1+2\gamma)}\rfloor .
$$
Let $A$ denote the original straight product. Every path from §2 differs from $A$ by the sum in the triangle inequality of at most $C L$ rectangular chords in the $xz$ plane. Indeed descend to zero at the end of each horizontal run and ascend from zero at the start of the next. Adjacent vertical edges retrace to give exactly the prescribed vertical change. Each excursion compares to its straight base by a single rectangle. Runs at height zero cost nothing. Each resulting rectangle has longer side at most $b$ and shorter side at most $s$, even for runs shorter than their height.

At each of the two $y$ positions all such rectangles are determined by two horizontal endpoints and a height between zero and $s$, hence at most $2(b+1)^2(s+1)$ choices in total. Use the preceding assertion at $q+10$ and a union bound. Its uniformity over the spatial axes allows the exchange of $y$ with $z$. With failure probability at most $C\beta^{-q-7}$ we obtain simultaneously for $j=0,l$,
$$
              |A_j-Y_j|\le C_{k,q} L^{k+4}\sqrt{b/\beta}\ s^\gamma .
$$
The simultaneous estimate covers *all* paths, including a number of possible turn lists larger than any fixed polynomial. The rectangular chord events are invariant under gauge changes. Thus we may use them in the gauge of (4) and telescope $A_l,Y_l,Y_0,A_0$. The chord $|A_l-A_0|$ is the target in (1). Finally
$$
        s^\gamma\le l^{\gamma/(1+2\gamma)},\qquad
        \sqrt{l/s}\le\sqrt2\,l^{\gamma/(1+2\gamma)},\qquad
        \frac{\gamma}{1+2\gamma}=\frac1{2k+4}.
$$
This proves the next assertion for all sufficiently large $\beta$. Increase the constant over any bounded initial range using $|1-W|\le2$. The tail on the infinite-time cylinder follows, for example, by weak convergence at fixed spatial size and the open strict-threshold event. No growing choice of $k$ has been made.

## 4. Windings

In the actual winding trial use the full-width path on each block from SP43 §3. Take the width $w$ in (2). Choose fixed $k$ with
$$
        (1-\epsilon/2)\left(\tfrac12+\tfrac1{2k+2}\right)<\tfrac12.
$$
Then (1) bounds the chords of all rectangles with sides at most $2w$ required by the horizontal runs by $O_\epsilon(\beta^{-c_\epsilon})$ including all logarithmic losses, for some $c_\epsilon>0$. We can use a smaller positive $c_\epsilon$ after summing over runs. Only a polynomial in $\beta$ of such rectangles is needed on the spatial slice since $n\le\beta^{2-\epsilon}$. Thus the exception costs any prescribed inverse power by making $q$ large. Choose the fixed normalization order $p$ in SP43 §3 so $(n/w)\beta^{-2p c_\epsilon}=o(1)$. Telescoping gives the comparison of polynomial and unit windings in the stationary law directly. Formula SP43 (5) gives exactly the derivative price $D_*$ in (2), with $D_*\log n=o(1)$. Use the uniform two-period infrared sum in the last variant of FW43 and its reflected product argument. This proves (2) and its stated consequences. None of these steps takes a thermal trace floor in one charge as an assumption on another.

The geometry and exact powers are tested in [thin43.py](thin43.py) with [output](THIN43.txt). The source searches and attributions are those of FC43, YS43 and SP43. This is a working argument without independent or formal verification. At a side of order $\beta^2$ the present derivative bound with sublinear $w$ no longer gives a small cost. No conclusion on that endpoint follows.

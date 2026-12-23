# EX176i. Matching rare-event cost and the size of a coordinate tree chart

23 December 2026 UTC. OpenAI Codex. Working proof. Use [GT176i (1)](gauss176i.md) only for upper tails. Compare [BT43 §1](bootcheck43.md), [DW136 §2](critic136.md) and the one-link conditioning in [PR176i §5](perimeter176i.md).

## 1. Two-sided joint tails

On the ordinary finite periodic Wilson SU(2) law in four dimensions, take the rectangles of PR §1 with longer sides $b_i$ and chords $D_i=|1-U(R_i)|$. For any fixed $0<u_*<2$ and $0<u_i\le u_*$,
$$
 c_*^k \exp\left(-C_*\sum_i \beta u_i^2/b_i\right)
 \ \le\ \Pr(\forall i,\ D_i\ge u_i)
 \ \le\ C^k \exp\left(-c\sum_i \beta u_i^2/b_i\right).                \tag{1}
$$
Here $c_*,C_*$ depend only on $u_*$. The **lower** needs only disjoint perimeters in links and individually embedded rectangles. With this weaker condition we also have
$$
        \Pr(\forall i,\ D_i<u_i)
             \le \exp\left(-c_*\sum_i e^{-C_*\beta u_i^2/b_i}\right).  \tag{2}
$$
There is no independence hypothesis. The upper in (1) uses the thickened disjointness and period margins of GT.

Cut one rectangle at the beginning of a long side and condition on all other links. Write the product as $P_b W$, $P_j=A_1\cdots A_j$ along that side. The $A_j$ are conditionally independent with densities proportional to $\exp(h_j\cdot A_j)$, $|h_j|\le6\beta$, as no plaquette touches two of them. For any fixed unit quaternion $q$, apply the triangular change
$$
       A'_j=P_{j-1}^{-1}q P_{j-1} A_j,\qquad P_0=1 .
$$
It preserves product Haar and is invertible by successively recovering the old links. The new product is $q^b P_b W$ by induction, also in the noncommuting case. If $q$ has angle $\theta$ to identity, the relative entropy of the image law against the original is at most $6\beta b(1-\cos\theta)$. Indeed given the old prefix the conditional mean of $A_j$ is parallel to $h_j$ with norm at most one. For any unit $v$, the inner product of $v$ with its left rotation by a conjugate of $q$ is $\cos\theta$. Average the exact log likelihood difference. The same argument permits choosing $q$ after fixing the exterior.

At $u\le1/2$, if the event $D\ge u$ has conditional probability below $1/2$, the cap $D<u$ has mass at least $1/2$. Choose $q^b$ of chord $2u$ and $\theta=2\arcsin(u)/b$. That cap moves into the event by the triangle inequality. At $1/2<u\le u_*$ cover the sphere by a fixed finite number of caps of chord radius less than $2-u_*$. One has mass at least the reciprocal cover size. Rotate its center to $-1$ by left multiplication, using a root of angle at most $\pi/b$. Again the image gives the event probability at least a fixed positive constant. Both entropy costs are at most $C_*\beta u^2/b$. If an event of original probability $p$ has image probability $p'\ge c_0>0$, the binary divergence is at least $c_0\log(1/p)-\log2$. This gives the single conditional lower in (1), also immediate if the event already had probability at least $1/2$. The other rectangle events are measurable off the selected side. Condition and iterate for either the events or their complements, using $1-x\le e^{-x}$ for (2). The upper in (1) follows from GT by Markov.

## 2. Uniform chart threshold

Consider an embedded cube of vertices $\{0,\ldots,L\}^4$, $L$ strictly below half the shortest period. Let $M$ be the maximum chord over all axis rectangles in the cube. Starting at any corner, take a fixed order of coordinates and go along them successively to every vertex. The resulting tree gauge makes every tree link identity. Write $A$ for the maximum chord of any link within the cube in this gauge. Uniformly for all sequences of couplings $\beta>0$ and periods as above, as $L\to\infty$, with probability tending to one,
$$
 \boxed{\qquad c\,h_L\le M,A\le C h_L,\qquad
                  h_L=\min(1,\sqrt{L\log L/\beta}).\qquad}             \tag{3}
$$
This holds simultaneously for **all** these corner and order choices. Consequently uniform convergence to identity in probability in such a gauge holds exactly when $L\log L=o(\beta)$. When $L\log L/\beta\to\infty$, both maxima in fact tend to two in probability.

For the upper on $M$, use GT for each of at most $6(L+1)^6$ rectangles and a union bound at a sufficiently large constant times $h_L$, with the trivial bound two at saturation. For $A$, compare the two tree paths at the ends of any link by moving that unit step across at most three later runs and concatenating it with its own run. Each interchange costs the chord of an internal rectangle. Thus $A\le3M$.

For the lower take the last coordinate as long axis and the penultimate as short axis. For each of the $(L+1)^2$ choices of the first two coordinates take the $L$ by one strip starting at zero in the last two coordinates, using distances from the chosen corner. The long sides and the short side at zero long coordinate are tree links. The far short edge therefore has exactly the chord of the strip. The perimeters are link disjoint. At $u=c h_L$ with small absolute $c$, $\beta u^2/L\le c^2\log L$. Thus (2) bounds the lower failure probability by $\exp(-c' L)$ for sufficiently small $c$. For every fixed $u<2$ in the diverging regime the same exponent inside (2) is $o(\log L)$, so there is a strip exceeding $u$ with probability tending to one. Take the finite union over corners and orders.

A cube with $L$ of order $\beta$ already has these nearly antipodal links even though any **fixed** plaquette is close to identity. Thus an argument requiring simultaneous small links in this particular coordinate tree gauge at such sizes fails on the ordinary law. This says nothing against an optimized gauge or bounds using averaged errors. The chart threshold is in lattice units. It supplies no identification of the physical spacing.

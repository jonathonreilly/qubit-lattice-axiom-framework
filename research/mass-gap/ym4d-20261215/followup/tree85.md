# HT85. Charging the logarithm to just three spatial windings

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof pending independent review.

In the notation of [CT85](transport85.md) and [PS83 §2](past83.md), at **every** $\beta>0$ the actual circle satisfies
$$
 \boxed{\begin{aligned}
  I_1-I_d&\le C N+C\log(1+\min(\beta,d^2)),\\
  \max(\delta,\delta_-)&\le\frac C d
       \left(1+\frac{\log(1+\min(\beta,d^2))}{N}\right),\\
  \frac{j(0)}{\beta}&\le C\sqrt{\frac1d
       \left(1+\frac{\log(1+\min(\beta,d^2))}{N}\right)} .
 \end{aligned}}                                                    \tag{1}
$$
Here $I_i=I(X;X_i)$ and $N=3s^3$. Only the first bound needs proof by PS83 (2) and the flow in FL64. For $\beta<2$ use FL64 directly. In particular in the spatial-first limit the logarithm of the period in CT85 disappears. The same holds simultaneously at any sizes with $\log(1+\min(\beta,d^2))\le N$.

## 1. One transported root and a spatial tree

As in CT85 bound the difference by $I(X;X_1\mid Y)$. At just the spatial origin in row zero use a frame change making the **product** of the $d$ temporal links from there to $Y$ equal to identity. This changes only links incident to that vertex. The removed product has independent Haar law by changing the first temporal link to the product while keeping the others, and changing all the affected remaining links by invariance. The transformed first temporal link is determined by the other $d-1$ on that line. Rows $X_1,Y$ stay fixed. The original $X$ can be obtained by an independent random change at its root.

Now put a deterministic spanning tree of the open spatial cube in this row to identity, keeping the root fixed. These vertex frames too become independent Haar variables on the transformed law. Indeed the tree change acts on the incident temporal links at the nonroot vertices and preserves the single product constraint. Write $Q$ for the remaining $m=N-s^3+1$ spatial links in that gauge. By data processing,
$$
            I(X;X_1\mid Y)\le H(Q\mid Y)-H(Q\mid X_1,Y).
$$
Conditioning $Q$ on the whole remaining field, the determined temporal link is fixed, and the original local action has Hessian on these $m$ links bounded by $C\beta$ in operator norm. CT85 §1 therefore gives $H(Q\mid X_1,Y)\ge -m(C+\tfrac32\log\beta)$.

## 2. A tree with bounded average logarithmic cost

Use intersections of the open cube of vertices with nested aligned dyadic cubes, starting at side one and doubling up to a single enclosing cube. Within every parent join the existing nonempty child trees by adjacent grid edges according to a spanning tree of their adjacency graph. That graph is connected by rectangularity. The resulting tree restricts to a connected tree on every cell.

For an ordinary nonwrap edge whose ends first belong to one cell of side $2^j$, the closing tree path remains in that cell and uses at most $2^{3j}$ edges. The based loop includes a conjugating common prefix which does not affect its chord to identity. Sort its steps by at most $C2^{6j}$ plaquette interchanges and cancel inverse steps. With $q_e$ its coordinate,
$$
              \beta E|q_e-1|^2\le C2^{12j}
$$
by [H17.3](heat17.md). At most $C s^3/2^j$ edges first join at that level since they cross a child grid boundary. Thus the sum of the logarithms of the indicated length factors is $O(s^3)$ using $\sum j2^{-j}<\infty$.

For the $3s^2$ wrap links take one representative $G_i$ per orientation, at the axis through the origin. Every other wrap in that orientation has $\beta E|q_e-G_i|^2\le C s^{12}$. Indeed the two based paths have identical displacement in the lift and length $O(s^3)$, so their difference sorts in $O(s^6)$ swaps. Each representative itself differs by the same cost from the straight axis winding based at zero in the transformed row. The latter compares to the straight winding $Y_i$ at the given row $Y$ via the $sd$ temporal faces in their strip. The transporting product at the base is identity by construction. Hence
$$
               \beta E|G_i-Y_i|^2\le C(s^{12}+s^2d^2).
$$
All these chord estimates use only the original measure, including when the frame changes depend on the configuration.

## 3. Conditional entropy

For any one quaternion $q$ with given centre $v$ and $E|q-v|^2\le A^2/\beta$, $A\ge1$, its conditional entropy given that centre is at most
$$
             \min\{0,C+3\log A-\tfrac32\log\beta\}
$$
by the trial density of CT85. Sum by the chain rule, taking representatives before other wraps. Ordinary edges cost $-\tfrac32\log\beta$ each plus the summable logarithms and constants. Nonrepresentative wraps add $O(s^2\log(2s))$ beyond this same leading term. For the three representatives use $A=C s^6(1+d)$ and the minimum with zero. Subtract the earlier lower on the conditional entropy. All logarithms of $\beta$ cancel except for at most three of the minima, whose excess over the leading term is bounded by $C\log(2s)+C\log(1+\min(\beta,d^2))$ each. This proves (1). The power $d^{-1/2}$ at the force endpoint is still insufficient for the positive physical rate.

# AR92. One empty arc pays for both noisy cuts

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument after [MG91](margins91.md) and [SL91](slab91.md), independent check open.

## 1. The finite statement

Use the ordinary four-dimensional isotropic Wilson SU(2) torus with probability Haar, log weight $\beta>0$ times each plaquette half trace, spatial side $l\ge8$ even, $V=l^3$. Use the full symmetric positive transfer with time links integrated, normalized to operator norm one, $R$. Write $G_j=\log\operatorname{Tr} R^j$. Use an even time period $n$. Keep one segment between two spatial rows $A,D$, leaving its complement of length $g\ge2$ unobserved. On the retained segment in that order take two strips with displays $B,C$ and an empty gap of length $h\ge2$ between the strips. There can be arbitrary unused margins including zero at $A,D$. A strip of length $w+1$, $w\ge1$, reads the $w$ internal spatial rows and all its time links through independent channels. Endpoint spatial links are excluded.

Integrate each strip conditional on the display using the Haar reference as in SL91 §2. In the log of the resulting positive kernel let $D_i$ bound the absolute four-term mixed difference between any two choices of each boundary row, for $i=B,C$. Write $d_i=E D_i/V$, with expectation under the **actual** circle. Then
$$
 \boxed{\
 I(A;C,D\mid B)+I(B;D\mid C)
       \le G_g-G_n+V(d_B+d_C).\
 }                                                               \tag{1}
$$
Consequently a **single** observation per group suffices for
$$
 2G_n-G_g-V(d_B+d_C)\ \le I(B;C)\le G_h+G_g-G_n .                 \tag{2}
$$
The lower also holds with $2G_n-G_g$ replaced by $I(A;D)-(G_g-G_n)$. For SL91 take $d_i\le36\pi\beta\lambda^{w_i}$ with $\lambda\le1/2$. For disclosed holes of probability $1/36$, §3 below gives $d_i\le(7/15)\beta\,18^{1-w_i}$ directly. No dependence on a continuum construction or on an infinite-volume Markov property.

## 2. One joint comparison

Keep all the links of the retained segment. The integrated return kernel from $D$ to $A$ is $R^g$ with the same half weights on spatial ends as on the retained path. Positivity gives
$$
 R^g(x,y)\le u(x)u(y),\qquad u(x)=\sqrt{R^g(x,x)} .
$$
For even $g$ use the two half kernels. For odd $g$ apply Cauchy–Schwarz for the middle positive operator. Replace the return kernel by this upper bound and normalize to make a law $Q$. Its unnormalized mass satisfies
$$
 e^{G_n}\le M=\langle u,R^{n-g}u\rangle\le \|u\|_2^2=e^{G_g}.
$$
The original law $P$ has log density relative to $Q$ bounded above by $\log M-G_n$. Attaching the channels and projecting onto $A,B,C,D$ preserves the density bound. In particular the random flags have their original distribution under $P$.

In $Q$, conditional on $B=b$, all dependence of the left segment up to the first strip on the remaining right segment is through the first integrated kernel. Any two fixed right configurations give left conditional densities whose ratio is at most $e^{D_B}$ pointwise. Indeed before normalizing, the oscillation of the log ratio on the left is at most $D_B$. Averaging over pairs of right configurations and projecting the left preserves this comparison, including for randomized coarsenings on the right. Thus
$$
 q(a\mid b,c,d)\le e^{D_B}q(a\mid b),\qquad
 q(d\mid b,c)\le e^{D_C}q(d\mid c)
$$
where the second application is from the other end. All estimates use bounds depending only on the respective display. Relative to the trial law $q(b,c)q(a\mid b)q(d\mid c)$ the divergence of $P$ is therefore at most the right side of (1). The product with the corresponding three **true** factors minimizes this divergence, by subtracting the three marginal or mean conditional divergences. At that product the divergence is exactly the left side of (1). This saves paying the return cost twice. Similarly, with just one cut, the conditional information of the entire two outside pieces given its display is at most $G_g-G_n+Vd_B$.

The chain rule gives $I(A;D)\le I(B;C)+I(A;D\mid B)+I(B;D\mid C)$. For the lower on $I(A;D)$, the joint row density is $e^{-G_n}R^g(x,y)R^{n-g}(x,y)$. The geometric mean of the two kernels is pointwise bounded by their arithmetic mean. Each kernel has operator norm one, hence the affinity with any product of two probability densities is at most $e^{-G_n/2}$. Use the product of the marginals and Jensen to obtain $I(A;D)\ge G_n$.

For the upper in (2) include both exterior margins in the two retained pieces. Bound both empty kernels by the corresponding diagonal products. Each remaining piece has mass at most $\exp((G_h+G_g)/2)$ by Cauchy–Schwarz and the norm bound. Normalizing the pieces separately bounds divergence to a product by $G_h+G_g-G_n$. Project to $B,C$.

## 3. Disclosed holes, using the directions of the faces

Let each observed link be independently erased with probability $\epsilon$, and reveal the mask. It suffices to bound $D_i$ by $4\beta$ times the number of bottom spatial links whose first time face has an erased component reaching a terminal time face. Join two erased internal links when they share a face. Distinct components integrate separately. A bottom link with no connection contributes only a bottom factor in the mixed difference. For a connected link a change costs at most $2\beta$ in log weight on that one time face at either terminal value. Telescope over bottom links, dropping pure endpoint terms.

Here is an explicit path estimate. Give a link level $k$ equal to its later vertex time counted from the strip bottom. To reach a terminal time face a component must contain a spatial link of level $w$ since even a path to a time link at $w+1$ has to pass one. Start at a first time face $f_0$ of a specified bottom link. Take a shortest erased path from any of its three internal links to a spatial link of level $w$. Truncate at first hit. All links are distinct, so a path with $m$ links costs $\epsilon^m$. Consecutive joining faces differ, including the first join versus $f_0$, or the path shortens. The hit is through a time face from level $w-1$ to $w$, including an immediate hit for $w=1$.

Put $q=1/\epsilon$ and give spatial and temporal links weights $H_i=z^k$ and $cz^k$, respectively. Write $S_f=\sum_{i\in f} H_i$. On entering link $i$ through face $f$ use
$$
 W(f,i)=H_i-S_f/(q+3).
$$
For the counting bound extend the levels to the entire time line. Suppose $W>0$ and
$$
 (AH)_i:=\sum_{h\ni i}\sum_{j\in h,\ j\ne i}H_j
       \le(q+2+15/q)H_i .                                        \tag{3}
$$
Then
$$
 \sum_{h\ni i,\ h\ne f}\sum_{j\in h,\ j\ne i} W(h,j)
   ={q\over q+3}\big[(AH)_i+6H_i-S_f\big]-5H_i\le qW(f,i).
$$
This uses six faces per link, four links per face. Restricting the children to admissible unvisited links cannot increase the sum. Thus the sum of $\epsilon^m W$ on first hits is at most $\epsilon\sum_{i\in f_0,\ i\ \mathrm{internal}}W(f_0,i)$ by iterating on the finite tree. Paths sharing a prefix need no independence.

In units of $z^k$ the left sides of (3) are
$$
 12+z+z^{-1}+2c(1+z),\qquad 6(1+z^{-1})+6c .
$$
For $q=36$ take $z=18$, $c=1/5$. Both are strictly below the required respective multiples of $1,c$. A spatial face has sum $4z^k$ and a time face ending at $k$ has sum $(z^{-1}+1+2c)z^k$, giving $W>0$ also at the lower spatial link. With $\alpha=(z^{-1}+1+2c)/(q+3)$ every hit has weight $(1-\alpha)z^w$, and the initial sum before multiplying by $\epsilon$ is $(1+2c-3\alpha)z$. The union bound on the connection probability is therefore at most
$$
 \epsilon {1+2c-3\alpha\over1-\alpha}\,z^{1-w}
 \le {7\over180}\,18^{1-w}.
$$
Multiply by $3V\cdot4\beta$. This gives the announced $d_i$. More generally every $0<\epsilon<1/15$ permits some $z>1$ and an exponentially decreasing bound. At $c=z=1$, positivity and (3) are strict for $q>15$, so increase $z$ slightly. At zero erasure the interaction vanishes.

## 4. The two members in each group

In MG91 use $n=2L$ and two arcs of length $L$ from $A$ to $D$. Take the same two intervals on each, separated by $h\ge2$, with first and second readings $B,C$ on one and $B',C'$ on the other. Write $P_1=(B,B')$, $P_2=(C,C')$. The two empty gaps separating the groups each have length $h$, so the upper proof in §2 gives $I(P_1;P_2)\le2G_h-G_n$. In (2) for $B,C$ integrate the other arc completely, with $g=L$. In particular
$$
 0\le {I(P_1;P_2)-I(B;C)\over V}
 \le {2(G_h-G_n)+(G_L-G_n)\over V}+d_B+d_C .                     \tag{4}
$$
This controls the entire increase including information requiring both members. Fix $\beta,w$ and take space first, then $h,L$ to infinity through even sizes. The pressure differences per site vanish by [CP75](period75.md). For holes at $1/36$ the upper limit in (4) is at most $(14/15)\beta\,18^{1-w}$ at equal widths. Taking $w$ large afterwards recovers the same residual from **one** strip in each group. At fixed width (4) alone neither kills the error nor bounds the common signal by zero.

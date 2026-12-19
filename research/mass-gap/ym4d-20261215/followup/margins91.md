# MG91. Two separated pairs of observed strips on the ordinary Wilson circle

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument on [SL91](slab91.md) 5e3d8cd530 and [OP86](opposite86.md) (1). Independent check open.

Take the ordinary spatial torus of side $l\ge8$, period $2B$ with even $B$, and opposite spatial rows $A,C$. Use each of the two arcs from $A$ to $C$ in that orientation. On **each** arc take two disjoint strips of length $w+1$, the first closer to $A$ and the second closer to $C$. Inside each strip make the observations of SL91 with parameter $\lambda\le1/2$. Call the pair of first observations $P$, the pair of second observations $Q$. The four channels have independent randomizations. All margins may remain completely unobserved. For example take $B=8(w+1)$ and on each arc use intervals $[2,3]$ and $[5,6]$ in units of $w+1$.

Write $G_j=\log\operatorname{Tr} R^j$ with norm-one positive Wilson transfer $R$ as in OP86. Then
$$
 \boxed{\qquad
       G_{2B}/l^3 \le l^{-3} I(A;C)
                 \le l^{-3} I(P;Q)+144\pi\beta\,\lambda^w .
 \qquad}                                                          \tag{1}
$$
In particular at fixed coupling, after spatial volume first with these proportional margins, the lower limit of $I(P;Q)/l^3$ is at least the possible pressure residual. For independent erasure with probability $1/36$ per link in the four strips, the additive error in (1) is at most $144\pi\beta 2^{-w}$. No exact inner or outer rows are required in $I(P;Q)$.

## Why the margins do not add an error

For each of the first two cuts (one per arc), integrate out the strip interior conditional on its display in the reference of SL91 §2. What remains across it is a positive kernel in the two boundary rows. The log kernel has mixed oscillation bounded by (5) there. In the erased case the bound used before mask averaging is a function only of that cut's mask, obtained by counting the bottom links meeting a connecting component. Its mean is at most $36\pi\beta l^3\lambda^w$. Denote the two realized bounds by $D_1,D_2$.

On fixing $P$, one side now consists of the component of the unintegrated arc segments containing $A$, including both near boundaries. The other contains $C$ and the two entire second strips, including the far boundaries of the first cuts. Retain **all** remaining links, in particular all transports in the margins. The law has a product of two side weights times just the two kernels across the cuts. This follows by partitioning the Wilson faces, assigning endpoint spatial faces to the corresponding sides. There is no independent sampling of the internal boundary rows. The mixed oscillation between the two **whole sides** is at most $D_1+D_2$, because each kernel sees just a projection of either side. Hence the divergence to the product of these conditional side marginals is at most $D_1+D_2$ by the last argument of SL91 §2. Generate $Q$ on the second side and project to obtain
$$
           I(A;C,Q\mid P)\le 72\pi\beta l^3\lambda^w .
$$
In the reverse orientation use the cuts of $Q$ and retain the entire $P$ strips on the other side. This gives the same bound on $I(C;A,P\mid Q)$. Consequently
$$
 I(A;C)\le I(P;C)+I(A;C\mid P)
          \le I(P;Q)+ I(P;C\mid Q)+ I(A;C\mid P).
$$
These three bounds and the affinity lower of OP86 prove (1).

For clarity, the affinity lower uses the pointwise square of the kernel of $R^B$ divided by $\exp G_{2B}$ as the density of the pair. Integrating its square root against the product of the square roots of its marginal densities gives at most $e^{-G_{2B}/2}$ by the operator norm. Jensen gives the stated information lower bound. The period in this lower bound is $2B$ in lattice units. There is no bound here making $I(P;Q)/l^3$ small at a growing gap. Using the conditional estimate inside a strip to conclude that two strip displays are almost independent would assume the missing estimate.

# FU91. Recovering the relative tail with sparse, partially observed future rows

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof after 2528b7cbd. Independent review open.

Use the stationary Wilson law of [AT91](atoms91.md) and [two-slab][two] (708), (721)–(724), (1070)–(1074). Set $s=J_\eta(\infty)$, $d_r=J_\eta(r)-s$ for $r\ge2$. Here $p$ is probability **revealed**. Independently at each spatial site and each time reveal the three outgoing spatial links with probability $p$. Write $O_{p,j}$ for the mask and readings on row $j$, $O_p=O_{p,0}$. In one-site information and prediction formulas only, omit the triple $W$ at the origin in the starting mask. Let $C_p$ be the full relative exterior tail given that starting mask, $F_p=\mathcal L(W\mid C_p)$ and $k(p)=H(W\mid C_p)$ as in [LC77](local77.md). Conditional entropies and prediction errors average over the experiment. Statements of field equality below are for fixed masks.

For any infinite $T\subset\mathbb Z$, put $S=(T-T)\cap\mathbb N_{>0}$. For almost every $0<p<1$ and almost every realization of the independent masks,
$$
 \boxed{\qquad C_p=
       \bigcap_{R\ge1}\left(O_p\vee
                \bigvee_{j\in S,\ j\ge R} O_{p,j}\right).\qquad}      \tag{1}
$$
Use the unrestricted starting mask here. The same holds for the negative times alone. This improves the observation needed on the remote side of (1072) when arbitrarily many rows are allowed. They can have fixed positive erasure probability even as the distance grows. The earlier one-row estimate LC77 (1) leaves a loss at fixed noise. The statement here retains the entire starting observation.

## 1. Finite lists and the diagonal in the two reveal probabilities

Take $n\ge2$ distinct times from $T$ with gaps at least $r\ge2$ and let $U$ be their set of positive differences. For a remote reveal probability $q$ put $B_q=\bigvee_{u\in U}O_{q,u}$,
$b(p,q)=H(W\mid O_p,B_q)$, and $G_{p,q}=\mathcal L(W\mid O_p,B_q)$. Then
$$
\begin{split}
 \int_0^q (b(p,q)-k(p))_+\,dp &\le J_\eta(r)/n,\\
 \int_0^1 |b(p,p)-k(p)|\,dp
       &\le d_r+ m J_\eta(r)/n+36\beta/m,\\
 \int_0^1 E\|G_{p,p}-F_p\|_{\rm TV}^2\,dp
       &\le 2d_r+ m J_\eta(r)/n+36\beta/m                         \tag{2}
\end{split}
$$
for every positive integer $m$. In particular the last two bounds are $O_\beta(d_r+n^{-1/2})$. Equally spaced times need only $n-1$ remote rows. For general $T$ use at most $n(n-1)/2$. The proof takes spatial volume first.

Write $t_1<\cdots<t_n$ for the chosen times, $A=X_{t_1-r}$ for a **single common** full row and $Y_i=O_{q,t_i}$. With $\mathcal I$ denoting information per spatial site, the exact entropy chain in reverse order gives
$$
     \sum_{i=1}^n \mathcal I(A;Y_i\mid Y_{i+1},\ldots,Y_n)
          = \mathcal I(A;Y_1,\ldots,Y_n)\le J_\eta(r).             \tag{3}
$$
Indeed the entire row at $t_1$ screens $A$ from the readings. For clarity, all rate identities use the conditional entropy of a cube given the **whole** conditioning arrays, divided by its volume and passed to the limit. This equals the difference of joint and marginal cube entropy rates by the finite-enlargement tiling argument in (723). The same argument holds for masks by giving an erased symbol its own atom and using product Haar on the read sites. One may condition on the independent masks throughout. Thus the usual entropy chains hold for the rates and screening uses no Markov assumption on a finite spatial cube.

Expand the $i$th term of (3) by site priorities up to $q$ on that row. This gives
$$
 \int_0^q I\big(W; X_{t_1-r-t_i}\mid
                O_p, (O_{q,t_l-t_i})_{l>i}\big)\,dp.
$$
Indeed give independent uniform priorities at all sites of row $i$ and use the entropy chain in a cube, with the other rows always given. The priorities add no information beyond the mask in the total information. At priority $p$ the earlier readings have the independent $p$ law omitting that site. The two single-site entropies converge in spatial average by sandwiching between the whole earlier list and fixed neighborhoods in the interior. The Gibbs bounds put them in $[-36\beta,0]$. This argument needs independence between the masks of the different rows.

In the first entropy of this integrand adjoin all the remaining times in $U$ to lower it to $b(p,q)$. In the second, $O_p$ and the negative row already reveal $C_p$ by (1072), including under omission at zero for almost every $p<1$. Thus that entropy is at most $k(p)$. Every integrand is nonnegative and at least $b(p,q)-k(p)$. This proves the first bound in (2).

For the diagonal, $b(p,q)$ decreases weakly in both probabilities under coupled priorities, and $k$ is nonincreasing by nesting the exterior fields. For $p\ge 1/m$ use
$$
 b(p,p)-k(p)\le m\int_{p-1/m}^p (b(u,p)-k(u))_+\,du
                              +k(p-1/m)-k(p).
$$
The first term costs at most $m J_\eta(r)/n$. For $p<1/m$ use $b(p,p)\le0$. Adding this part to the integral of the $k$ differences costs at most $36\beta/m$ by cancellation, since $k\in[-36\beta,0]$.

Finally $b(p,p)$ and $k(p)$ are both at least
$$
       a_r(p)=H(W\mid O_p,X_r)
$$
almost everywhere, by screening and (1072). The priority identity just used gives
$$
   \int_0^1 (k-a_r)\,dp=J_\eta(r)-s=d_r .
$$
Use (1073) and (723) with the single exact row at $r$. This saves a second error term because every time in $U$ is positive. This bounds the negative part and proves the middle line of (2). For the last line compare both kernels to $\mathcal L(W\mid O_p,X_r,B_p)$, which equals the one without $B_p$ by screening. Both conditioning fields are included in this enlarged field. The sum of the two mean divergences from this common kernel is $b(p,p)+k(p)-2a_r(p)$. It bounds the expected squared TV distance by the binary divergence inequality and the squared triangle bound. Integrate, using the positive part estimate and twice the bound on $k-a_r$.

## 2. Passing to fields

Choose the finite lists with $n\to\infty$ and $r\to\infty$, thinning the sequence so the last bound in (2) is summable. Use a common family of independent priorities on all rows. Then for almost every $p$ and realization of the masks omitting zero, the conditional law estimates converge in mean squared TV over the field to $F_p$. For each fixed $R$ their data eventually belong to the field before intersection in (1). Hence $F_p$ is measurable in the intersection. That intersection is contained in $C_p$ since all the other observed times recede. We have equality of the single-site conditional laws.

For the unrestricted mask, translate this assertion to each missing site. It holds also after any finite additions to the starting mask by absolute continuity of the prescribed pattern for $0<p<1$. Both intersections commute with adding a fixed finite list of missing readings. For $C_p$ use (1074). For the right side of (1) the same proof applies, since none of the remote lists use the added sites at time zero. Make the finite list independent Haar by equivalence from the Gibbs rule, factor decreasing projections on products and return to the original law. The chain rule now gives equality of the projections of any finite tuple of starting links, by adjoining its previous missing entries one at a time. Both fields are contained in the starting row by (1070). Cylinder approximation proves (1).

Formula (1) still allows a relative tail larger than $O_p$. In particular it gives no interchange with the whole starting mask or exponential pressure upper.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md

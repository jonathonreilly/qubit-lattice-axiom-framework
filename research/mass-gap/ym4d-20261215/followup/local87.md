# LC87. Local approximation at fixed coupling and a necessary divergence

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof after ddd4ad893d, independent verification open.

Use [RV87](reverse87.md) on the stationary infinite Wilson law at any fixed positive finite coupling. The plane is $X$, the open forward half is $A$, $a$ is its score with the spatial half term, $m=E[a\mid X]$, $b=2m$. As in [EX86 (1)](excess86.md) use ordinary derivatives in invariant frames. At one base $o$ write
$$
      \|z\|_1^2=E|z|^2+\sum_j E\|D_j z\|_{\rm HS}^2 ,
$$
where $j$ runs over **all** spatial links of the plane. Two results hold.

* There are smooth plane cylinders $v$ approaching $m_o$ in $\|\cdot\|_1$.
* Let $D$ be any finite set of hidden forward links containing the first-step support at $o$. Retain $G_D=A\setminus D$, meaning all link readings outside $D$ in that half. Define
$$
       C_{D,oj}=\operatorname{Cov}(a_o,a_j\mid X,G_D),\qquad
       \Sigma_{oj}=\operatorname{Cov}(a_o,a_j\mid X).
$$
  Use the same $D$ for all $j$ of this row. If $\limsup_{t\downarrow0}T(t)>0$ in EX86 (6), then
$$
        \boxed{\qquad
        \inf_{D\supset B_R}\ \sum_j E\|C_{D,oj}\|_{\rm HS}^2
                                  \ \longrightarrow\ \infty .
                        \qquad}                                   \tag{1}
$$
  Here $B_R$ is the part of the radius-$R$ box in $A$. There is also a statement on the periodic spatial grids of [BC86 §2](cut86.md). Write $G$ for all the retained forward links, $C_{G,oj}=\operatorname{Cov}(a_o,a_j\mid X,G)$ and $[\ ]_l$ for the average over offsets of the grid of side $l$. Under the same positive-excess hypothesis
$$
 \begin{split}
      \left[\sum_j E\|C_{G,oj}\|_{\rm HS}^2\right]_l
                                       &\longrightarrow\infty,\\
      \left[\sum_j E\|E[C_{G,oj}\mid X]-\Sigma_{oj}\|_{\rm HS}^2\right]_l
                                       &\longrightarrow0 .          \tag{2}
 \end{split}
$$
  Thus any positive excess requires unbounded second moments of a **clean**, single-half, finite Gibbs covariance row. On the grids, averaging out the exterior first gives strong convergence. The divergence in (1) would also be necessary for a positive upper limit of $M(t)/t$ or $(s-r(t))/t^2$ by EX86. We have neither established nor excluded that divergence.

## 1. Smooth a prediction twice

Let $Y_\Lambda(u)$ heat a finite cube of plane links by time $u$, with no other observations. Start from
$$
              f_{\Lambda,u}(y)=E[b_o\mid Y_\Lambda(u)=y].
$$
For $u>0$ this is smooth by positivity of the finite heat kernel. For each small $t>0$ choose a cube large enough that the squared prediction error at $t$ is at most $C_\beta t$. This is possible by [PR75 (1)](predict75.md) and convergence of increasing projections. All earlier times have at most this error by data processing. By the first line of EX86 (8),
$$
            2\int_0^t E\|D f_{\Lambda,u}(Y_\Lambda(u))\|^2\,du
                            \le C_\beta t .
$$
Take $u\in[t/2,t]$ with derivative square at most $C_\beta$ after enlarging the constant. Put $w_t(X)=H_u f_{\Lambda,u}(X_\Lambda)$ with $H$ the product heat semigroup. By conditional Jensen,
$$
            E|w_t-b_o|^2\le C_\beta t,\qquad
            E\|D w_t\|^2\le C_\beta .
$$
For the second assertion use commutation of invariant derivatives with heat by taking increments on the right. This extra averaging returns the derivative bound to the original measure.

For completeness, bounded derivative arrays have weakly convergent subsequences in the Hilbert direct sum over the links. Each weak limit has to be $D b_o$. Test one derivative against any smooth cylinder and integrate by parts on the original law, using the bounded local full score. The value term converges strongly, and EX86 (1) identifies the derivative of the limit. Such tests on finitely many columns are dense. A weakly converging sequence in a Hilbert space has finite convex combinations of every tail converging in norm to the same limit. Otherwise separation of a closed convex hull from that limit contradicts weak convergence. Apply this to the joint array of values and derivatives and divide by two. This proves the first result.

## 2. An exact hidden constraint

Take $g_D=E[a_o\mid X,G_D]$. This is a smooth local function of the boundary and plane links by the finite Gibbs rule with all faces incident to $D$. It has **exact** conditional mean $m_o$ given $X$. Its derivatives are
$$
        D_j g_D=E[D_j a_o\mid X,G_D]+ C_{D,oj}.                    \tag{3}
$$
Indeed the derivative of the normalization subtracts the product of means. The other side has zero conditional covariance with $a_o$. Only finitely many $j$ can give nonzero terms for any fixed $D$.

As $D$ contains larger and larger boxes, $g_D\to m_o$ in second norm by (733) of [two-slab][two]. The convergence is uniform over supersets by contraction of nested projections. The same holds for any fixed bounded local test in that half and the plane, so each entry in (3) converges in second norm to the entry for $m_o$.

For the second line of (2) the operator difference $\Sigma-E[C_G\mid X]$ is the covariance given $X$ of the predictions of $a$ given $X,G$. On any finite list this positive matrix is bounded above by $\Sigma$. Use BC86 (3), (6) as in [RV87 (7)](reverse87.md). More explicitly, divide the expected trace comparison on a finite cube by its volume and let the side increase at fixed $l$, averaging the offset. Retain fixed displacements first on the squared side. On the mixed side the distant terms are uniformly small by the square tail of $\Sigma$ and the uniform trace-square bound. At each fixed distance the entries tend to zero in first mean on averaging offsets since the local exterior predictions converge by (733) away from a vanishing fraction of boundary offsets. Now increase the distance cutoff. The offset average is important. The trace comparison need not imply a bound on a specified row for an arbitrary deterministic $D$ centered at the origin.

## 3. Divergence test

If (1) fails, take $D_k\supset B_k$ along radii going to infinity with the row squares bounded. By (3) the derivative arrays of $g_{D_k}$ are bounded in the Hilbert direct sum. Their fixed-column convergence gives weak convergence of the arrays to $D m_o$. Combining this with the value convergence, take finite convex combinations $\bar g$ approaching $m_o$ in $\|\cdot\|_1$. Their conditional mean is still exactly $m_o$. For any $\epsilon>0$ use §1 to take a plane cylinder $v$ and choose such a combination with
$$
                      \|\bar g-v\|_1<\epsilon .
$$
Translate both functions for all bases and take $u=\bar g-v$ in [VL87 (1)–(2)](lift87.md). Its charge is at most $C_\beta\epsilon^2$. Thus $\limsup e(t)/t\le C_\beta\epsilon^2$ with the spatial limit first, the local functions held fixed until after the small-noise limit. Send $\epsilon$ to zero and apply EX86 (6). This contradicts the hypothesis of (1).

For the first line of (2), fix $R$ and use offsets placing the origin and its radius-$R$ forward neighborhood in a single hidden block. Their fraction tends to one as $l$ increases. Conditional on the grid the blocks are independent, so the covariance row equals the one for $D$ that single block with the whole exterior given. Indeed the law of the block depends only on its retained boundary. Parts of any $a_j$ using other blocks have zero covariance with $a_o$ in both calculations. Apply (1) and then increase $R$.

The boundedness that would contradict (1) is needed only on **one** exhausting sequence. Convergence of the clean force and its derivative in the plane norm of §1 by itself does not give an upper on the prediction error for a plane heated everywhere. The hidden constraint in §2 is what allows the entropy test in §3.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md

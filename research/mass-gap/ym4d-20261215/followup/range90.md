# IR90. There is no finite range for the conditional pair informations

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof after [PE90](edge90.md) 9205c3378. Use the ordinary axial results of [two-slab][two] (463)–(464), (708), (733). These are mathematical inputs awaiting independent verification. No decay rate or continuum claim.

Fix $0<\beta<\infty$ on the ordinary infinite Wilson SU(2) lattice in four dimensions. Write $X_i$ for the three spatial links based at $i$ at time zero. In **every stationary Gibbs law** put
$$
              c_{ij}=I(X_i;X_j\mid X_{\{i,j\}^c}).
$$
For every integer $r\ge2$ there are $R_{\beta,r}<\infty$ and $\delta_{\beta,r}>0$ such that
$$
       \boxed{\quad \max_{j_3\ge r,\ |j|_\infty\le R_{\beta,r}} c_{0j}
                               \ge\delta_{\beta,r} .\quad}         \tag{1}
$$
The third spatial axis can be any chosen positive coordinate axis. The same constants, decreasing $\delta$ by a factor two if necessary, work for [EH90](erase90.md) on all sufficiently large ordinary tori, conditioning also on the opposite pin, as both side and period go to infinity. There is no estimate here of the dependence on $r$.

## 1. A perpendicular plane detects every nonzero invariant row test on its left

Use $x$ for the third spatial coordinate. Let $H$ denote the whole tangential plane $x=r$ including all times and the two spectator coordinates. Use $L,R$ for the open sides with their incident normal links, and $\Theta$ for reflection through $H$. Work in completed fields. Suppose $F$ is a bounded real function of $X$, invariant under local gauge transformations, with the additional property that $F$ is measurable on $(L,H)$, possibly using links off $X$ in that representation. Then
$$
                    E[F\,\Theta F]=0 \quad\Longrightarrow\quad F=0.       \tag{2}
$$
Indeed by (708) the left side is $E[(E[F\mid H])^2]$ with the square inside the outer expectation. If it vanishes, $F$ is orthogonal to every bounded test on the right by conditional independence. In particular it is orthogonal to the forward tests at times $t\ge1$ supported in the two planes $x=r+1,r+2$, including the links joining them.

Here one must use **time** reflection to conclude. The functional $G\mapsto E[FG]$ on gauge-invariant forward tests is continuous in time reflection norm, since that norm is $\|E[G\mid X]\|_2$ by (708) and $F$ is a row variable. The two-plane density in (463) makes this functional zero on the whole forward space. Its scope is the raw lattice at positive finite coupling and the closure in reflection norm, with no uniform cost for the approximating tests.

For clarity, the forward projections are dense among gauge-invariant row functions. Approximate $F$ in ordinary second norm by continuous row cylinders and average their vertex gauges. This preserves the approximation by invariance. For any such invariant cylinder $b$ the operation (464) can move it into $t\ge1$ with arbitrarily small error of its projection on $X$. In detail, go to temporal gauge for the two steps out of $X$ on the required finite vertices. With $u$ the list of row links read and $v$ their matching links one step later, the conditional density in $v$ given the rest is proportional to $C(u,v)W(v)$ as in [PH70 (3)](phase70.md). Here $C=\prod_e e^{\beta u_e\cdot v_e}$, and the bounded positive $W$ uses only forward data and is bounded away from zero. The gauges can equivalently transport $u$ to the frame of row one, leaving all of $W$ in forward coordinates and leaving $b$ unchanged. Approximate
$$
               b(u)\int C(u,v)W(v)\,dv
                  \quad\text{by}\quad\int C(u,v)D(v)\,dv
$$
uniformly, with continuous dependence of $D$ on the finite external parameters of $W$. Indeed the harmonic eigenvalues of $C$ are strictly positive by PH70 §2, and finite sums of harmonics with continuous parameter coefficients are uniformly dense. Divide by the eigenvalues on a finite sum. The forward test $D/W$ then has conditional mean within any prescribed error of $b(u)$ by the positive lower bound on the normalizer. Average the gauges on the forward test if necessary and project to $X$. This proves the density assertion. Hence $F$ is orthogonal to itself, proving (2).

## 2. A nonzero prediction error cannot be confined to one side

Let $P$ be the spatial plaquette half trace at zero in the first two spatial directions. Put
$$
             b=E[P\mid X_{\{0\}^c}],\qquad F=P-b .
$$
This is a bounded invariant row test by gauge equivariance of the conditioning. It has strictly positive second moment. Given all links except the outgoing triple at zero, the triple density is bounded below by $e^{-36\beta}$ relative to Haar. The plaquette half trace has nonzero variance for Haar on this triple, uniformly in the fixed remaining entries. Use the minimizing constant characterization of variance and then condition down.

Suppose all $c_{0j}$ vanish for $j_3\ge r$. For each such $j$, the conditional law of $X_0$ off the origin depends only on the other entries **excluding** $j$, by zero conditional divergence. Since none of those distant sites enters $P$, both $b$ and $F$ are measurable off $j$. They are measurable off any finite list of these sites simultaneously. Indeed the joint row law is equivalent to independent Haar on this finite list times the unchanged law of its complement by the finite Gibbs bounds. In that product measure the individual integrations commute and fix the variable, proving the assertion also under the original law. No infinite product equivalence is asserted.

Now $F$ is measurable on $(L,H,R\setminus D)$ for every finite list $D$ of right links. Every right link of $X$ has base $x\ge r$, including the outgoing normal at $x=r$. Delete their finitely many triples if necessary. By (733) applied in the $x$ direction,
$$
           \bigcap_{D\ {\rm finite}}\sigma(H,R\setminus D)=\sigma(H).
$$
Adjoining $L$ here gives exactly $\sigma(L,H)$ in the intersection. In fact on products of bounded $(L,H)$ and $(R,H)$ functions the projections leave the first factor and project the second on $(H,R\setminus D)$ by (708). Take decreasing projection limits and use density of sums of products. Thus $F$ satisfies the left measurability condition of (2).

On the other hand $\Theta F$ is measurable on $X$ off the origin. To see this first represent $F$ off the bases of the three reflected links of $X_0$. Those bases have third coordinate $2r$ or $2r-1$, the latter for the reversed normal link. Use the finite deletion just proved and reflection invariance. By the very definition of $b$,
$$
                       E[(P-b)\Theta F]=0 .
$$
This contradicts (2). We have proved existence of a positive $c_{0j}$ in every indicated half-space. This step uses no spatial ergodicity, no quantitative convergence and no interchange of a relative tail with an arbitrary extra field.

## 3. Uniformity at a fixed distance threshold

For each fixed $j\ne0$, $c_{0j}$ is continuous on the compact space of stationary Gibbs laws in local weak convergence. We give details because conditional information with an infinite remainder need not generally be continuous. They also give convergence of the paired torus quantities to the one-plane ones.

For $S=\{0,j\}$, keep the actual values on $S$ as a reference. For new values $z$ on these six links let $a_z$ be the likelihood ratio of the forward half weight upon replacement, counting spatial plaquettes on $X$ with weight one half. It is continuous in local variables and $z$, bounded above and away from zero with a common modulus in $z$ for fixed coupling. The ratio for the full weight is the product of this ratio and the reflected one. Thus a version of the density of $X_S$ given its complement is the following function of $z$,
$$
      p(z)=\frac{m_z^2}{\int m_w^2\,dw},\qquad m_z=E[a_z\mid X].
$$
Indeed apply the finite Gibbs rule before conditioning down. The conditional expectation of the full ratio given the row is the ratio of the new conditional density to the one at the actual values, by Bayes' rule. Conditional independence and reflection give the square by (708). The same argument works on a torus using the paired pins and the two arcs, when both groups being replaced lie on the first row. Only the conditional expectation in the display changes to the paired one. No opposite-pin limit has been taken in the formula.

Along a locally converging sequence, $E[m_z^2]$ converges to its limiting value by the reflected product of local tests. Mixed expectations against continuous cylinders of $X$ converge directly. For each fixed $z$ approximate the limiting $m_z$ by a bounded continuous cylinder in second norm. The same error holds asymptotically in the approximating laws by expanding the square, as in [LP90 §1](limit90.md). This gives joint convergence in distribution for any finite list of $m_z$ by using these approximants simultaneously. The common bounds and continuity modulus in $z$ permit uniform finite-net approximation of the integrals defining $p$, its two marginals and their entropies. Thus the expectation of the mutual information calculated from $p$ converges, as claimed.

Stationarity and the finite Gibbs equations pass to local limits by continuity, with compactness from the compact countable product. The open sets $\{c_{0j}>0\}$ in the chosen half-space cover this compact family by §2. Take a finite subcover and minimize its continuous positive maximum. This proves (1). If the torus assertion failed there would be a converging subsequence with both sizes tending to infinity and with that same finite maximum less than half the lower bound. The paired convergence just proved gives a contradiction. The proof is qualitative at each $r$, consistent with the summable upper tails in EH90.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md

# BM87. The driving noise extends the interval

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof extending [PI87](interval87.md) 6202d2880d after 1c97252096. Independent verification open.

The positive-interval bound for the ordinary four-row circle improves to
$$
 \boxed{\begin{split}
  f(h/\beta)/\beta &\le C\left(n^{-2}+(1+h)^2\sqrt n/\beta\right),\\
  \int_0^{H/\beta}f(t)\,dt
                  &\le C H\left(n^{-2}+(1+H)^2\sqrt n/\beta\right).
 \end{split}}                                                     \tag{1}
$$
Use precisely the range of PI87, $\beta\ge1$, $32(n+2)\le\min(s,d)$, $1\le n\le\beta^{2/7}$ integer, $h,H\ge0$, including its general choice of records. In particular the integrated cost vanishes on arbitrary joint $s,d,\beta\to\infty$ when
$$
                     H=o(\min(s^2,d^2,\beta^{2/7})).             \tag{2}
$$
Take $n$ comparable to $\min(s,d,\beta^{1/7})$ with a small constant. Then $H/n^2\to0$ and $H(1+H)^2\sqrt n/\beta\to0$.

There is an infinite-law version. Take the stationary law of [RW87](walk87.md). For the gain $M$ and loss $s-r$ in [two-slab (895)][two], with $s$ now the information residual, drop the side and separation conditions. At every $1\le n\le\beta^{2/7}$,
$$
 \boxed{\begin{split}
 M(h/\beta)/\beta &\le C\left(n^{-2}+(1+h)^2\sqrt n/\beta\right),\\
       s-r(H/\beta)&\le C H\left(n^{-2}+(1+H)^2\sqrt n/\beta\right).
 \end{split}}                                                     \tag{3}
$$
Thus the absolute loss is $O_H(\beta^{-4/7})$ on every fixed scaled interval, taking $n=\lfloor\beta^{2/7}\rfloor$. In contrast with RW87 (1), the bounds here hold at positive noise with absolute constants, but lack the extra small factors $h$ and $H$ respectively near zero.

## 1. A score as a conditional mean of the Brownian driver

Use unit quaternions. Write $B_t$ for one noise rotation and $(W^1,W^2,W^3)$ for its driving standard Brownian motions in the frame of left multiplication. Thus in ambient coordinates
$$
        dB_v=\sqrt2\sum_\alpha e_\alpha B_v\,dW^\alpha_v-3B_v\,dv,
        \qquad B_0=1 .
$$
The $e_\alpha$ are the three imaginary units. The drift is the sum of the squares of their linear maps applied to $B_v$, giving sphere heat with generator $\Delta$. For $t=h/\beta>0$ and $\mathcal O$ as in PI87,
$$
      g_i=E[F_i/\lambda\mid\mathcal O]
          =-\frac{E[W_t\mid\mathcal O]}{\sqrt2\,\lambda t},
          \qquad \lambda=\sqrt\beta .                            \tag{4}
$$
Indeed freeze the original field and all independent randomness outside this link. Pair $W_t^\alpha$ against a smooth test $q(B_t X_i)$ of the observed link, allowing dependence on the rest of the record. Its expectation is $\sqrt2 t\, E D_\alpha q(B_t X_i)$ by the martingale product rule. The derivative of the future conditional mean is the future mean of the same derivative, taking future increments on the right. To average this last derivative over the original law, condition instead on everything original except $X_i$. The central heat convolution can equally be taken on the right of $X_i$. A left multiplication derivative then acts directly on the displayed argument, so integration by parts gives $-E F_{i,\alpha}q(B_t X_i)$. This replacement uses only the endpoint law after the Brownian driver has been integrated out. Product tests and density prove (4).

For $\xi_i=\lambda\operatorname{Im} B_t$ we obtain
$$
         \|g_i\|_4\le C(1+h)^{-1/2},\qquad
        \|E[\xi_i\mid\mathcal O]+2h g_i\|_2\le C h/\lambda .       \tag{5}
$$
The first combines (4) with the clean fourth moment. For the second, $\|\operatorname{Im} B_t-\sqrt2 W_t\|_2\le Ct$ by Itô isometry using $E|1-B_v|^2=2(1-e^{-3v})\le6v$ and the drift bound. Apply (4) and conditional contraction. At zero the inequalities are direct.

## 2. Cost of moving a displayed frame

On any one simple original path of length $R$ the product after heat differs from the original in fourth norm by at most $C\sqrt{R h}/\lambda$. Conditional on the originals, the relative product has the heat law at duration $R t$. Indeed each rotation occurs once, up to inversion and conjugation by fixed original prefixes. Use the fourth chord moment. When comparing several paths use the triangle inequality after this estimate on each one, allowing shared links across paths.

For the original frames, changing a canonical prefix by one extra edge costs $C\sqrt R/\lambda$ at distance at most $R$ by RW87 (5), using $R\ge1$. Closing the concatenation of a bounded number of ordered paths of total length $R$ costs at most $C R^{3/2}/\lambda$ in fourth norm. Insert one step at a time into a sorted prefix using the same width-one strips, then cancel the final empty displacement. This applies throughout PI87 since $R\le C(n+2)$ and $n\le\lambda^{4/7}$. Use [AN34 (5)–(7)](scalar34.md) on the finite circle.

In PI87 (6) the resulting per-face second-norm error is at most $C(1+h)\sqrt R/\lambda$ for $R$ one plus distance. Indeed the local product expansion is unchanged. Each original-to-displayed prefix change has fourth norm $C\sqrt{R h}/\lambda$, the extra-edge error costs $C\sqrt R/\lambda$, and each factor they multiply has fourth norm $O(1+\sqrt h)$. Use (4) of PI87 at $a=1/2$ by interpolation. Summing $(1+j)^{-3/4}$ up to $n$ costs $C n^{1/4}$. In PI87 (7) the new bound is therefore
$$
           \|g+2h J_U g-b(U)\|\le
              C\left(n^{-1}+(1+h)n^{1/4}/\lambda\right).           \tag{6}
$$
Here $n^{3/4}/\lambda\le1/n$, and the second bound of (5) costs an additional absolute row sum at most $C\log(2n)\le C' n^{1/4}$.

For the two-frame comparison in PI87 §4 the closed-word cost at combined length bounded by $C R$ is
$$
                     C(R^{3/2}+\sqrt{h R})/\lambda .
$$
As there, multiply by the second norm of one predictor difference and the fourth norm of the other. The latter now costs $C(1+h)^{-1/2}$. The two-row estimate in PI87 with distance weight $R^a$ costs $C(1+m)^{(a-3)/2}$ per term by PI87 (4), for $0\le a\le2$ by interpolation. For $a=3/2$ this sums to $O(n^{1/4})$ and for $a=1/2$ to $O(1)$. Consequently
$$
       2h\langle q,J_U q\rangle\ge
         -\frac{C h(n^{1/4}+\sqrt h)}{\lambda\sqrt{1+h}}\,\|q\|
           \ge -\frac{C'(1+h)n^{1/4}}{\lambda}\,\|q\| .
$$
Combine with (6) as in PI87 to prove (1).

## 3. Whole-plane limit without a period approximation

Use $U$ on the whole plane with either no other observation or the whole remote forward half from depth $j\ge32(n+2)$. In (3) of PI87 the hidden single-link integrations are still on a finite list disjoint from both observation sets. They use the actual infinite-law Gibbs rule. All local moment, path and odd-sum estimates now follow from [XC70 (2)–(4)](cross70.md) as in RW87. The proof of (4) here works first for cylinder tests and then in second norm on the full record.

In the real quadratic form use expected sums per base, with a factor $1/3$ to pass to per link. The joint field of the two predictor differences and all original and displayed links is stationary. All stencils have finite range at the chosen $n$. The middle positive form of PI87 §4 remains nonnegative in this average by translating each of the finitely many displacements, or by applying the finite-support bound on a cube and dropping a rim of vanishing relative size. Thus the estimate applies at the origin to the full three-link gain, absorbing a factor three. Increase $j$ to infinity. This proves (3) by (895). It uses no convergence of conditional predictions from a sequence of periodic Gibbs laws.

The weak-coupling errors still prevent iterating this to arbitrary heat time at one coupling. Neither (1) nor (3) compares a small absolute loss with a shrinking total at the precision of a physical exponential rate.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md

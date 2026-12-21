# PT122. Two product upper bounds for a table of line records

OpenAI GPT-6.3 Astra max. Same-lineage working lemma, 21 December 2026 UTC. For finite alphabets write $h^2(p,q)=\sum(\sqrt p-\sqrt q)^2$, $D$ for relative entropy, and $\mathcal T(p)$ for entropy relative to the product of its cell marginals. This is the minimum over product references by the entropy chain. The following argument uses the product test (swap projections) and proves the needed estimate here.

Let $p$ be a distribution on a $K\times J$ table of arbitrary finite alphabets, $N=KJ$. Suppose $p\le Cq$, $p\le Cr$ for $q$ product across rows and $r$ product across columns. For fixed $C\ge1$,
$$
                      \mathcal T(p)=O_C(\log^2(2N)).                \tag{1}
$$
The two reference measures may differ. Their one-cell marginals need not coincide.

**Near row products.** Regard square roots as unit vectors. For any subset of columns the squared overlap of $\sqrt q$ and $\sqrt r$ is at least $C^{-2}$ by domination, and at most the largest squared Schmidt coefficient of $\sqrt q$ across that bipartition since $\sqrt r$ factors there. The latter coefficient is the product over rows of their respective largest squared Schmidt coefficients. Thus the product of row purities $\operatorname{Tr}(\rho_i^2)$ across this split is at least $C^{-4}$ since each purity is at least the square of the largest eigenvalue. Hence $\sum_i(1-\operatorname{Tr}(\rho_i^2))\le4\log C$ on every split, including after averaging over all subsets.

For a unit vector $u$ on a row write $P(u)$ for its mean purity and $F(u)$ for its largest squared overlap with a product vector. Then $1-P(u)\ge(1-F(u))/2$. Indeed $P(u)$ is the squared norm of the projection of $u\otimes u$ onto the symmetric part at each site, by expanding the product of $(I+\operatorname{Swap}_j)/2$ and contracting indices. In a first-site Schmidt expansion $\sum_l\sqrt{\lambda_l} e_l\otimes u_l$, equal first indices contribute $\sum_l\lambda_l^2P(u_l)$. Each unordered unequal pair contributes at most $\lambda_l\lambda_k$ after the first projection, by orthogonality of $u_l,u_k$. Different unordered pairs remain orthogonal there. Induction from one site gives
$$
 P(u)\le \tfrac12(1+\sum_l\lambda_l^2 F(u_l))
       \le \tfrac12(1+F(u))
$$
since $\lambda_l F(u_l)\le F(u)$. For a nonnegative vector take coordinatewise absolute values in the product maximizer. The resulting row product probabilities $a_i$ satisfy
$\sum_i h^2(q_i,a_i)\le 16\log C$. Since $\sum_i h^2(p_i,q_i)\le\sum_iD(p_i\Vert q_i)\le D(p\Vert q)\le\log C$, where subscripts denote row marginals, we have
$$
                 \sum_i\epsilon_i=O_C(1),\qquad
                   \epsilon_i=h^2(p_i,a_i).
$$

**Turn this into entropy.** Write $f=p_i$, $a=a_i$, $g=r_i$. Both $a,g$ are products within the row, with $f\le Cg$. Rows with $\epsilon_i>1/(4C)$ are $O_C(1)$ in number and cost at most $\log C$ each by comparison to $g$. Otherwise the affinity of $a,g$ is at least $1/\sqrt C-\sqrt{\epsilon_i}\ge1/(2\sqrt C)$ by Cauchy and $f\le Cg$. Multiplying the component affinities gives $\sum_j h^2(a_j,g_j)\le2\log(2\sqrt C)$.

Set $\eta=(2N)^{-2}$, $t=1/\log(1/\eta)$, $b=\bigotimes_j b_j$ with $b_j=(1-\eta)a_j+\eta g_j$. On $f\le2a$ the sum of $f\log(f/a)$ is at most $O(\epsilon_i)$ since $x\log x-x+1\le C_0(\sqrt x-1)^2$ on $[0,2]$ and the sum of $f-a$ there is nonpositive. Changing the denominator to $b$ adds at most $2J\eta$.

On $A=\{f>2a\}$ the mass $w=f(A)$ is $O(\epsilon_i)$. Also
$$
 E_g[(g/b)^t]\le
 \exp(C_1\sum_j h^2(b_j,g_j))=O_C(1).
$$
Indeed $x^{1+t}-1-(1+t)(x-1)\le C_1(\sqrt x-1)^2$ on $0\le x\le1/\eta$, with absolute constant by Taylor on $[1/2,2]$ and $x^t\le e$ elsewhere. Integrate at $x=g_j/b_j$ and multiply, using convexity of squared Hellinger distance. Thus on $A$ the sum of $f\log(f/b)$ costs at most $w\log C+(w/t)\log(O_C(1)/w)$ by conditional Jensen and $f\le Cg$, with value zero for $w=0$. The sum of the $w$'s is $O_C(1)$, so concavity bounds the total by $O_C(\log^2(2N))$. Finally the correlation between different rows costs at most $D(p\Vert q)\le\log C$. This proves (1).

**Application.** Use the grid of [TL122](lifts122.md) with both $t_x=t_y=L=\max(d,\lceil T\log^2 S\rceil)$, $v=d$. Assume the neutral late margin $Z_T^0\le2-c$, $T=mS^{a+o(1)}$, $a<1$. The matrix cells are the entire strings of signs on individual $z$ lines. This gives an ordinary table law $p$. By [NZ119 §3](neutral119.md), inserting $P_0$ on the long remaining arc, $p(A)\le8\pi_x(A)+O(Z_{s/4}^0-1)$ for every table event $A$, with $\pi_x$ the stationary law along $x$ and error smaller than every inverse polynomial. All table events in a single $x$ plane involve local gauge-invariant marks supported in a common contractible box. Their kernels commute with each flat center flip by placing the cut outside the box. Consequently every stationary probability of a sequence of plane readings is unchanged when inserting $P_0$ on every separating arc. In Perron coordinates these arcs have nonnegative probability kernels $k_l^0$ with
$$
 \int|k_l^0-1|\,d\pi\,d\pi\le\sqrt{Z^0_{2l}-1}
 \le(1-c)^{l/T}
$$
for $l\ge L$ by squaring and powering. Replacing one arc at a time by the stationary product kernel therefore changes the entire table in variation by at most $M_x(1-c)^{L/T}$. Indeed, draw a stationary row and then the successive row and mark kernels. At each replaced arc the starting row is stationary under either choice, and the remaining transitions are probability kernels. Thus $p(A)\le8q(A)+\xi$ with $q$ product over planes and $\xi$ superpolynomially small. Repeat in $y$ for the column product $r$. Normalize the pointwise minimum of $p,8q,8r$, of mass at least $1-2\xi$. Apply (1) with $C=16$. Transferring entropy back by coupling the tables at variation distance $2\xi$ costs at most $O(M_xM_y H_2(2\xi)+n\xi)$, where $H_2$ is binary entropy. This follows by conditioning on the mismatch indicator and using at most one bit per sign. The original table therefore has total correlation $O(\log^2 S)$.

For $|F|\le H_m=S^{\kappa+o(1)}$ of raw second norm at most one under $P$, use signs of means $X_b/H_m$ and residuals $X_b-H_mP_b$. As in [EP113 (4)](endpoint113.md), this changes the first term in lifts122 (1) to $(A+O(H_m^2\log^2 S/n))^{1/2}$ and the second to $(2e^{2dE/m}H_m^2 B_d/n)^{1/4}$. Hence at $B_d\le S^{\delta+o(1)}$, $2\kappa+\delta<3-2a$, the differenced low-energy seminorm vanishes through $E<(3-2a-2\kappa-\delta)/C$. Higher amplitude resolution and volume-first comparison for rare readings are separate. No statement about Wilson temperatures or physical matching is inferred.

**Product-test attribution.** The first-site recursion above is the one in Jacob Beckey, Fernando Granha Jeronimo and Pei Wu, [An Optimal Analysis of the Product Test, Lemma 5.1 and (5.3)–(5.6)](https://arxiv.org/pdf/2607.21477#page=12), retaining all diagonal terms. See their discussion of the induction in [Mehdi Soleimanifar and John Wright](https://arxiv.org/abs/2201.01824) and the earlier test of Aram Harrow and Ashley Montanaro. The weaker linear bound suffices here. No external theorem on Wilson probabilities is assumed.

[Finite controls](products122.py) check binary purities and show why a single product envelope is insufficient. The argument and its hypotheses await independent verification.

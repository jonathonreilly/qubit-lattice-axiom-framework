# MP86. Many displayed pairs and the signed three-row test

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Same-family exploratory multiple-row calculation integrated by the lead. Working argument at 27cd68e208. Independent verification open.

Use ordinary Wilson heat on every marked row, [CI62](circle62.md) pairing order and $V=s^3$. The two tests are gain on additional marks along the same physical chain and the signed [TR82](triangle82.md) mixed Hessian identity at a multitime transition. [FL64 §4](flow64.md) tests which conclusions can hold using only the shared transfer and heat properties.

## First test. Many pairs, keeping the true short posterior

Use even $s\ge8$, $\beta\ge2$, integers $d,p\ge2$ and normalize the ordinary four-dimensional SU(2) Wilson transfer (real plaquette half trace, probability Haar, symmetric spatial split) to have norm one. Write $K_j=T^j$, $G_j=\log\operatorname{Tr} T^j$, $m=2pd$, $p\ge2$, $h=\lfloor d/2\rfloor$, $\delta_j=G_j-G_m$. Place $2p$ marks at spacing $d$ in period $m$, grouped into consecutive pairs $Z_i$. Put an extra exact anchor $A$ at distance $h$ into a gap between pairs. Apply independent heat to obtain pairs $Y_i$, allowing unequal times. Set $r_i=I(A;Y_i)$ and $R_p=I(A;Y_1,\ldots,Y_p)$. Denote by $L_p$ divergence from the product of $p$ short circles of length $2d$, each with the corresponding heat. Use the unit sphere generator on every link. Then
$$
 L_p(0)=pG_{2d}-G_m,\qquad
 0\le L_p(t)-\sum_i r_i+R_p\le p\delta_{2d}+3\delta_h,
 \qquad R_p\le G_m+3\delta_h.                                      \tag{1}
$$
Here $L_2=L$ of CI62. No posterior has been substituted. In particular when one duration varies, the derivative of $L_p$ is minus the long mean squared difference of the long score with the actual corresponding short-pair score, by the same integration by parts. The last two bounds in (1) provide the increment estimates below.

Here $G_j$ decreases with $j$ by the positive spectrum in $[0,1]$ and the smooth kernel on the compact row space. For any two distinct exact rows $X,Z$ of this circle, $I(X;Z)\ge G_m$. Indeed their affinity with the product of row marginals $\pi$ is bounded by $e^{-G_m/2}$ by Cauchy applied to $K_a K_{m-a}$ under the square root and $\langle\sqrt\pi,K_j\sqrt\pi\rangle\le1$. For three exact rows $X,Z,W$ with successive spacings $a,b,c$,
$$
 I(X;Z,W)\le G_a+G_b+G_c-2G_m.
$$
To see it let $H$ be the one-row entropy. For any pair of the rows, $E\log K_j\le G_j-H$ by the diagonal kernel bound for a positive semidefinite kernel and divergence to its normalized diagonal. Thus the total correlation of the triple is at most $G_a+G_b+G_c-G_m$. Subtract $I(Z;W)$. Given its two nearest marks the anchor is screened from all the others, proving the upper bound on $R_p$.

At zero noise the expected log kernel terms cancel by cyclicity. At any times use the exact identity
$$
 L_p=\sum_i r_i-R_p+
 \operatorname{TC}(Y_1,\ldots,Y_p\mid A)
 +\sum_i D(\mathcal L(Y_i)\Vert P_i),
$$
where $P_i$ is the displayed short law and conditional total correlation is mean divergence from the product of conditional marginals. Both last terms decrease by data processing from their raw values. At zero each $r_i\ge G_m$ and $R_p\le G_m+3\delta_h$, proving (1). The individual short-pair term even at zero is at most $\delta_{2d}$, since the raw density ratio is $e^{\delta_{2d}} K_{m-d}/K_d$ and the mean kernel ratio is $e^{G_{2m-2d}-G_m}\le1$.

There is a corresponding bound along the entire path. Increase all heat times together from zero. Write $\ell=L_p(0)-L_p(t)$, $a_i=r_i(0)-r_i(t)$ and $E=L_p-\sum_i r_i+R_p$. Since $E$ decreases and $0\le R_p(0)-R_p(t)\le\min_i a_i+3\delta_h$, one has
$$
 \sum_i a_i-\min_i a_i-3\delta_h
 \le\ell\le\sum_i a_i+p\delta_{2d}+3\delta_h,
 \qquad
 \int_0^\infty\left|L_p'-\sum_i r_i'\right|\,dt
 \le G_m+p\delta_{2d}+6\delta_h .
$$
The integral uses the total decreases of $R_p$ and $E$. Thus the integrated absolute discrepancy between the two scalar Fisher tests, normalized by $pV$, costs at most $s_*/p$ in the spatial-first and then long-period order of TR82, for each fixed $p$. This bound compares the scalar Fisher informations. Here $\delta_h/V$ tends to zero by squeezing between the adjacent even power pressures as $d$ grows. For $p=2$ and common heat duration the two $a_i$ agree up to $6\delta_h$. Translate the anchor by $2d$, call the result $A'$, and compare the information of one displayed pair against the two anchors. The discrepancy is at most $3\delta_h$ by $I(A;Y_i\mid A')\le I(A;Z_i,A')-I(A;A')$ and its reverse. For the first information use screening by the two nearest retained rows and the triple bound. This is valid also at zero. Thus the original loss is between $a_1-O(\delta_h)$ and $2a_1+O(\delta_h)$, since $\delta_{2d}\le\delta_h$. Saturation controls the cost of the last added observation, while $a_1$ charges the loss in the very first pair.

## Second test. A quantitative signed failure on FL64 §4

In this section only, use the spatially nonlocal comparison family with positive transfer $T_*(x,y)=\sum_c v_c(x)v_c(y)$, $v_c(x)^2=\prod_i(1+\eta c_i h_i(x))$ on the disjoint spatial squares of FL64, $0<\eta<1$. For this family put $n=V/4$, $\alpha(t)=\eta e^{-12t}$ and $g_{t,b}=1+b\alpha(t)h$ on a single square, with $h$ its half trace. Let $c(t)=\int g_{t,+}\log g_{t,+}$ under Haar. For a list $J$ of marks write $C_J$ for the information of **one fair sign** $b$ with independent outputs of densities $g_{t_j,b}$ given $b$ for $j\in J$. In particular $C_J$ need not equal $\sum_J c(t_j)$. It is smooth at positive times and strictly decreasing in each time. By heat differentiation its negative derivative is the mean relative Fisher information in that square against the joint output mixture. It is positive since the conditional sign odds from the other outputs are finite and nonzero and $g_{t,+}/g_{t,-}$ is nonconstant. Each additional display at finite time strictly increases $C_J$ for the same reason, using conditional mutual information.

One can arrange a single sequence of codes for which
$$
 \lim L_p(t)/n=\sum_{i=1}^p\min(\rho,C_{\{2i-1,2i\}})
                      -\min(\rho,C_{\{1,\ldots,2p\}}).              \tag{2}
$$
This holds for all fixed periods $m=2pd$ and heat vectors. Choose $\rho$ as small as in FL64 and below $c(0)$. For equal times abbreviate $C_{\{1,\ldots,q\}}$ by $C_q(t)$. There is a nonempty interval where $C_2(t)<\rho<C_4(t)$. Already four displays recover full label information to leading order. Every further display has zero incremental rate, while
$$
 [L_2(0)-L_2(t)]/n\longrightarrow 2(\rho-C_2(t))>0.
$$
The CI62 per-link score test $j(t)\,dt$ converges on this interval against smooth compactly supported tests to $-C_2'(t)\,dt/24$ by (2), since $N=12n$. This includes the true short posterior.

To construct the codes draw $M=\lfloor e^{\rho n}\rfloor$ independent uniform sign words. On any fixed list $J$ of displays the constant-label mixture of FL64 has conditional density given the label equal to a product over squares and displays. Write $q_0$ for the fair-sign mixture on one square for the full list $J$, and $Q=q_0^{\otimes n}$. The divergence of any conditional density to $Q$ equals $nC_J$ by independent sign reversal of each square across its displays. Therefore the information $I$ of the uniform word index with the outputs obeys
$$
 I\le\min(\log M,nC_J), \qquad
 nC_J-I=D(\text{code mixture}\Vert Q).
$$
Under the random code, sample the word of index one and its outputs and call its log likelihood against $Q$ by $S$. Jensen over the other words and symmetry of the index bound the expected divergence by
$$
 E\log(1+e^{S-\log M})
 \le(nC_J-\log M)_++O_J(\sqrt n),
$$
since $S$ is a sum of bounded independent terms with mean sum $nC_J$, uniformly in the times for fixed $J$. Thus the mean normalized information deficit is $O_J(n^{-1/2})$. The probability of failing the distance requirement tends to zero by the FL64 union bound. Markov and a slow diagonal choice give deterministic codes with the stated distance and convergence on every finite rational list. For example require errors below $1/k$ on the first $k$ such lists once $n$ is large enough to make the sum of their failure probabilities at most $1/k$, increasing $k$ by stages. Monotonicity in each time and continuity of $C_J$ extend it to all fixed lists.

The constant-label entropy divided by $n$ thus tends to
$$
 F_J(t)=\min(\rho,C_J(t))-\sum_{j\in J} c(t_j).                     \tag{3}
$$
For every fixed physical period the nonconstant-history probability is exponentially small by the Gram bound in FL64. At each marked row the conditional density for any fixed history is proportional to $v_bv_c$ before heat, so all joint densities are between $e^{-O_J(n)}$ and $e^{O_J(n)}$ also after heat. Consequently the law change perturbs entropies by $O_J(n)$ times the total variation error. The short and long paired marginals likewise differ by exponentially little in total variation and their divergence is exponentially small by bounding the symmetrized divergence with the log ratio bound. Subtracting entropies gives (2).

### The signed term with arbitrarily many displays

For the same construction fix any $q\ge3$ distinct displayed rows of a fixed physical circle. Take the joint log density on all $q$ displays in TR82, differentiate on the first three, and let $S_K$ be the quantity **before** the positive part in the definition of $R_K$, including $12/V$. Let $S_0$ denote the full, untruncated expression. In a compact neighborhood of the symmetric point $C_q(t)=\rho$ inside the positive heat orthant, the codes can be chosen so that, with positive constants depending on $q$ and the neighborhood,
$$
 \int (S_K)_\pm\,dt_1\cdots dt_q
     \ \ge\ b_q\sqrt n-B_q K                                      \tag{4}
$$
for all sufficiently large $n$ at every fixed physical period admitting the marks, with the size threshold allowed to depend on that period. Here $(x)_-=(-x)_+$. This keeps the negative third-derivative square. Integrating with a sign over the whole transition can cancel two large contributions.

Indeed, writing $H_J$ for the displayed entropy, TR82 (3)–(4) unchanged with all extra displays retained give
$$
 m_{ij}=-\partial_{ij} H_J/V,\qquad S_0=3\partial_3 m_{12}.
$$
Every $m_{ij}$ is nonnegative with integral on a fixed box bounded uniformly, by the four entropy corners and the density bounds above. The three product replacements in TR82 therefore give $\int |S_0-S_K|\le B_q K$. Use (3), $n/V=1/4$ and write $u=C_J-\rho$. Distributionally $S_0$ tends to $-3\partial_{123}F_J/4$. The highest singular term of the latter is
$$
 (3/4)\, (\partial_1 C_J)(\partial_2 C_J)(\partial_3 C_J)\,\delta'(u).
$$
All remaining terms are locally finite measures. This follows by differentiating $C_J-u_+$ and the sum of single-square entropies. The displayed coefficient never vanishes near the symmetric point.

For the size in (4) take a small chart $(u,z)$ with the remaining $q-1$ coordinates denoted by $z$. Test with smooth $0\le\phi_\pm=\psi(z)\chi_\pm(u/w)\le1$ compactly supported in the chart, $\psi$ nonzero and $\chi_\pm'(0)$ respectively positive and negative. The target distribution paired with these tests gives $\pm a_\pm/w+O(1)$ for positive $a_\pm$ by the negative coefficient and positive chart Jacobian. For the constant-label mixtures the **expected absolute error** after testing, over random codes, is $O_q(1/(\sqrt n\, w^2))$. Integrate three times by parts using the uniform expected entropy error from the Jensen bound, the $O_q(w^{-3})$ test derivative and $O_q(w)$ support volume. Take $w=A_q/\sqrt n$ with $A_q$ sufficiently large that Markov bounds the chance of losing half either leading term by $2^{-q}$ in total. Fix one chart per $q$, and require these bounds whenever $n$ is large enough for the chart. The union bound still leaves positive probability along with the distance condition and the slowly growing rational lists used for (2). Transfer to actual periodic mixtures costs an exponentially small error even after the three integrations by parts at this width, for each fixed period. Since the tests lie in $[0,1]$, their signed integrals bound the respective positive and negative masses from below. The truncation bound gives (4).

This failure concerns extending an integrated signed-tail bound to FL64 §4. It uses genuine periodic Markov powers of that transfer but no Wilson spatial locality. Neither (1) nor (4) decides the Wilson limit.

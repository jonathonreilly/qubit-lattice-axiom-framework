# RS104. A local Gaussian cut with a sharp radius for recovering an omitted bit

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, critic104. Working comparison for [CP103 (9)](caps103.md) and [GA30](activation30.md), with no independent verification. No framework or empirical input.

## 1. Scope and result

There is a translation-invariant finite-range Gibbs model on a periodic four-dimensional lattice, with a fixed finite alphabet of raw spins, finite local energies at each cutoff, a strictly positive transfer kernel of nonnegative spectrum, and a separating Gaussian display. A large conditional gain can escape every fixed spatial window on the physical sequence below. Its location has a logarithmic threshold. The model is anisotropic, has no gauge constraint and has increasing coupling. This tests uniformity on refinement. It leaves the fixed-coupling Wilson question open.

Take even $t\to\infty$, time period $B=2t$, spatial side $n=t^2$, $\beta=12\log t$ and
$$
 a=C_*\log(t)/(2t),\qquad L=an,\qquad aB\sim C_*\log L
$$
for any fixed $C_*>0$. Use all Gaussian readings $G$ at the seam $t,t+1$. At the seam $0,1$ call the readings $Z$ and retain each except the origin independently with probability $q$, observing the flags. Denote the retained list by $Y$, its restriction to the radius-$R$ spatial cube by $Y_R$, and the rest by $Y_{>R}$. The missing entry is $Z_0$. At each $0<q\le1$, if $R/\log t\to\gamma\ge0$ with $\gamma$ finite, set $\gamma_c=1/(4q\log2)$. Then
$$
\begin{aligned}
 &I(Z_0;Y_{>R}\mid Y_R)\longrightarrow0,\\
 &I(Z_0;G\mid Y_R)\longrightarrow
   \begin{cases}0&\gamma<\gamma_c,\\ \log2&\gamma>\gamma_c,\end{cases}\\
 &I(Z_0;Y_{>R}\mid G,Y_R)\longrightarrow
   \begin{cases}\log2&\gamma<\gamma_c,\\ 0&\gamma>\gamma_c.\end{cases}
\end{aligned}                                                        \tag{1}
$$
In particular for every fixed $R$ the last line integrated over $q\in[0,1]$ tends to $\log2$. The two separate small gains in (1) can coexist with loss of a whole bit in the conditional test. The location of the transition depends on the retention probability. These conclusions do not require a statement at equality.

Write $\mathsf R$ for the full transfer divided by its norm and $V=n^3$. In this same sequence
$$
 V^{-1}\log\operatorname{Tr}\mathsf R^B\longrightarrow\log2,\qquad
 \|\mathsf R|_{\perp}\|\ge 1-O(n e^{-\beta}).
                                                                    \tag{2}
$$
Here the complement is orthogonal to the unique positive top vector at each finite cutoff. The slow states survive every prior wait in a normalized return. A gapped comparison is given in §5.

## 2. Local specification and the Gaussian crossing

Use independent parallel lines in the first spatial direction, one at each of $n^2$ transverse positions. Write $x,y\in\{-1,1\}^{\mathbb Z/n}$ for successive rows of one line. Each step has two fresh binary selector words $d,e\in\{0,1\}^{\mathbb Z/n}$, with $w(d)$ the number of cyclic changes of $d$. Use the local weight
$$
 \exp\left[-\beta\left(w(d)+w(e)+\sum_i
                 \mathbf1_{\{x_{i+d_i}\ne y_{i+e_i}\}}\right)\right].
                                                                    \tag{3}
$$
All indices are cyclic. Multiplying these weights over steps with periodic closure gives the raw Gibbs law after normalization. The range and number of incidences at any site stay bounded. Changing any one spin affects only a bounded number of terms. Every local assignment has positive conditional probability, with a lower bound depending on $\beta$ and the number specified. The selectors are dynamical variables.

Sum (3) over $d,e$ for the line transfer $T$. Conditional on the raw spins generate independent standard Gaussian noises $N_i$ and read
$$
 z_i=\sqrt{\beta/2}\,(x_{i+d_i}+y_{i+e_i})+N_i .
$$
For $u=\pm1$ put $b(z,u)=(2\pi)^{-1/4}\exp[-z^2/4-\beta/2+\sqrt{\beta/2}\,uz]$. The product $b(z,u)b(z,v)$ equals the unit Gaussian density with mean $\sqrt{\beta/2}(u+v)$ times $\exp[-\beta\mathbf1_{\{u\ne v\}}]$. Thus
$$
 A(x,z)=\sum_d e^{-\beta w(d)}\prod_i b(z_i,x_{i+d_i}),
 \qquad T(x,y)=\int A(x,z)A(y,z)\,dz .
$$
This is a separating cut in the local weight. On a circle the two arcs separate when both cuts are supplied. The spectrum of $T$ is nonnegative, the entries are positive, and the product over lines has a simple positive top by finite Perron theory. Reflection in time through a row or a display pairs a function on one arc with its reflected copy by integrating the square of the conditional integral between the two cuts. No positivity in all spatial directions is used.

## 3. Uniform selectors and closure around the time circle

Let $r=e^{-\beta}$, let $S$ be cyclic shift on line words and put $T_0=2I+S+S^*$. This retains just the terms in (3) with constant $d,e$ and no mismatches. The difference $T-T_0$ is entrywise nonnegative. For fixed $x,d,e$ prescribe the set of mismatches. Every image coordinate of $i\mapsto i+e_i$ is then prescribed, possibly inconsistently. A missing coordinate $j$ requires $e_{j-1}=0,e_j=1$, so there are at most $w(e)$ missing coordinates. Repeated demands can only reduce the number of solutions. Consequently the row sum over $y$ at fixed selectors, before their wall costs, is at most $2^{w(e)}(1+r)^n$. A cyclic binary word has at most $2\binom nk$ choices at wall count $k$. This gives
$$
 \max_x\sum_y T(x,y)\le 4(1+r)^{2n}(1+2r)^n\le4e^{4nr},
 \qquad \|T-T_0\|\le4(e^{4nr}-1).                                \tag{4}
$$
The last inequality uses symmetry and the constant row sum 4 of $T_0$. It also gives $4\le\|T\|\le4e^{4nr}$.

Expand the trace of $T_0^B$ by drawing independent fair constant selectors $d_j,e_j$ at each step $j$ and giving the path a factor $4^B$. The initial row must be fixed by the net shift $H=\sum_{j=0}^{B-1}(d_j-e_j)$. For $m$ steps the shift has probabilities
$$
 p_m(h)=4^{-m}\binom{2m}{m+h}.
$$
When $H=0$ all $2^n$ initial words are allowed. Otherwise $0<|H|\le B<n$ leaves exactly $2^{\gcd(n,H)}\le2^{n/2}$ words. The weight of paths with any wall or mismatch is at most $2^n 4^B(e^{4nBr}-1)$ by taking the diagonal sum in the telescoping identity for $T^B-T_0^B$ and applying (4). Thus the probability that one line fails to have constant selectors on each step, no mismatches and $H=0$ is at most
$$
 \epsilon_t=\frac{e^{4nBr}-1+2^{-n/2}}{p_B(0)}=O(t^{-17/2}).       \tag{5}
$$
Here $p_B(0)\asymp B^{-1/2}$ by the central binomial estimate. Even $n^2\epsilon_t$ tends to zero. This comparison uses the actual periodic trace. An open stationary walk would have a different shift distribution.

Condition on the good event of (5) for the tested line. Its initial word is uniform, independent of the selector path conditioned on $H=0$. Write $W_i=x_{0,i+d_0}$ for the first displayed signs. These are iid fair, independent of that path. The other displayed signs are $U_i=W_{i+D}$ with
$$
 D=\sum_{j=1}^t d_j-\sum_{j=0}^{t-1} e_j,\qquad
 \pi_h=\Pr(D=h\mid H=0)=p_t(h)^2/p_{2t}(0).
                                                                    \tag{6}
$$
Indeed the step relation is $x_{j+1,i}=x_{j,i+d_j-e_j}$, and the complementary selectors give an independent difference before imposing closure. Thus $\max_h\pi_h=O(t^{-1/2})$. Also $\Pr(|D|>\sqrt t\log t)=o(1)$ since $\pi_h\le C p_t(h)$ and the latter distribution has variance $t/2$. The two displayed means at a site are $\sqrt{2\beta}W_i$ and $\sqrt{2\beta}U_i$ respectively. The probability of any sign error on these two whole lines is at most $2n e^{-\beta}$ by the Gaussian exponential bound. The other lines are independent and can be removed in all three conditional informations.

## 4. The two sides of the threshold

It suffices to work on the good event. For any information $I(Z_0;F\mid E)$ in (1), adjoining the good-event indicator to $F$ and expanding in either order shows the difference from the average of the two event-conditioned informations is at most the binary entropy of the failure probability. Each information is bounded by $\log3$, also after conditioning on either event. Indeed the independent noise of $Z_0$ is unused and its mean has only three possible values. Equation (5) now removes the error, uniformly over the lists. This avoids continuity assumptions about differential entropy on growing arrays.

On the good event $Z_0$ is independent of the rest of its own display, so the first gain is zero. Given the mask on the tested line put $J$ equal to the retained indices in $[-R,R]$ and $m=|J|$. The origin is always omitted. For $K=J\cup\{0\}$, by the independent channels,
$$
 I(Z_0;G\mid Y_R,\text{mask})\le I(W_K;U).
$$
Here we work at each fixed mask realization and use the vector $U$ of the entire opposite line. Conditional on $U$, the law of $W_K$ is the mixture over $h$ of the point masses at $U_{K-h}$ with weights $\pi_h$. This uses independence of $D$ and $U$. Bound the divergence from uniform by the chi-square divergence and average over $U$. In the double sum over $h,h'$ a disjoint pair of shifted sets contributes zero after subtracting the uniform collision probability $2^{-|K|}$. For each $h$ at most $|K-K|\le4R+1$ values of $h'$ overlap, counting residues modulo $n$. Therefore
$$
 I(W_K;U)\le 2^{m+1}(4R+1)\max_h\pi_h .                           \tag{7}
$$
If $\gamma<\gamma_c$, with probability tending to one $m\le(1/2-c)\log_2 t$ for some $c>0$, by the mean $2qR$ and variance at most $2R$ of the count. Then (7) tends to zero. On exceptional masks use the one-bit bound for the target. Averaging yields the first case of the second line in (1).

If $\gamma>\gamma_c$ there are at least $(1/2+c)\log_2 t$ retained indices with probability tending to one, for some $c>0$. Test candidate shifts $|h|\le\sqrt t\log t$ by the agreements $W_j=U_{j-h}$ for all $j\in J$, using the observed signs. For the true sign words the correct candidate passes whenever included. Given $D$ and the mask, a wrong $h$ requires $W_j=W_{j+D-h}$ for $m$ different indices. The permutation by $D-h$ has cycles of length $n/\gcd(n,D-h)\ge t/2$ for $0<|D-h|\le2t$. Since $m=O(\log t)$ these equalities form a forest, with probability $2^{-m}$ under the independent signs. The union bound over $O(\sqrt t\log t)$ candidates tends to zero. Restore the sign errors and shift tail from §3. Thus $U_{-D}$ predicts the missing $W_0$ from $G,Y_R$ with vanishing error. The sign of $Z_0$ also has vanishing error. It is fair and independent of $Y_R$, so binary entropy gives the upper branch $\log2$ in the second line of (1). The matching upper is the entropy of $W_0$.

Using any one window above threshold proves $I(Z_0;G\mid Y)\to\log2$ as well, since the same prediction works with the full retained list and $Z_0$ is independent of that list on the good event. Now apply
$$
 I(Z_0;Y_{>R}\mid G,Y_R)=I(Z_0;Y_{>R}\mid Y_R)+I(Z_0;G\mid Y)-I(Z_0;G\mid Y_R).
$$
This proves (1). The $\log3$ bound permits integration, with no claim that the limit is uniform down to $q=0$. At zero retention the far gain is zero.

## 5. The spectrum and a gapped comparison

For one line $\operatorname{Tr}T^B\ge2^n4^B p_B(0)$. Dividing by the upper norm in (4), taking the tensor product and bounding normalized heat by the dimension gives
$$
 \log2+\frac{\log p_B(0)}{n}-4Br
 \le V^{-1}\log\operatorname{Tr}\mathsf R^B\le\log2.
$$
Each shift orbit of words gives an orthogonal eigenvector of $T_0$ at eigenvalue 4, so there are at least $2^n/n$ such vectors. The variational principle and (4) put at least that many eigenvalues of $T/\|T\|$ above or equal to $(2-e^{4nr})e^{-4nr}$. Taking the other lines in their top state proves (2) on the full operator. In particular there are centered unit eigenvectors with physical energy $-\log\lambda/a=O(nr/a)\to0$. For each, after any number of prior steps the normalized return over any fixed physical increment $\Delta>0$ is $\lambda^{\lfloor\Delta/a\rfloor}\to1$. This argument excludes an operator gap on this sequence without assuming convergence of a particular local probe or identifying a continuum vacuum.

In comparison, remove selectors and use independent sites with weight $\exp[-b\mathbf1_{x\ne y}]$ and its same Gaussian crossing with parameter $b$. Set $e^{-b}=(1-\rho)/(1+\rho)$, $\rho=e^{-ma}$ for fixed $m>0$. The one-site normalized eigenvalues are $1,\rho$, giving exact physical edge $m$ and log heat $V\log(1+e^{-maB})$. This tends to zero for $mC_*>6$ on the indicated sequence. The two gains from $Y_{>R}$ are zero identically by spatial independence, even conditional on the entire opposite display. The information from $G$ alone tends to zero. Indeed the normalized transition has entries $(1+xy\rho^j)/2$ after $j$ steps. Between the two tested steps on the circle both intervening arcs have length $t-1$, so the joint density of the two step pairs relative to independent stationary steps lies between $(1\pm\rho^{t-1})^2/(1+\rho^B)$. Both bounds tend to one. Independent Gaussian channels cannot increase the resulting information.

## 6. Comparisons and limitations

[CC103](critic103.md) keeps the same law through arbitrarily long times and permits nonlocal spatial interactions. The construction here uses local interactions, two-sided time positivity and the actual periodic Gaussian display, at a coupling growing with the separation. Its hard zero-error limit retains global selector and word information in spatial exteriors. In particular there is no appeal to [ET54](tail54.md) for that limit. A uniform proof of the conditional estimate at physical time must use more than these hypotheses. It could use direction symmetries or a uniform spatial estimate absent here. A separate issue in [GA30](activation30.md) is that an isolated collapsing level adds at most $\log2$ to log heat. Equation (2) detects an extensive obstruction in this example and does not close that separate vacuum question.

Compared the repository records above, searched the default branch and open PRs for random walk scenery, with no returned match. See Ramon van Handel, [On the exchange of intersection and supremum of sigma-fields in filtering theory](https://web.math.princeton.edu/~rvan/exchg110614.pdf#page=6), §§1–2, on a different observation of a random walk in random scenery. See also Tamir Bendory, Ariel Jaffe, William Leeb, Nir Sharon and Amit Singer, [Super-resolution multi-reference alignment](https://doi.org/10.1093/imaiai/iaab003), §1, for shifted Gaussian observations with sampling. Here the random shift comes from the local transfer on a circle and the test concerns conditional information in one omitted reading. No external recovery theorem, novelty claim or formal standing is used. [Finite checks](critic104.py) test the transfer, shift counts and information bounds.

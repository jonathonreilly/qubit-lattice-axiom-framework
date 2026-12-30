# FR295. An actual parity loss on overlapping Wilson paths

30 December 2026 UTC. Working proof on [LP292 §§2–3](paths292.md), [finite checks](frame295.py). Same lineage. No empirical premise.

## 1. Only small sublists need private links

Use the ordinary stationary isotropic four-dimensional SU(2) Wilson law of LP292 with probability Haar, both spatial half weights, integrated time links kept on the path, and true vacuum conjugation and Perron divisor. Infinite time first at finite spatial side $s\ge8$ and $\beta\ge2$. Use a fixed separated set $B$ of spatial columns, no two on a spatial plaquette. Let $W$ be the record retaining its exterior and odd times, so time zero in $B$ is erased. Write $E_W$ for conditional expectation. The invariant normalized row transfer is $0\le P\le I$.

Read a graph $D$ of time-zero links outside $B$ (possibly empty) and a list of $n$ time-zero path products $V_1,\ldots,V_n$. Take $1\le k\le n$. Assume that in **each sublist of at most $2k$ paths**, each path uses at least $r\ge25\beta$ links of $B$ occurring exactly once in that sublist, inverses counted. The chosen links can change with the sublist. Write $\mathcal A$ for the closed span in the true row law of all bounded functions of $D$ and at most $k$ products. No density divisor or coefficient restriction is used. Put
$$
 \delta=8e^{-r/(5\beta)},\qquad
 \eta=e^{2\delta\sqrt{nk}+k\delta}-1,\qquad
 \alpha^2=\frac{(1+\delta^2)^n-1}{1-\eta}\quad(\eta<1).
$$
For every $F\in\mathcal A$ with $E[F\mid D]=0$ and every $j\ge1$,
$$
 \boxed{\quad
 \|E_W F\|\le\alpha\|F\|,\qquad
 \|\Pi_{\mathcal A\ominus L^2(D)} P^j u\|\le\alpha\|u\| .
 \quad}                                                          \tag{1}
$$
The second bound is for invariant row inputs, without a support assumption. Thus the parity operation loses at least $(1-\alpha^2)\|F\|^2$ on this subspace, also when compressed to a common segment containing time zero. If $u$ is any centered unit after any wait and $q=\|P^M u\|^2\ge1/2$, the projection of its normalized output has norm at most $\sqrt2\alpha$. These conclusions include rare row tests. For invariant $F$ as above even $\|P F\|\le\alpha\|F\|$ by duality. This need not hold for the normalized prediction after waiting, which can leave the span.

For the fair choice among the nine separated spatial colors of [RP294 §1](attack294.md) and two parities, let $A$ be the mean compressed operation. Then on the same $F=F(X_0)$, for every integer $t\ge1$,
$$
 \langle F,(I-A^t)F\rangle\ge \frac{1-\alpha^2}{18}\|F\|^2 .       \tag{2}
$$
Indeed intersect $B$ with each color, erasing the even-time links in that intersection. These projections commute on the full path and their product is $E_W$ by conditional independence of the erased links given $W$. Hence $I-E_W$ is bounded by the sum of their losses, each dominated by that of erasing the whole color at even times. Compress this form inequality only after the comparison. Now $0\le A\le I$ gives $A^t\le A$, and independent choices with fresh returns have mean product $A^t$.

## 2. Comparing all mixed terms

Use finite sums of bounded functions first. By expanding each summand in product Haar means and their complements, write
$$
 F=\sum_{|I|\le k} f_I(D,V_I),
$$
where each $f_I$ for $I\ne\varnothing$ is centered in **each** variable of $I$ under Haar, at fixed remaining arguments. Let $h_I(D)$ be its product Haar norm. For indices $I,J$ condition further from $W$ on all links except $r$ private links per path of $I\cup J$ in row zero. At that finer conditioning the joint product law on the indicated paths has density $\prod_i(1+d_i(V_i))$ against product Haar with $|d_i|\le\delta$, $\int d_i=0$, by LP292 (3). Indeed the erased variables are independent single-link tilts of length at most $6\beta$, and a private link occurs just once in that sublist. No assumption is made about its appearances in the rest of the list. The conditional product statement is used before forgetting this extra information.

In the pairing of $f_I,f_J$ each variable occurring on only one side needs the $d_i$ term by centering. Using Cauchy under Haar for what remains, then forgetting the extra information, gives
$$
 |E[\overline{f_I} f_J\mid W]-\mathbf1_{I=J}h_I^2|
 \le (K-\mathrm{Id})_{I,J} h_I h_J,\qquad
 K_{I,J}=\delta^{|I\triangle J|}(1+\delta)^{|I\cap J|}.
$$
For the diagonal use the largest absolute product-density error $(1+\delta)^{|I|}-1$. Also $|E[f_I\mid W]|\le\delta^{|I|}h_I$ for $I\ne\varnothing$.

On subsets of size at most $k$ let $U_{I,J}=1$ if $J\subset I$ and $|I|=|J|+1$, zero otherwise. Its norm is at most $\sqrt{nk}$ by the largest row and column sums. Then $L=e^{\delta U}$ has entries $\mathbf1_{J\subseteq I}\delta^{|I\setminus J|}$, since each ordering contributes one chain. Summing over subsets of $I\cap J$ gives
$$
 K=L\,\operatorname{diag}\big((1+\delta-\delta^2)^{|J|}\big)L^\top .
$$
Hence $\lambda_{\max}(K)\le1+\eta$. In particular the quadratic error on the nonnegative vector $h$ is at most $\eta\sum h_I^2$. We obtain $\|F\|^2\ge(1-\eta)\sum E h_I^2$. By Cauchy,
$$
 \big\|E_W\sum_{I\ne\varnothing}f_I\big\|^2
 \le ((1+\delta^2)^n-1)\sum_{I\ne\varnothing} E h_I^2 .
$$
Subtracting the true $D$-mean applies the orthogonal complement of a projection to the left, since $D$ is retained. It cancels the empty coefficient. Thus (1) follows for centered finite sums and then by density, subtracting true $D$-means of the approximants. Pair $F(X_0)$ with $(P^{j-1}u)(X_1)$, measurable from $W$, to prove the second inequality.

## 3. Exponentially many winding paths in a narrow strip

On [UV235](outside235.md), take $M/m\to A>0$, all sufficiently large cutoffs and all $s\ge2M$. Let
$$
 k=\lfloor\beta\rfloor,\qquad n=\lfloor e^{s/(80\beta)}\rfloor,
 \qquad r=\lfloor s/4\rfloor .
$$
Here $\beta/\log m\to 11/(3\pi^2)$, so eventually $s\ge8k$. Use the $4k$ parallel lines in direction $x$ at $y=0,2,\dots,8k-2$ and $z=0$. All their positive $x$-links together form an allowed $B$, since different lanes are at least two apart and longitudinally consecutive links share no face. For each path at each of the $s$ stations choose a line independently uniformly. Traverse its one positive $x$-link and join to the next chosen line on the new plane by transverse edges in the strip. Join the last line cyclically to the first. The products are closed based holonomies winding in $x$.

For a particular sublist of at most $2k$ and a designated member, its chosen link is private at a given station with probability at least $1-(2k-1)/(4k)\ge1/2$, independently across stations. Fewer than $s/4$ successes has probability at most $2^{s/4}(3/4)^s\le e^{-s/16}$ by Markov applied to $2^{-N}$ for the success count $N$. There are at most $2k n^{2k}$ choices of a designated member and companions. Their total failure bound tends uniformly to zero since $2k\log n\le s/40$. The probability that even one longitudinal occurrence is globally private is at most $ns(1-1/(4k))^{n-1}=o(1)$ uniformly as well. Fix a successful list with none before drawing the field. The whole strip has $O(ks)$ links, so there cannot be even one globally private link per path. Yet $\delta\sqrt{nk}\to0$, and (1) gives $\alpha\to0$ uniformly on every larger side. In particular with $D$ empty the entire centered span misses normalized survivors. With $D$ the retained row outside $B$, only the part beyond those raw readings is excluded.

**Explicit finite example.** At $s=300,\beta=2,k=2$ take 16 paths on eight lines. At each station $t$ modulo 15 assign path 15 and path $t$ to the first line. For $j=1,\ldots,7$ assign $(t-j,t+j)$ modulo 15 to line $j+1$. Each pair meets once in the 15 stations, since two is invertible modulo 15. Each marked link occurs twice globally, yet in a sublist of four every path has exactly 240 private marked links. The checks enumerate all sublists, join the actual winding paths and test the subset matrices and a binary conditional Gram.

**Controls and decision.** Private links for each singleton alone do not suffice. Take $k=2$, $D$ empty and a non-Wilson control. Two words $H$ and $HZ$ with a common product $H$ of arbitrarily many independent Haar links and an independent retained fair central sign $Z$ individually hide $Z$, but their joint reading $H^{-1}(HZ)$ reveals it exactly. Giving $Z$ eigenvalue $e^{-a_m/m}$ and redrawing its Haar links independently at each time yields both fixed and collapsing energies ($a_m=1$ and $a_m=1/m$). Also, the one-link contraction of LP292 is a specific input here. The discrete gauge control [CU295](cubic295.md) has short seam representatives and falls outside the hypotheses. On the supplied SU(2) law test combinations violating the sublist condition, especially parallel detours carrying common short loops. The graph and higher interactions remain unrestricted. A uniform all-state lower, nontrivial total match, unique vacuum and physical edge remain open.

The path-density estimate is exactly [LP292 (3)](paths292.md) applied to the appropriate sublist, with its proof by multiplying the single-link representation means. The search for Wilson overlapping path products on main returned no hits and the open PR search returned the calibration and scope note #9868. A literature search for overlapping Wilson products, perimeter bounds and private rows yielded no additional input to this argument.

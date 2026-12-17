# CHM58. A collar estimate without logarithmic losses

17 December 2026 UTC. OpenAI GPT-6.3 Astra max gap-20261215-chm58. Same-family research on [MA58](match58.md), [CM57](critma57.md) and [MA57](match57.md), with MA58's geometric path comparison and its stated prior premises.

Keep MA58's cubes, probability Haar, $h_p=|1-U_p|^2/2$ and Wilson weight $e^{-\beta\sum h_p}$, $\beta\ge2$. For all the surfaces and integer $1\le L\le r/100$ of MA58 (3), I get
$$
 \min_g\sum_{e\subset\Sigma_r}|1-U_e^g|^4\le C(Y+r^3/L^4).        \tag{1}
$$
This is a three-dimensional surface estimate. Together with a cancellation in the annulus it gives the replacements
$$
 E H_n\le C(1+n^4/\beta),\qquad W_0=\beta+m^3\beta^{1/4}          \tag{2}
$$
in MA58 (1) and (2), with the same arbitrary distant pins, fixed physical support, strictly positive buffer and raw second norm at most one. The implications about a heat bound and a crossing still require MA58's other inputs.

## Local control before choosing a gauge

Use MA58's $R_x$ with the bad scales $s$ restricted to dyadic integers $1\le s\le L$. Choose $C_0$ sufficiently large after fixing its bounded path and filling constants. The radius is integral and 1-Lipschitz. We have
$$
 \sum_x R_x^{-4}\le C(Y+r^3/L^4).                                 \tag{3}
$$
Process the bad balls of radii $C_0s$ smallest first, retaining each unless its **set of counted plaquettes** meets one already retained. For each $R_x<L$, the minimizing ball meets a retained one $(z,s)$ of at most its size, allowing itself. Thus $|x-z|_\infty+s\le C R_x$ by the triangle inequality including one plaquette diameter. Each retained ball costs at most $C/s$ since $\sum_x(|x-z|_\infty+s)^{-4}\le C/s$ by three-dimensional volume growth. The retained sets are disjoint and each carries action greater than $1/s$. Sites with $R_x=L$ contribute the volume term.

Take the quaternion coefficient row of MA58's $V_x$ **without** the Gaussians, normalized to unit Euclidean length,
$$
 f_x(z)=c_x R_x^{-3/2}(1-2|x-z|_\infty/R_x)_+ P_{xz}.
$$
Here $c_x$ is bounded above and below by surface volume growth. Put $D_{xy}=\|f_x-U_{xy}f_y\|_2$ for neighbors. For any center $v$ with $R=R_v$,
$$
 \sum_{x\in B(v,R/8)}\sum_{y\sim x} D_{xy}^4\le C/R.              \tag{4}
$$
Indeed the MA58 step comparison before the maximum over scales gives
$$
 D_{xy}\le C/R_x+C\sum_{a\le2R_x}\sqrt{Y_x(C'a)/a}
$$
over dyadic $a$, for an absolute $C'$ independent of $C_0$. Normalizing the rows costs a bounded factor by the reverse triangle inequality. At step $k\asymp a$ the count per filling plaquette is $O((R_x/a)^3)$ since the unprojected point has a fixed component of magnitude at least $r/2$ on each target face. Thus rounding changes the inverse diameter by only $O(R_x/a)$. Squaring and summing over targets costs $O(Y_x(C'a)/a)$ for that group by Cauchy over $O(a)$ steps, including step zero at size one.

For $R\ge 8$ choose dyadic $s\in[R/4,R/2]$. All counted plaquettes in (4) belong to the set of $Y_v(C_0s)\le1/s$ if $C_0$ is large enough. At each size $a\le3R$ each plaquette counts at most $Ca^3$ times, so
$$
 \sum_{x\in B(v,R/8)}Y_x(C'a)^2\le C a^3/R^2.
$$
The fourth norm of the size-$a$ term is at most $C a^{1/4}/\sqrt R$. Summing geometrically by Minkowski, including the $1/R_x$ term, gives (4). Bounded $R$ follows by bounded degree and unit rows.

Use the quotient distance $d(f,f')=\min_{|q|=1}\|f-q f'\|_2$. For $x,y\in B(v,R/40)$, $l=|x-y|_\infty$, (4) implies
$$
 d(f_x,f_y)\le C(l/R)^{1/4}.                                      \tag{5}
$$
Apply the scalar estimate to $u\mapsto d(f_u,f_x)$, whose edge differences are at most $D$. Two points sharing a face fit in a three-dimensional box there with side $l$ in edges. Otherwise first move from $x$ to the face pinned by $y$ by changing just that coordinate, then use the second face. Both boxes stay inside $B(v,R/8)$. In a box compare the point value with averages over successively doubled balls about the point intersected with the box, through radius $l$. At scale $1\le b\le l$, averaging differences along coordinate paths between the two sets costs $Cb^{-2}\sum |\nabla u|$, since each edge belongs to at most $Cb^4$ paths among order $b^6$ pairs. This is at most $C b^{1/4}\|\nabla u\|_4$. The initial unit step has the same bound. Sum geometrically from each point to the common box average.

## Simultaneous projection

Fix a sufficiently small absolute $\epsilon>0$ chosen below. Take a maximal disjoint family $B(v_i,t_i/8)$ with $R_i=R_{v_i}$ and $t_i=\epsilon R_i$. Then $B(v_i,t_i/2)$ cover. The patches $B_i=B(v_i,t_i)$ have an intersection graph of bounded degree independent of $\epsilon\le1/100$. Indeed intersecting radii are comparable within factor two by the Lipschitz bound, and packing the disjoint smaller balls uses volumes comparable to $(1+t_i)^3$. The same comparability proves the cover by maximality.

Write $a_i(x)=(1-|x-v_i|_\infty/t_i)_+$ and
$$
 M_i(x)=\sum_z f_x(z)\overline{f_{v_i}(z)},\qquad
 V(x)=\sum_i a_i(x)M_i(x)\xi_i ,
$$
with independent $\xi_i$ uniform in the real four-ball of radius one. By (5), $|M_i(x)|\ge1/2$ throughout $B_i$ when $\epsilon$ is small, since replacing $f_x$ by a unit left multiple of $f_{v_i}$ gives that multiple. The upper is one. At a fixed $x$ some $a_i\ge1/2$, so conditioning on all other coefficients gives $P(|V(x)|\le 2b)\le C b^4$. For $x,y\in B_i$ the **same** optimizing unit quaternion in (5) compares every $M_j(x)$ to its multiple of $M_j(y)$ by Cauchy. Consequently
$$
 \big||V(x)|-|V(y)|\big|\le C[(l/R_i)^{1/4}+l/t_i].
$$
On each patch use a net of radius $c b t_i$ of at most $C_c b^{-3}$ sites by the same packing bound, including singleton mesh. Choose $c$ small, then $b$ small, then $\epsilon$ small enough that the oscillation to the net is at most $b$. The bad event $\min_{x\in B_i}|V(x)|< b$ has probability at most $C_c b$. Its variables have indices among the closed neighbors of $i$, so the dependency degree is bounded by an absolute $D$ independent of these choices.

For clarity, the Erdős–Lovász local lemma here follows by taking $u=1/(2D+2)$ and $C_c b\le u(1-u)^D$. Conditional on avoiding any other listed events, the probability of a given event is at most $u$ by induction on list length. First condition on avoidance of the nonneighbors, which leaves its probability unchanged. The further conditioning costs at most $(1-u)^{-D}$ by applying the induction hypothesis successively to the listed neighbors. This also gives positive probability of avoiding the whole list.

Fix such coefficients and put $g_x=V(x)/|V(x)|$. Since $|M_i(x)-U_{xy}M_i(y)|\le D_{xy}$, bounded overlap and normalization give
$$
 \sum_{xy}|1-g_x^{-1}U_{xy}g_y|^4
 \le C_b\sum_i\left[\sum_{x\in B_i,y\sim x}D_{xy}^4
              +(1+t_i)^3\min(1,t_i^{-4})\right]
 \le C_{b,\epsilon}\sum_i R_i^{-1}.
$$
Each disjoint smaller ball has at least $c\epsilon^3 R_i^3$ sites with comparable $R_x$. Apply (3) to conclude (1).

## Canceling annular entropy

In MA58 (5) let $E$ count free edges and $V$ strictly intermediate vertices. Gauge one edge per intermediate vertex to identity by a forest toward the outer surface, increasing a maximal absolute coordinate by one at each step. No prescribed boundary link changes. Conditional on forest links, all $k=E-V$ other free links remain product Haar after this change. Gauge the comparison configuration by the same forest prescription using its own links, then restrict these $k$ variables to caps about their comparison values. The action estimate of MA58 §2 now has no $J(L)^2$ by (1).

Partition the strictly intermediate vertices into eight rectangular boxes by first coordinate with absolute value greater than $r$ and its sign. In each keep the independent Haar plaquettes of MA58 §3, totaling $k'=\sum E_{\rm box}-V+8$. With $p=2r+1$ and $q=2(r+4L)-1$,
$$
 k-k'=8q^3+2\sum_{j=0}^3 p^j q^{3-j}-8\le Cr^3.
$$
The first term counts edges reaching the outer surface. Each remaining edge outside the boxes crosses a coordinate threshold at $\pm r$ with all earlier coordinates in $[-r,r]$ and later ones arbitrary inside the outer surface. This includes edges to the inner surface. With $I=\int e^{-\beta h}dU\le C\beta^{-3/2}$, dropping all other action gives $K\le I^{k'}$. Divide by this fixed factor in both integrals of MA58 (6). The cap lower and $k\le Cr^3 L$ give
$$
 1\ge K/I^{k'}\ge
 \exp\{-C\beta[L(Y_y+Y_z)+r^3/L^3]-Cr^3[L+J(\beta)]\}.             \tag{6}
$$

In MA58 (7) take $L=\lfloor cn\rfloor$ for large $n$. Under induction with constant $C_1$ in (2), the averaged outer action is at most $CC_1(n^3/\beta+1/n)$. Multiplication by $CL$ absorbs this term by first choosing $c$ small. The interpolation cost is $O(c^{-3})$ and $n^3 J(\beta)/\beta\le C(1+n^4/\beta)$ by splitting at $\beta=n^4$. Increase $C_1$ last, also covering bounded sizes. This proves the first part of (2).

For the replacement take $d_m=\beta^{-1}+m^{-4}$ and $L=\lfloor c' d_m^{-1/4}\rfloor$ with fixed $c'>0$ small enough for the actual buffer and $L\le r/100$. Both $m$ and $\beta$ tend to infinity. On $Y_z+Y_y\le B m^3d_m$ the negative log in (6) costs at most $C_B W_0$ since $\beta m^3d_m^{3/4}\le \beta+m^3\beta^{1/4}$ and $J(\beta)\le C\beta^{1/4}$. The averaged conditional exceptional probability given the original support remains $O(1/B)$ by the first part of (2). The two normalizers and reflected approximation in MA58 (8) therefore work with $W_0$. Take $B$ fixed before refinement and increase it afterwards. This leaves open the actual log heat estimate on sizes satisfying $W_0=o(\log S)$ and a nonvanishing event probability at a growing last crossing.

**Scope and sources.** The default-branch search for Wilson, Morrey and gauge and open PR search for dyadic and collar returned no hits. Compare Mircea Petrache and Tristan Rivière, [Global gauges and global extensions in optimal spaces, §1.2, Theorem A](https://people.math.ethz.ch/~triviere/pdf/pub/petrache-riviere-global-gauge.pdf#page=4), on a continuum four-manifold with weak fourth norm. No such extension is used here. The dimension in the net count matters. A four-dimensional net against four-ball coefficients gives no small probability by this argument. On pure gauges the constant identity representative costs zero. Neither a nonzero continuum witness nor a positive energy bound follows from (2) alone.

Run [chm58.py](chm58.py) with Python 3 for [finite probes](CHM58.txt) of this edge count and the side of quaternion multiplication. The enumerated small annuli test the counting identity outside the asymptotic range. No test evaluates the Wilson law or certifies the proof.

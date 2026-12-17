# WA56. Polynomial forgetting length inside Wilson walls

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-wallalt56. Same-family working proof. No independent or formal check, empirical input or framework premise. [Prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round56.md) · [RC55 §3](rare55.md) · [XS56 §3](swap56.md) · [wall construction](wall56.md).

## 1. Estimate

Use pure isotropic four-dimensional Wilson SU(2), probability Haar, unit quaternions and $H_p=1-\operatorname{Re}U_p=\tfrac12|1-U_p|^2$ with half trace. Use RC55's thermal torus with temporal period $M=2mj$, spatial side $n=2M$. Take one spatial box $[0,b]^3$, $2\le b\mid n$, $b<n$, and a time interval of $L<M$ steps. Fix the tangential spatial links on the spatial boundary and the temporal links at its vertices throughout. Write $K(x,y)$ for the raw integral over the box interior between two arbitrary spatial rows. The initial outgoing temporal links in the interior may also be pinned, included in $x$. Any terminal outgoing links in $y$ can enter a separate terminal factor. Positive separate end factors have no effect. This includes using spatial rows in the axial gauge of the wall construction.

There are absolute $c,C>0$ such that if
$$
   \beta\ge C b^4\log(2+\beta b),\qquad L\ge C b^8\log(2+\beta b),
$$
then, off a set of walls of ordinary thermal probability at most $\exp(-c L/b)$, simultaneously for **every** $x,x',y,y'$,
$$
 \frac{|K(x,y)K(x',y')-K(x,y')K(x',y)|}
      {K(x,y)K(x',y')+K(x,y')K(x',y)}
           \ \le\ \exp(-c L/b).                                      \tag{1}
$$
The conclusion concerns the unmodified path integral. In particular the exceptional price concerns walls alone. No small-field condition on the tested endpoints is assumed.

Only the outer kernel may pin its initial outgoing temporal links. All the shorter windows below integrate every strict interior temporal link between their endpoint spatial rows. The construction uses a positive part of the kernel on length $r=\lceil C_0 b\log(2+\beta b)\rceil$ windows. A convexity correction on this part costs exactly zero when all faces of the window are small. Even with the wall given, the remaining part can be very large. We price many occurrences jointly, then use the order of two samples. Constants denoted by $C$ below may increase and $c$ may decrease.

## 2. A chart for a whole window

For a fixed wall choose frames on the bottom $z=0$ at each time by paths along $x$ then $y$ from the bottom corner. Transport the corner frame along time to make its temporal links one. Extend the bottom frames to the sides and their top edges by vertical transport. For the top interior choose frames by paths on the top from a top corner, along $x$ then $y$, choosing the corner above the bottom root. Treat these top paths as tentative, keeping the frames already assigned to the top perimeter and using the extension below on the interior. These boundary frames depend on the wall alone. Use the convention $U_{ij}\mapsto g_i U_{ij}g_j^{-1}$.

On each strict interior column first set the first $b-1$ vertical links to one. Its last link is the column product $P$ in the two boundary frames. Put $q=b^{-1}\log P$ on the principal branch and apply the gauge $\exp(-kq)$ at heights $0<k<b$. All vertical links now equal $\exp q$. At the cut $P=-1$, or the same logarithm cut on any horizontal link after spreading, take the positive part of the kernel defined below to be zero. The sides have $q=0$.

Suppose for a moment **all** faces in the closed window satisfy $|1-U_p|\le\delta$, with $b^2\delta$ sufficiently small. Every bottom spatial and temporal link is within $C b\delta$ of one by the bottom strips and the paths to the corner. On the top this estimate does **not** follow for the perimeter seam from an arbitrary choice of interior frames. We therefore make the following refinement of the top frames.

For each top vertex $v$ let the tentative frame be given by the top paths just described, including on the perimeter. The mismatch from this tentative frame to the previously assigned perimeter frame is within $C b^2\delta$ of one by filling the path to the corner with vertical strips from the bottom. Along each perimeter edge it has increments bounded by $C b\delta$, since that edge in the assigned frames is controlled by its vertical strip and in the tentative frames by a top strip. Its logarithm on the perimeter thus has the same bounds. The shorter perimeter distance is at most twice the planar $\ell^1$ distance. Extend each of the three components of this logarithm to the whole top with the same planar Lipschitz constant by the minimum of the boundary values plus this constant times distance, clamped to the boundary range. Use the exponential on the left of the tentative frame, recovering all the assigned frames. For time regularity, **use one common extension constant** $C_1 b\delta$ for every component at every time, chosen above the bounds just obtained. The minimum and the clamps are 1-Lipschitz in the supremum norm of the data. The tentative temporal links are within $C b\delta$ of one by transporting from the top corner, whose temporal link is controlled by a vertical strip. The assigned perimeter temporal links have the same bound. Thus the mismatch logs also vary by at most $C b\delta$ in time. This prescription uses the fixed constant on every wall, retaining the given perimeter frames even in case of inconsistency, and an arbitrary measurable log at the cut. It never tests the enclosed faces to choose frames.

Now all top spatial and temporal links obey $|U-1|\le C b\delta$. Before spreading the last link, all horizontal links below the top (including time links) obey this bound by vertical strips from the bottom. For any two neighboring columns, also across a time step, the products $P$ differ by at most $C b\delta$ by the strip connecting them and the top and bottom bounds. Since the side products equal one, $|P-1|\le C b^2\delta$. Local Lipschitz continuity of the logarithm at one shows that spreading leaves every link within $C b\delta$ of one, including the vertical links. These strip bounds use telescoping of transported faces and the triangle inequality in quaternion chord.

With boundary and endpoint rows held fixed, the free coordinates are the logarithms of the horizontal links, including time links, and $\sqrt b\,q$ for each free strict column. Here and below $A$ denotes the array on **links**, with $q$ repeated $b$ times. Thus the Euclidean norm of increments is the full link norm. The density in the free coordinates, apart from constants and the Wilson weight, is a product of
$$
  (\sin |A_e|/|A_e|)^2,\qquad
  (\sin |b q|/|b q|)^2
$$
for horizontal links and columns respectively. Indeed the original column variables can be replaced by the first $b-1$ links and the product with Haar Jacobian one. At fixed vertical variables every other free link is multiplied by fixed group elements on the left and right. The discarded frames integrate out. With spatial endpoint links pinned the same frame changes of free temporal links preserve product Haar.

## 3. A positive part with a curved action

Use every face in the closed window for the correction, including wall and end faces. The original kernel still counts action terms according to its chosen endpoint convention. Let $d$ be the linear oriented face sum. Restrict all link logarithm components to $[-u/b,u/b]$ for a small absolute $u>0$. For each face write $A_p$ for its four link variables, $h_p=(|(dA)_p|-v/b^2)_+$, with small $v>0$. Multiply the integrand on this rectangle by
$$
              \exp\{-\beta K_0 b^2\sum_p |A_p|^2 h_p^2\}.             \tag{2}
$$
Outside use zero. Denote the resulting nonnegative kernel by $G$ and the remainder by $B$. The constants will be fixed in the order $K_0$ large, $u,v$ small, $\delta=\epsilon/b^2$ with $\epsilon>0$ still smaller. When all faces obey the preceding smallness condition, the rectangle holds and $|(dA)_p|\le\delta+C b^2\delta^2$ by Taylor expansion at zero. Thus the multiplier including the restriction equals one.

For a free variation $a$, write $a_z=w$ constant along each column. For each horizontal direction $\alpha$ (time included) sum the squared linear curls over the $b$ heights. They give exactly
$$
    \sum_{k=0}^{b-1}|a_\alpha(k+1)-a_\alpha(k)|^2+b|\nabla_\alpha w|^2.
$$
The cross term vanishes since both endpoint horizontal variations at heights zero and $b$ vanish. Vertical summation controls horizontal variations, and summation in $x$ from the side where $w=0$ controls the columns. Hence
$$
                 \|a\|^2\le b^2\|da\|^2 .                              \tag{3}
$$
Here endpoint spatial variations vanish, while temporal links adjacent to endpoint rows are free in this window.

For the unscaled face action, writing $D=(dA)_p$, Taylor's theorem for the product of four exponentials gives
$$
 \partial_a^2 H_p\ge\tfrac12|(da)_p|^2
                 - C(|A_p|^2+|D|)|a_p|^2 .
$$
Indeed differentiate the squared chord. The derivative of the product differs from $(da)_p$ by $O(|A_p||a_p|)$, the second derivative is $O(|a_p|^2)$ and its chord is at most $|D|+C|A_p|^2$. Since $h_p^2$ is convex with derivative norm at most $2h_p$, the product rule gives
$$
 \partial_a^2(|A_p|^2 h_p^2)
       \ge h_p^2 |a_p|^2-C |A_p|^2 |(da)_p|^2 .
$$
These bounds hold almost everywhere for the functions with Lipschitz first derivative, equivalently as weak Hessian bounds. Absorb $C h_p$ by $K_0 b^2 h_p^2+C'/ (K_0 b^2)$. The cost on the curl is at most $C K_0 u^2$ times its square. The remaining negative cost is at most $C(u^2+v+K_0^{-1})b^{-2}\sum_p|a_p|^2$. Each link is used at most six times. By (3) the negative log density $U$ including (2) therefore satisfies
$$
                       U''\ge c\beta b^{-2} I.                         \tag{4}
$$
The negative log Haar factors are convex here by radial differentiation. Moreover the full Hessian of the action with penalty, also allowing variation in the endpoints, has norm at most $C\beta$ by bounded face incidence and $b^2(|A_p|^2+h_p^2)\le C$. This uses the isometric repetition of the scaled vertical variable. The Hessian connects only equal or adjacent time blocks, grouping each outgoing temporal link with its starting row. Haar adds no interblock terms.

## 4. The two ends of the positive part

Here is the weighted covariance argument on the rectangle, retaining signs in (4). Give a variable at time $i$ weight $D_i=e^{\alpha i/b}$ with small absolute $\alpha>0$. For every vector $z$,
$$
 z^\top D U''D^{-1}z\ge c'\beta b^{-2}|z|^2 .
$$
Indeed only adjacent blocks change in the symmetric part, by the factor $\cosh(\alpha/b)$, and their off-diagonal norms are at most $C\beta$. Summing products of adjacent block norms by Cauchy gives the stated bound.

For the density proportional to $e^{-U}$ this implies, for Lipschitz functions $f,g$,
$$
  |\operatorname{Cov}(f,g)|\le C b^2\beta^{-1}
           \|D\nabla f\|_{L^2}\,\|D^{-1}\nabla g\|_{L^2}.               \tag{5}
$$
To see this without boundary assumptions on $f,g$, solve $\mathcal L s=f-Ef$ with Neumann conditions, $\mathcal L=\sum_i\mathcal L_i$, $\mathcal L_i=-\partial_{ii}+U_i\partial_i$, now indexing scalar coordinates, $U_i=\partial_iU$. The weak solution exists by minimizing the Dirichlet integral minus twice the source pairing on mean-zero functions. At fixed dimension and parameters the density on the free rectangle is bounded above and below by positive constants, so the ordinary rectangle Poincaré inequality suffices. The Neumann Laplacian has right side $f-Ef-\nabla U\cdot\nabla s\in L^2$. Expanding in product cosines, its finite sums approximate $s$ with all second derivatives in $L^2$ since squared Laplace eigenvalues dominate each squared second derivative multiplier.

For each such cosine polynomial $s_0$, integrate by parts twice to get
$$
 E[(\mathcal Ls_0)(\mathcal L_i s_0)]
  =E\Big[\sum_j|\partial_{ij}s_0|^2+
   (\partial_i s_0)\sum_j U_{ij}\partial_j s_0\Big].
$$
On the $i$ faces the first derivative in $i$ vanishes, on other $j$ faces its normal derivative vanishes. Pass to the limit, multiply by the corresponding squared weights and sum. The left side is $E\langle D\nabla f,D\nabla s\rangle$ and the right side dominates $c'\beta b^{-2}E|D\nabla s|^2$. Pair $\nabla s$ with $\nabla g$ to obtain (5).

If the wall lies outside the window chart then $G$ is identically zero. Otherwise its support in the endpoints is a product of two chart domains, and $G$ is strictly positive there. Interpolate each pair of **charted** spatial pins linearly, using their scaled variables. Derivatives of the negative log integrand along these interpolations are the two scores, with gradients in the free coordinates bounded by $C\beta b^{3/2}$ by the full action Hessian bound and the endpoint diameter. Their supports are within one step of the respective ends. The endpoint scores have no direct mixed derivative for $r\ge3$ and the free rectangle does not move. The mixed derivative of $\log G$ therefore equals their covariance. Only first derivatives of the face potentials are needed, since the endpoint supports are disjoint. Integrating (5) gives
$$
 \big|\log [G(x,y)G(x',y')/(G(x,y')G(x',y))]\big|
       \le C\beta b^5 e^{-\alpha(r-2)/b}
       \le e^{-c r/b}.                                                \tag{6}
$$
Choose $C_0$ large once. Here the pins belong to this window only. If either product vanishes, both vanish. Thus a double use of $G$ has order bias at most $e^{-c r/b}$ whenever it has positive weight.

## 5. Returning the discarded paths

Use $t=\lfloor(L-2)/r\rfloor$ consecutive windows beginning at time one. Ignore unused steps, including at least one at either end. Call a window defective if any face in its closure has chord greater than $\epsilon/b^2$. Let $E$ be the event of at least $t/4$ defective windows on one path. The thermal probability of $E$ is at most
$$
                     \exp(-c_1 \beta t/b^4).                          \tag{7}
$$
Indeed at least $k=\lceil t/8\rceil$ of the defects can be chosen on windows of a single parity, hence on distinct faces. There are at most $2^t(C b^3r)^k$ choices. For each apply [RC55 §3](rare55.md)'s estimate
$E\exp((\beta/12)\sum H_p)\le\exp(c_V k/6)$
with $c_V=62+6\log\beta/(n^3 M)$ to the specified faces. Each costs at least $\epsilon^2/(2b^4)$ action. The assumption on $\beta$ absorbs the counting factor and $c_V$. This also works at any temporal period $P>L$ under the hypotheses of [SW56 §1](wall56.md), substituting $P$ for $M$ by its rectangular-period trace argument.

Given the wall and the two actual augmented pins, the conditional probability of $E$ is at most $\exp(-c_1\beta t/(2b^4))$ except at that same joint price, by Markov's inequality. For **any** other pins the normalized density of the intervening variables increases by at most $\exp(C\beta b^3)$, since only two crossings change after separate factors cancel. Event $E$ uses neither endpoint. With $L\ge C b^8\log(2+\beta b)$ one has $t\ge C' b^7$ with $C'$ as large as needed. Thus simultaneously for all pins the event costs at most $\exp(-c_1\beta t/(4b^4))$. A wall where the eventual (1) fails cannot have had a successful choice of the two actual pins.

For clarity, fix such a successful wall and mix the two final orders of the paths by **raw** weights at fixed initial order, as in [XS56 §3](swap56.md). At spatial skeleton times, the endpoints of the windows, retain the unordered pairs of spatial rows. On every window expand the two transition kernels using $G+B$, retaining just the unordered types $GG,GB,BB$, so the middle type adds both assignments. Equivalently conditional on full paths give the $G$ label by a fresh coin of probability (2) times its rectangle and chart indicators. These coins preserve the original law, even for overlapping endpoint restrictions. A $B$ label forces a defective window. Under either final order, outside probability $2\exp(-c_1\beta t/(4b^4))$, at least half of the windows have type $GG$.

For the given unordered skeleton and types, each two-path transition weight is unchanged by jointly swapping the two orders at its ends. This includes the sum for $GB$ and the unused prefix and suffix, which use their original kernels. Thus the weights depend only on the successive sign ratios. With initial order fixed and final order free, these ratios are independent, also if one choice has zero weight. Ties of interior spatial rows have zero measure, and coincident outer endpoints give zero bias directly. By (6) the absolute conditional mean final sign is bounded by $\exp(-crt/(2b))$ when at least half the types are $GG$. The sign mean before this conditioning is exactly the signed ratio in (1). Combine the two bounds, using $rt\ge L/2$ and $\beta/b^4\ge C\log(2+\beta b)$. This proves (1), including the stated wall probability by the preceding joint price and measurability of the original kernel supremum by continuity.

## 6. Negative curvature inside the bare chart

The penalty addresses an actual sign problem for this convexity argument. For arbitrarily small fixed $u>0$, even identity walls and spatial pins do not make the Wilson density log-concave on the component rectangle $[-u/b,u/b]$. Here the window has length $b$, or a length at least $b$ with the example extended by zero. Let $i,j,k$ denote the three imaginary quaternion units. Use $0<d_0<u$, $d_*=d_0/b$. At all $0<z,t<b$ put
$$
   A_x=-d_* (-1)^{x+y}k\quad(0<y<b),
$$
with all other links zero in logarithms. All chosen boundary frames are identity and the vertical chart condition holds. Use a horizontal spatial variation equal to the forward differences in $x,y$ of
$$
 \phi(x,y)=\mathbf1_{\{0<x,y<b\}}\big((-1)^x i+(-1)^y j\big)
$$
times $f(z,t)=\sin(\pi z/b)\sin(\pi t/b)$ for $0\le t\le b$ and zero later. Set the other components of the variation to zero. This variation vanishes on fixed links.

On each interior $xy$ plaquette with $1\le x,y\le b-2$ put $s=(-1)^{x+y}$, $X=-2(-1)^x$, $Y=-2(-1)^y$. With variation parameter times $f$ denoted by $p$, the plaquette is
$$
 e^{-s d_* k+p X i}e^{p Yj}e^{-s d_* k-p X i}e^{-p Yj}.
$$
Its chord displacement from one at $p=0$ is $-2s d_* k+O(d_*^2)$ in the convention product minus one. Its first derivative there is $O(d_*)$ by cancellation at $d_*=0$, and its second is $4XY k+O(d_*)$ by expanding the commutator at $d_*=0$. Thus the second derivative of $H_p$ in the variation is $(-32d_*+O(d_*^2)) f^2$. On the $O(b)$ other plaquettes per plane the bound is $O(d_*) f^2$, again by zero linear curl and bounded derivatives. The total $xy$ contribution is $-8d_0 b^3+O_{d_0}(b^2)$ since $\sum f^2=b^2/4$.

The $xz,yz,xt,yt$ faces cost $O(b^2)$ in total. In the interior the base links on opposite sides agree and the derivatives of their difference cost at most $C|\Delta f|$ by smoothness. Across the first and last layers the only varying side has size $O(1/b)$ in the variation. The $zt$ faces do not vary. The negative log Haar cost is $O(b^4)$ since vertical variables are unchanged. Therefore the full negative log density without (2) has negative second derivative for large $b$ and $\beta/b\to\infty$. This concerns a pointwise Hessian test, not the decay of the unrestricted kernel. In particular an event price is important even within a small rectangle.

## 7. Use and limits

In the sparse wall comparison one may therefore replace both one-box error terms by $\exp(-cL/b)$ under §1's hypotheses. For example choose $b\asymp\beta^{1/4-\eta}$, $0<\eta<1/4$, with divisibility arranged. A sufficiently large multiple of
$$
          b^8\log(2+\beta b)+b\big(\log(n^3 M)+m\big)
$$
for $L$ absorbs a union over boxes, temporal starts and any polynomial number in $n^3M$ of prescribed grids, to exponential accuracy in $m$ with any fixed exponent. This requires $L<j$ in a stride application, feasible for $\log j\asymp\beta$ and polynomially growing $m$, without asserting such a matching. The retained link fraction is then $O(\beta^{-1/4+\eta})$. Specifically [SW56 §§4–5](wall56.md) use $u_L=e^{-cL/b}$ and replace the exceptional $e^{-L}$ in both the expected log price and (7) there by $e^{-cL/b}$. Their pointwise lower approximation avoids any extra exceptional-set assumption under the modified heat.

A hard restriction to faces with small curl would change the Neumann argument because the free domain would no longer be a product. Dropping the restriction and (2) leaves the term $|D|$ as large as order $b^{-1}$ against (3)'s order $b^{-2}$. Dropping the side pins allows a spatially constant column variation proportional to $\sin(\pi t/r)$, with curl-to-norm ratio tending to zero as $r/b$ grows at fixed $b$. A common variable on every wall could carry the full signal even if all box kernels had rank one. Thus (1) neither attenuates that variable nor implies a gap. The remaining wall pressure, uniqueness and nontrivial matching in the volume-first order are open.

The weighted estimate follows the method of Bernard Helffer and Michel Ledoux, as presented by Georg Menz, [Theorem 3.1 and Remark 3.2, pp. 9–10](https://doi.org/10.1214/EJP.v19-2997). We proved the rectangle version directly since replacing signed entries by absolute influences can lose (3). Searches for “convex Wilson slab”, “gauge log concavity” and “Helffer Sjoestrand” on the default branch and open PRs returned unrelated consolidation PRs 10129, 10124 and 10128. Literature searches included weighted covariance, convex lattice systems and small-field Yang–Mills. Higgs mass assumptions are absent here. [Finite diagnostic](wallalt56.py) · [output](WALLALT56.txt). Run with Python 3, NumPy and OPENBLAS_NUM_THREADS=1. The script uses an Abelian boundary seam inside SU(2), the full linear curl on a small box, exact mixed-order summation and the noncommuting Hessian from §6. For the latter it computes each quaternion factor and its two derivatives before multiplying, grouping the interior plaquettes by parity and the boundary strips separately. The test penalty uses $K_0=1,v=0.01$ in one direction only. The checked sign there supplies no uniform constants for (4). No trajectory data enter.

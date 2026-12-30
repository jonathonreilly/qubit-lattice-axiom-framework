# PA283. The two-row likelihood through powers below 1/44

30 December 2026 UTC. Working argument using the alternating trace and Gaussian comparisons of [RT280 §§2–3](threshold280.md) and the diagonal comparison of [LD279 §1](longer279.md). [Finite checks](pair283.py). No trajectory data or independent verification.

## 1. Two rows of one ordinary path

Use the isotropic four-dimensional Wilson SU(2) transfer $T$ of RT280 with probability Haar, action $\beta(1-\operatorname{Tr} U_p/2)$ once per positive face, integrated time links and both spatial half weights. Write $R=T/\|T\|$, $Z_j=\operatorname{Tr}R^j$, $G_j=\log Z_j$. Fix
$$
 0<u<v<1/44,\qquad 1\le b\le\beta^u,\qquad
 H=\lfloor\beta^v\rfloor,\quad n=2\lfloor\beta^{3v}/2\rfloor,
 \quad B=nH,\quad a=\lfloor(H-b)/2\rfloor.
$$
Take $\beta\to\infty$, spatial cube of side $s\ge 2B$, $V=s^3$, any integer period $M\ge B$. Read rows $X,Y$ at times $0,b$ with densities $p$. Put
$$
 g_j(x)^2=R^j(x,x),\quad g=g_M,\quad
 a_b(x,y)=\frac{Z_M R^b(x,y)}{g(x)g(y)},\quad
 \ell_b(x,y)=\frac{R^{M-b}(x,y)}{g(x)g(y)},\quad W=V/b^3 .
$$
Use either the ordinary circle of period $M$ or the path on $[-a,H-a]$ with nonnegative unit $L^2$ ends $U,V_0$ and $-\log z=o(W)$ for $z=\langle U,R^H V_0\rangle$. In each case use the actual information density $J_b=\log[p(X,Y)/(p(X)p(Y))]$ of that experiment. The comparison $a_b$ always uses the circle diagonal. Set $w(k)=2\operatorname{arsinh}\sqrt{\sum_{i=1}^3\sin^2(k_i/2)}$ and
$$
 D_b=6\int_{[-\pi,\pi]^3}-\tfrac12\log(1-e^{-2b w(k)})\,\frac{d^3k}{(2\pi)^3}.
$$
For each fixed $\eta>0$, with $c>0$ allowed to depend on $u,v,\eta$, eventually
$$
 \Pr\left(|J_b-VD_b|>\eta W\ \text{or}\ \log a_b<VD_b-\eta W\right)
 \le e^{-cW},\qquad
 E J_b=VD_b+o(W),\qquad
 \lim_{b\to\infty} b^3D_b=\pi^2/240 .                                  \tag{1}
$$
The estimates are uniform given a uniform end-cost bound. On the circle also $G_M\le E J_b$ and
$$
 \Pr\left(\max\{|\log a_b-VD_b|,|\log\ell_b|\}>\eta W\right)\le e^{-cW}.
                                                                           \tag{2}
$$
Thus $\log a_b\ge c_0 W$ off an exceptional set of probability $e^{-c_1 W}$ for fixed positive constants. The mean upper on $G_M$ need not improve [SH170i §4](heat170i.md) when $M$ is on the physical scale.

## 2. A relative error inside each four-box

We detail the modifications to RT280. Insert any event on the two internal rows at $a,a+b$ relative to the beginning into its length-$H$ kernel $D$. Use the same decomposition of space into boxes with side lengths in $[B,2B]$, postponing spatial links across their boundaries. In RT280 §2 the trace of $(D^*D)^{n/2}$ divided by the period-$B$ partition is the probability $F$ of all $n$ alternating copies. On the circle or with the prescribed ends
$$
 P(E)\le F^{1/n}\exp[O(V\log\beta/n)+o(W)] .
$$
Indeed the remainder after the trace Hölder bound on the circle is at most $G_B/n+G_{M-H}-G_M=O(G_2/n)$ by convexity, $G_2\le CV\log\beta$. In the open case use $\|D\|\le\|D\|_n$ and pay $G_B/n-\log z$. Reinstating the boundary links costs $O((V/B)\log\beta)$ in log density by the single-link conditional cap bound because the observations are internal. These costs are $o(W)$.

Open time at the period cut and use the tree in RT280 on each free four-box, with paths taking steps by axis in order, time first. As there, restore raw readings by fresh Haar vertex gauges. The gauge average of the event can be taken under the original repeated law before any crossing faces are dropped. Let $A$ be exponential coordinates of the tree-fixed field, in unit quaternion convention, and $d$ the linear curl. Let $h_p=1-\operatorname{Tr}U_p/2$ and call a box good when
$$
             \beta\sum_{p\text{ internal}}h_p \le B^4(\log\beta)^2.
$$

A non-tree edge in direction $i$ closes a loop that can be filled by $O(B)$ plaquettes. Commute the one additional step in direction $i$ back through the suffix of the ordered path from the root. For the strip in plane $(i,j)$ with $j>i$, all coordinates beyond $j$ are zero. Each face on that strip fixes the starting coordinates before $j$. The starting coordinate in direction $j$ and those beyond $j$ have at most $CB^{5-j}\le CB^3$ choices, indexing axes from one. Thus the absolute incidence matrix has row sums $O(B)$ and column sums $O(B^3)$. By Cauchy on rows and summing columns for real variables, and by bi-invariant angle subadditivity for the group,
$$
 \|A\|_2\le CB^2\|dA\|_2\quad\text{for tree-fixed real coordinates},\qquad
 \|A\|_\infty\le C B^{1/2}\Big(\sum h_p\Big)^{1/2}
               \le C B^{5/2}\log\beta/\sqrt\beta                       \tag{3}
$$
on the good group box for the second bound. Use $|\log U|^2\le (\pi^2/2)h(U)$ for principal quaternion coordinates. For a real field the analogous maximum is at most $CB^{1/2}\|dA\|_2$.

Set $\delta=B^{9/2}\log\beta/\sqrt\beta=o(1)$. In a good box the list of chords $U_p-1$ differs from the embedded imaginary list $(dA)_p$ in Euclidean norm by at most
$C\|A\|_\infty\|A\|_2\le C\delta\|dA\|_2$
by finite product expansion and bounded face degree. Since $2h_p=|1-U_p|^2$, this gives a relative error $O(\delta)$ on the total quadratic cost. The log Haar Jacobian relative to density at zero has modulus at most $C\|A\|_2^2\le CB^4\|dA\|_2^2$, absorbed by $O(\delta)\beta\|dA\|_2^2$. The same comparison holds on $\beta\|dA\|_2^2\le B^4(\log\beta)^2$ in real coordinates by (3).

Use the good-box upper with Gaussian precision $\beta_-=(1-C'\delta)\beta$ and the lower with $\beta_+=(1+C'\delta)\beta$ for a sufficiently large constant. Each Gaussian normalization differs from that at $\beta$ by $\exp[O(B^4\delta)]$ since the dimension is $O(B^4)$. For the lower keep crossing links in the small caps of RT280 (4), paying $O(B^3\log\beta)$ per box including the determinant cost of the added positive boundary quadratic of rank $O(B^3)$. This follows from (3), which bounds the inverse curl-square on the fixed tree by $CB^4$. In the resulting Gaussian, $E[\beta\|dA\|_2^2]\le CB^4$ by covariance order. Restricting to the real region just specified costs at most a fixed factor by Markov. This yields the analogue of RT280 (4) with log error $O(V(\log\beta+B\delta))$.

For the bad-box upper the full internal weight is at most $e^{-B^4(\log\beta)^2}$, and the free Gaussian integral is at least $e^{-CB^4\log\beta}$ by a coordinate cube. With the weight removed the raw readings are product Haar, including all $n$ distinct pairs. Indeed restoring independent vertex gauges to independent Haar non-tree links restores product Haar on the box. Choose the reference replacement cost $D_0=B^{25/8}$. Then $B^3=o(D_0)$ and $nD_0=O(B^{31/8})=o(B^4)$. An independent replacement by Haar with probability $e^{-D_0}$ per cell and observed pair covers this entire alternative, even after taking every one of the $n$ replacements there. As in RT280 the all-Gaussian alternative costs $(1-e^{-D_0})^{-n}$ per box. Summing the two alternatives costs at most another factor two per box.

## 3. The reference pair

For the Gaussian upper at $\beta_-$, use the spatial transverse modes and time images of RT280 (5), restricting the stationary covariance to $0,b$. The same whitening proof applies since the closest endpoints of distinct pairs or reflected copies are separated by at least $H/3$. For one scalar mode set $r=e^{-w}$ and $v_w=(2\beta_-\sinh w)^{-1}$. The independent reference pairs have covariance
$$
 (1+\delta_w)v_w
 \begin{pmatrix}1&r^b\\ r^b&1\end{pmatrix},
 \qquad \delta_w=C_0/(e^{c_0Hw}-1).
$$
The determinant cost is $O(nB^3 H^{-3}\log B)$ per box by RT280 §2. Use its radial chart agreeing with the exponential through radius one and its independent raw gauges for each observed row. This agrees with the good-box coordinates at the comparison. Let $S$ be the product over spatial cells of these pair laws with the replacement flags just described, and put fresh product Haar on postponed edges. By taking the $n$th root, the preceding bounds give for every event
$$
 P\le S\exp\left(CV\left[\frac{\log\beta}{n}+H\delta+
         \frac{\log B}{H^3}+\frac{\log\beta}{B}\right]+o(W)\right)=e^{o(W)} S .             \tag{4}
$$
Indeed $b^3 H\delta=O(\beta^{3u+19v-1/2}\log\beta)=o(1)$.

Before rotations and replacements the log density of one Gaussian pair relative to its product marginals has law
$$
 F_b(w)+\tfrac12 r^b(N_1^2-N_2^2),\qquad
 F_b(w)=-\tfrac12\log(1-e^{-2bw}),
$$
with independent standard normals, by diagonalizing its covariance. Its centered log moment at $|\theta|\le1/2$ is $-\tfrac12\log(1-\theta^2r^{2b})\le C\theta^2 F_b(w)$. The scalar inflation cancels. The mode means sum to $VD_b+O((V/B)\log B)$. To see this with the logarithmic singularity, on each cell's rectangular frequency grid use the coordinatewise decreasing function $F_b(w(k))$. Away from the three first coordinate strips of width one mesh, upper and lower sums differ by boundary terms at most $O(B^2\log B)$ per cell. All nonzero points in the strips obey the same pointwise $O(\log B)$ bound, accounting for changed multiplicities on the planes. Zero has no transverse mode. The integral over these strips is $O(B^{-1}\log B)$ using $F_b(w(k))\le C(1+|\log |k||)$ near zero. In the rescaled integral $k=z'/b$ the integrand is dominated by a constant times $(1+|\log |z'||)e^{-c|z'|}$ since $w(k)\ge c|k|$. The limit is
$$
  \frac{3}{2\pi^2}\int_0^\infty r^2[-\log(1-e^{-2r})]\,dr
         =\frac{3}{8\pi^2}\sum_{j\ge1}j^{-4}=\pi^2/240 .
$$
In particular $D_b\asymp b^{-3}$ for all integers $b\ge1$, and exponential Markov gives two-sided tails $e^{-c_\eta W}$ for the Gaussian sum at tolerance $\eta W$.

For clarity the discarded variables in this comparison are handled as in RT280 §3. Generate the Gaussian sum before applying the independent replacement flags. The absolute value of its contribution in a replaced cell has exponential moment at $1/4$ at most $2e^{CB^3}$ by the mode formula and the grid estimate. Since $B^3=o(D_0)$, both that omission and $D_0$ times the number of flags cost $o(W)$ in log moment at a sufficiently small positive parameter. Tree links are independent fresh Haar after gauge restoration. On the other coordinates the common rotation per cell and row acts on the three colors. In each of the three observed densities, restricting rotations to radius $\beta^{-K}$ about the generating ones costs $O_K((V/B^3)\log\beta)=o(W)$ in log volume. The precision and covariance in tree coordinates have polynomial norm by (3) and the mode estimates. More explicitly the precision is $O(\beta)$ by projection onto transverse edges, while covariance has norm $O(B^6/\beta)$ by the inverse spatial tree map and $w\ge c/B$. Choosing fixed large $K$ makes the total exponent change at most $\beta^{-1}$ times the squared chart norm, hence $o(W)$ outside probability $e^{-cV}$ by the chi-square exponential moment. Rotation preserves the chart Jacobian. Include the specified flag probabilities for this lower comparison. In the other direction the unconditional density divided by the conditional density has expectation one under each fixed choice of flags and rotations. Markov bounds the upper log tail. This proves the same concentration for the reference log ratio. Apply (4) to pass to $P$, using it also on both marginals. The lower tail of each $\log(p/p_S)$ at $-\eta W$ under its own law is at most $e^{-\eta W}$. These arguments allow arbitrarily small fixed fractions of the tolerance. The mean follows since full internal row conditional densities are between $e^{-C\beta V}$ and $e^{C\beta V}$ by conditioning on all remaining links and averaging, and $W\ge c\beta^{12v-3u}$.

## 4. Normalization and the seam test

On the circle the true pair has density $R^b R^{M-b}/Z_M$ with factors evaluated at the same two arguments, so $J_b=\log a_b+\log\ell_b$. Thus
$$
 E\frac1{a_b}=\frac{\langle g,R^{M-b}g\rangle}{Z_M^2}\le\frac1{Z_M},
 \qquad E\frac1{\ell_b}=\frac{\langle g,R^b g\rangle}{Z_M}\le1 .
$$
Jensen proves the heat inequality. By Cauchy on the common spectral expansion, $\ell_b\le\prod_{x=X,Y} g_{M-b}(x)/g_M(x)$. Each squared ratio has expectation $Z_{M-b}/Z_M\le\exp(CV b\log\beta/M)=e^{o(W)}$ by convexity, $M\ge B$ and $b^4\log\beta=o(B)$. Markov on both sides proves the asserted tails for $\ell_b$ and completes (2).

In the open case write $f=R^a U$, $h=R^{H-a-b}V_0$. The density is $f(X)R^b(X,Y)h(Y)/z$. For **any** strictly positive unit $L^2$ functions $r_1,r_2$,
$$
 \log\frac{R^b(X,Y)}{r_1(X)r_2(Y)}-J_b
 =\log\frac{(R^b h)(X)}{r_1(X)}
  +\log\frac{(R^b f)(Y)}{r_2(Y)}-\log z.                              \tag{5}
$$
The reciprocal of the first ratio on the right has expectation $\langle f,r_1\rangle/z\le1/z$. The second has the analogous bound. This gives the lower tail in (1) with $r_1=r_2=g/\sqrt{Z_M}$, and more generally with the prescribed functions. When $r_1=\sqrt{p_X}$, $r_2=\sqrt{p_Y}$, the squared ratios on the right have expectations at most one, so both tails hold for this choice. The crossed ratio on independent draws $X_1,Y_2$ then has expectation $\langle r_1,R^b r_2\rangle\le1$. A mixture of admissible open ends with uniform cost retains (4) and therefore the $J_b$ conclusion with its own densities. The one-sided estimate for the kernel with fixed $r_1,r_2$ passes by integrating probabilities, without applying (5) directly to a mixture.

On two independent circles the crossed $a_b(X_1,Y_2)$ likewise has mean $\langle g,R^b g\rangle/Z_M\le1$. The ratio of the two crossed $R^b$ factors to the direct pair of factors is $\le e^{-cW}$ except with probability $e^{-c'W}$. The four $g$ factors cancel. Consequently the integral of the pointwise minimum of direct and exchanged segment densities, with the two $M-b$ return segments unchanged and denominator $(\operatorname{Tr} T^M)^2$, is $\le e^{-c''W}$. No independence of the two crossed readings was used. The same conclusion holds for the positive [UR282 (2)](unmask282.md) kernel on its stated physical sequence. Retain only the four endpoints, restore the chosen lifts and view both densities on ordinary row space. Each is bounded by its ordinary counterpart times $2^{2dM}\exp(O(M\epsilon))$ after dropping all selections, including the endpoint indicators. This uses the per-row Haar conversion in UR282 and the unnormalized trace comparison from (1) there. The log charge is $o(W)$ because $b^3M(e^{-4\beta}+(\log m)/V)=o(1)$ on that sequence. Taking the minimum preserves the comparison.

**Decision.** Short blocks pay for many high-frequency readings. Keep sign cancellations between block minors until the separation is large enough to test the ordinary purity. A fixed physical gap bit of ratio $e^{-\mu/m}$ multiplies the heat by $1+e^{-\mu M/m}$. A bit of ratio $e^{-1/m^2}$ multiplies it by $2-o(1)$ even for arbitrarily small positive stationary mass. Either can be tensored on while preserving the small overlap, by projecting the two measures onto the Wilson coordinates (the crossed bit mass is at most one). The same projection works for the even massless control of [OR263 §5](orbit263.md), which fails its heat seed. Neither small overlap nor (1) supplies a strict physical purity lower, a nontrivial interacting match or a simple vacuum.


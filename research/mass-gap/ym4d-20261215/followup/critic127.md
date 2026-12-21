# CR127. The full exchange exponent at positive separation

21 December 2026 UTC. Working argument for pure isotropic four-dimensional SU(2) with probability Haar and plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$, at fixed $0<\beta<\infty$. Use the ordinary infinite-volume limits of [MI125i §1](insert125i.md), including the plane and symmetry inputs there and in [RP125i](project125i.md). Independent checks remain open.

## 1. A central cube and a distant cap

Take a base of side $mL$ tiled by $m^3$ cubes of side $L$, for fixed odd $m\ge3$. Read the three positive spatial links at each base site at time zero. Write $x$ for the central tile, $w$ for the other $r=m^3-1$ tiles, $b$ for the entire remaining spatial row and $V=L^3$. At integer height $d\ge1$ let $Z$ read just the six lateral faces and top as in [the cap](cap126.md), without the bottom collar. Write $s=s_*$ for the late log heat density of the ordinary periodic transfers and
$$
 \rho_{x|Z}=E\,|\sqrt{p(x|Z)}\rangle\langle\sqrt{p(x|Z)}| .
$$
The negative log of its operator norm is the optimized order-one-half divergence from a product. Use even $4\le j\le L$, and [AE125i](annulus125i.md)'s
$$
 g=G_{j,L}+C_\beta jL^2(1+\log(L/j)),\qquad
 G_{j,L}=\log\operatorname{Tr}P_L^j .
$$
Here $P_L$ includes the two spatial half weights, all temporal transports and its own Perron divisor. Then
$$
 \boxed{\quad \log\|\rho_{x|Z}\|\le -sV+r(g-sV)+C_\beta m^2L^2 .\quad}       \tag{1}
$$
In particular, for $d\ge L$ the separation is at least $L-O(1)$ and the exact optimal equal-prior error after cycling the $x$ readings among $k$ independent observations is
$$
                      \tfrac12\exp[-(k-1)V(s+o(1))] .               \tag{2}
$$
This holds uniformly over all integers $k\ge2$, also conditional on the first $Z$ along almost every field. The coefficient $s$ in (2) replaces the lower bound $s/(2m^3)$ on the two-copy rate at the end of the cap argument.

**Where the pointwise bound applies.** By [TS73 (3), §4](seam73.md), with $j/2$ steps, the density of one tile given its whole coplanar exterior is at most $e^g\nu_{j,L}$, where $\nu_{j,L}(u)=e^{-G_{j,L}}P_L^j(u,u)$. This is an essential pointwise bound on a common full-measure set. It passes to smaller coplanar conditioning fields by averaging. As in AE125i §2 the successive conditional densities therefore give
$$
             p(w\mid x,b)\le e^{rg}\sigma(w),\qquad
             \sigma=\nu_{j,L}^{\otimes r}.                          \tag{3}
$$
It suffices to have (3) almost everywhere for the ordinary row, equivalently for row exteriors times the Haar variables by the finite Gibbs bounds. At exceptional conditioning arguments the kernel can be assigned $\sigma$ without changing this law. We make no claim for arbitrary pinned specifications or for $p(w\mid x,Z)$.

**Compress the two factors separately.** Retain the bottom collar $r_0=r_0(b)$ for now, putting $C=(r_0,Z)$. Let $\mu$ be the law of $b$, $f_b(x,w)=\sqrt{p(x,w\mid b)}$. The cap identity (2) there gives a positive kernel $K(x,w,C)$ and a finite measure $\mu(db)\xi_b(z)dz$ with pushforward $\lambda(dC)$. Its conditional mean of $f_b$ given $C$ is denoted by $h_C$. Then
$$
 \begin{aligned}
 f_b(x,w)&=\int K(x,w,r_0(b),z)\xi_b(z)\,dz,\\
 p(x,w,C)&=K(x,w,C)h_C(x,w)
 \end{aligned}
$$
where the second density uses $dx\,dw\,\lambda(dC)$. This identity uses the two conditionally independent reflected halves given the entire initial row and the finite Gibbs rule inside both boxes. The conditional square root comes from the two equal nonnegative factors after division by their box kernels. The disintegration weights on $b$ are absolutely continuous after averaging in $C$, as needed for (3).

Write $F^\circ(x)=\int F(x,w)\sqrt{\sigma(w)}\,dw$ for the contraction in the hidden variable, leaving any other arguments fixed. For $a(w)=\sqrt{p(w\mid x,b)}$, (3) gives $a\le e^{rg/2}\sqrt\sigma$ and $1=\int a^2\le e^{rg/2}\int a\sqrt\sigma$. Hence
$$
 f_b(x,w)\le e^{rg}\sqrt{\sigma(w)} f_b^\circ(x),\qquad
 h_C(x,w)\le e^{rg}\sqrt{\sigma(w)} h_C^\circ(x).
$$
The second inequality is linear averaging under the indicated disintegration. Integrating $K h_C$ in $w$ now gives $p(x,C)\le e^{rg}K^\circ(x,C)h_C^\circ(x)$. The arithmetic-geometric mean bound of the cap yields
$$
 \begin{aligned}
 \rho_{x|C}(x,x')
 &\le \tfrac12 e^{rg}\int [K^\circ(x,C)h_C^\circ(x')
                         + K^\circ(x',C)h_C^\circ(x)]\,d\lambda(C)\\
 &= e^{rg}\int f_b^\circ(x) f_b^\circ(x')\,d\mu(b).
 \end{aligned}
$$
The equality follows by integrating each $K^\circ$ against $\xi_b$. This is an entrywise bound. Take absolute values of test vectors and lift $u(x)$ to $u(x)\sqrt{\sigma(w)}$ with unchanged norm. The result is at most $e^{rg}\|\rho_{(x,w)|b}\|$ in operator norm. Apply RP125i (3) on the larger base. Deleting $r_0$ costs at most $\exp(C_\beta m^2L^2)$ by the bounded incidence of its links, as in the cap. This proves (1). The six lateral faces alone also satisfy (1) with the extra $2\delta$ in log at the height of the cap's (5), by applying the same argument to its approximate factors.

**Limits and exchange.** Take the ordinary torus limit first at fixed coupling with time length diverging and negligible against every spatial side, on one local subsequence. Work thereafter in the same infinite law. Let $L\to\infty$, $d=d(L)\to\infty$ deterministic, and choose even $j\to\infty$, $j=o(L)$, $j\le d$. Then $g/V\to s$ by RP125i (1). The order-$3/2$ upper of AE125i on $x$ applies to $Z$, the whole coplanar exterior $b_x=(w,b)$, and their joint reading, all contained in the observation outside the short omitted cylinder. The optimized order-$1/2$ lower for these three comes from (1), RP125i (3) on $x$, and monotonicity. Thus the actual product divergences of orders $1/2$ through $3/2$ and the optimized order-$1/2$ divergence all equal $sV+o(V)$. This argument also works for growing odd $m$ if $m^3|g/V-s|+m^2/L\to0$.

For clarity, on the same field put $f_U=\sqrt{p(x\mid U)}$. Under the actual law each of the three log likelihoods against the ordinary $x$ marginal lies in $sV\pm\epsilon V$ except with probability $\le 2e^{-\epsilon V/2+o(V)}$ by the two moments. Given $(b_x,Z)$, all three bounds hold on a set of conditional mass at least $1/2$ outside an exponentially unlikely event. Hence $\langle f_{b_x},f_Z\rangle\ge e^{-2\epsilon V}/2$ there. For the projection $\Pi$ onto the first $\lceil e^{(s+10\epsilon)V}\rceil$ eigenvectors of $\rho_{x|b_x}$, RP125i (5) and eigenvalue ordering give
$$
 E\|(1-\Pi)f_{b_x}\|^2\le e^{-10\epsilon V+o(V)} .
$$
With $T$ the spectral projection of $\rho_{x|Z}$ below $e^{-(s+20\epsilon)V}$, also $E\|\Pi T f_Z\|^2\le e^{-10\epsilon V+o(V)}$ by the rank of $\Pi$. Outside exponentially unlikely events the two errors in norm are each $\le e^{-3\epsilon V}$, forcing $\|(1-T)f_Z\|\ge e^{-2\epsilon V}/4$. Therefore $\langle f_Z,\rho_{x|Z}f_Z\rangle\ge e^{-(s+24\epsilon)V}/16$. Summability for countably many slacks and [EX125i §§2–3](exchange125i.md) now give (2), including the mixed powers on the interval there. In detail the expected conditional affinity against a fresh $Z$ has mean at most $\|\rho_{x|Z}\|$ and dominates the conditional second moment just bounded below. Both have rate $s$ almost surely. The squared common-mass lower of EX125i is the cube of the second moment divided by four times the square of the first. Its $(k-1)$st power bounds twice the error below. The deleted-edge path upper there is uniform in $k$ by summing its exceptional probabilities over all arm lengths. The unconditional lower follows also by averaging before taking the power.

## 2. Just two parallel cubes

There is a test without any lateral observation. Fix an integer $a\ge7$, take $d=\lfloor L/a\rfloor$, and let $x,y$ be identical spatial cube readings of side $L$ at times zero and $d$. Then
$$
 \boxed{\quad \liminf_{L\to\infty} -V^{-1}\log\|\rho_{x|y}\|
                  \ \ge\ \frac{1-6/a}{7}\,s .\quad}                 \tag{4}
$$
By EX125i (4), the same lower holds for $-\log M_k/((k-1)V)$ uniformly in $k\ge2$, where $M_k$ is twice the optimal error. Thus a subexponential lower on the two-copy error, even on a subsequence for one such $a$, would imply $s=0$. Neither an exact exponent in (4) nor the required lower is established.

**The six rectangles.** Use the cap on the single cube of side $L$. On each lateral face take a rectangle of tangential base sites of sizes $h,ah,ah$ with $h=d-6$, the first length in time. Use the three positive tangential links at each of these sites. Keep at least two layers clear of each rim, possible for large $L$. Call these records $U_1,\ldots,U_6$. Apart from $y$ and these rectangles only $O_a(L^2)$ links remain on the cap. Free these by bounded incidence. Thus with $U=(U_1,\ldots,U_6)$,
$$
                     \|\rho_{x|(y,U)}\|\le e^{-sV+o(V)} .
$$
For one rectangle $D$ use $A=a^2h^3=V/a+o(V)$ for its three-volume. Put $e_i=\log[p(U_i\mid x,y,U_{<i})/\nu(U_i)]$ with $\nu=\nu_{j,h}^{\otimes a^2}$ over its $a^2$ constituent cubes. Here $j$ is even, diverges and is $o(h)$. We claim
$$
                         E e^{e_i}\le e^{sA+o(V)} .                 \tag{5}
$$
The expectation uses the true joint law. No simultaneous conditional bound on all six rectangles is required.

Here are details for this rectangular use of AE125i. Use the axis normal to this face as transfer axis. Permuting axes in the **infinite law** is legitimate by the diagonal reflection symmetries of [the plane argument (708)][two]. This step does not interchange the long and short axes of the finite approximants. The amplitude mixture of $D$ given its entire coplanar exterior satisfies $\|\rho_D\|\le e^{-sA+o(V)}$. Indeed complete $D$ to a cube of side $ah$ with $a^3-a^2$ more cubes of side $h$. Apply RP125i (3) to this full cube. Given $D$ and the exterior of the larger cube, (3) here bounds the remaining tiles by $e^{(a^3-a^2)(sh^3+o(V))}$ times the product of their thermal laws. Integrating their square roots against the square root of that product and testing as in AE125i §2 gives the claimed bound first with just the larger exterior, then with the entire exterior of $D$ by projection.

Write $P=P_h^{\otimes a^2}$, $G=a^2 G_{j,h}=sA+o(V)$ and $D_j(u)=P^j(u,u)$. All seam comparisons in [TS73 (5)–(6)](seam73.md) hold for this $P$ with log cost $B=O_{\beta,a}(h^2)$ per step. Indeed the divided full-plane measure uses the same two endpoint factors for $D$. Reconnect each of its $a^2$ cubes independently to periodic for the comparison. Only $O(a^2h^2)$ face terms change per step. Integrating all exterior data defines the positive exterior operator $M$ as in TS73, with $\|M\|\le e^B$ by testing on the product Perron vector of $P$ against the two exterior tests. Thus the joint density of the two $D$ records $u,v$ at signed normal distances $-j,j$ is bounded by
$$
 e^{2jB}P^{2j}(u,v) H(u,v),\qquad
 H(u,v)=\langle f_\cdot(u),M^{2j} f_\cdot(v)\rangle ,
 \qquad \|H\|\le e^{2jB}\|\rho_D\|.
$$
Here $f$ is the conditional amplitude for $D$ given its coplanar exterior. The formula follows by iterating the divided comparison and restoring both endpoint factors, using the Markov property of whole planes.

Now condition on everything outside the open cylinder on $D$ from $-j$ to $j$ with the link convention of AE125i. This conditioning contains $x,y,U_{<i}$ because of the trimmed rims and because the opposite lateral plane is farther than $j$. The ordinary finite Gibbs rule and the same reconnections bound the conditional density on $D$ by
$$
 e^{O(jB)}\frac{P^j(u,z)P^j(z,v)}{P^{2j}(u,v)}
 \le e^{O(jB)}D_j(z)\frac{\sqrt{D_j(u)D_j(v)}}{P^{2j}(u,v)} .
$$
Use Cauchy at the half steps for the last inequality. Averaging the last fraction in the true endpoint law costs at most $e^{2jB+G}\|H\|\le e^{o(V)}$. Divide the density bound by $\nu=e^{-G}D_j$ and average under the actual law. Conditioning down decreases the expected squared-density integral by Jensen. This proves (5).

**Remove all six simultaneously.** For nonnegative unit tests $f(x),g(y)$ set $J=f(x)g(y)/\sqrt{p(x,y)}$. Under the true law $EJ^2=1$. With $E_0=\sum_{i=1}^6 e_i$ we have
$$
 E[J e^{-E_0/2}]
   = \int f(x) g(y) \prod_i \sqrt{\nu(U_i)}\, \sqrt{p(x,y,U)}\,dx\,dy\,dU
   \le e^{-sV/2+o(V)} .
$$
The equality uses the chain of conditional densities. By Hölder,
$$
 EJ\le (E[J e^{-E_0/2}])^{1/7}
       \prod_{i=1}^6(E e^{e_i})^{1/14} (EJ^2)^{3/7}
 \le \exp[-s(V-6A)/14+o(V)] .
$$
Optimize the product test and square. This gives (4). A shorter proof with denominator $1+6a^2$ uses the original cubical AE125i bound on each of the $6a^2$ tiles separately. The other tiles on the same lateral face lie in its coplanar exterior.

At any diverging separation $d=o(L)$ the analogous pair of cubes has the exact rate (2). Indeed omitting all sides at once costs $O_\beta((d+1)L^2)=o(V)$ by bounded incidence. The upper moment on $y$ jointly with the coplanar exterior of $x$ follows as in §1, choosing $j\le d$. Thus the same overlap proof applies. This argument at sublinear $d$ does not bound the deleted density at order $o(V)$ for a fixed positive aspect ratio.

## 3. Why the order of conditioning matters

The loss $e^{rg}$ in §1 cannot in general be replaced by the averaged order-two cost of (3), even when the two-factor identity holds. Use counting measure and integer $M\ge2$. With probability $p=1/M$, let $x=0$ and reveal the uniform $M$-valued $w$ as part of $b$. Otherwise let $x$ be uniform among $N=M^3$ fresh letters and let $w$ be independent uniform. Always reveal $x$ in $b$. Set $C=b$, $K(\cdot,c)=f_c$, and $\xi_b(c)=1_{b=c}$. Then the identities of §1 hold with $\lambda$ the law of $b$. The amplitudes for distinct $b$ are orthogonal on $(x,w)$, giving
$$
 \|\rho_{(x,w)|b}\|=p/M,\qquad
 \|\rho_{x|C}\|=p,\qquad
 E_{x,b}\sum_w p(w\mid x,b)^2/\sigma(w)=2-1/M
$$
for uniform $\sigma$. The actual amplification is $M$, exactly the pointwise price. The example persists with strictly positive factors up to arbitrarily small errors at each size. Add a positive constant to $K$ and $\xi$, then rescale each $\xi_b$ to make $f_b=K\xi_b$ unit. Keep the law of $b$, and generate $C$ given $x,w,b$ with probabilities proportional to $K(x,w,C)\xi_b(C)$. All finite joint probabilities converge to the ones above. For the squared conditional density integral, terms whose conditioning mass tends to zero are bounded by $M$ times that mass, proving continuity there too.

[Finite checks](critic127.py) exercise these calculations, the compressed cross terms and the six-factor Hölder bound. They use no Wilson asymptotics. The proof at fixed coupling determines a rate in terms of an unknown residual and gives two tests for its vanishing. The moving phase returns, the rate of late heat decay and the physical gap remain separate questions.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f97606fc5b05353f7d9754e3dea373e01734ae4e/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md

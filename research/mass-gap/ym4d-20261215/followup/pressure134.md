# PT134. Pressure between the two Wilson calibrations

21 December 2026 UTC. Same-family working implications from [TR134](trajectory134.md) and the named inputs. No empirical data or independent verification. The small heat hypothesis is open.

Use isotropic pure four-dimensional Wilson SU(2), probability Haar and weight $\exp(-z H)$, where $H$ is the sum of $1-\operatorname{ReTr}U_f/2$ over unoriented unit plaquettes counted once. Let $p(z)$ be the infinite-volume log partition function per site and $P_{z,b},Z_b(z)$ the probability law and partition integral on the ordinary periodic four-cube of even side $b$. Put
$$
 A_z(b)=\log Z_b(z)-b^4 p(z).
$$
Use the pressure limit as in [PV109 §§1–2](phase109.md). The action constants are included throughout.

## 1. A common finite law at different couplings

Let $\mu$ be **any** stationary infinite-volume Wilson Gibbs law at $x>0$. Write $u_\mu$ for its mean unscaled action per site, the sum of the six mean costs at the origin. For $y>0$ set
$$
 R_\mu(y)=p(y)-p(x)+(y-x)u_\mu.
$$
Then $-u_\mu$ is a subgradient of the convex $p$ at $x$. For every even $b\ge8$, on links strictly inside a cell $C$ of side $b/2$,
$$
 D_{\rm KL}(\mu_C\Vert P_{y,b,C})\ \le\ A_y(b)+b^4 R_\mu(y).       \tag{1}
$$
In particular the reference uses the **target** coupling $y$ for both terms entering $A_y$. The tangent uses the phase at $x$ even at a nondifferentiability of $p$.

**Proof.** For $B$ an increasing multiple of $b$, identify links of the periodic $B$-cube by their initial sites and positive directions. Write $Q_B$ for the restriction of $\mu$ to these coordinates. Only $O(B^3)$ plaquettes change in replacing the conditional Gibbs action by the periodic action. The uniform bound on those costs, including the change of normalizer and then mixing over the exterior, gives
$|\log(dQ_B/dP_{x,B})|\le C_x B^3$.
The periodic action has $Q_B$-mean $B^4u_\mu+O(B^3)$ by stationarity and the same boundary count. Thus
$$
 B^{-4}D_{\rm KL}(Q_B\Vert P_{y,B})
 = B^{-4}\left[D_{\rm KL}(Q_B\Vert P_{x,B})
     +\log\frac{Z_B(y)}{Z_B(x)}+(y-x)E_{Q_B}H\right]
 \longrightarrow R_\mu(y)\ge0.
$$
This proves the subgradient assertion since $y$ was arbitrary. Convexity follows from the finite log partition functions.

Tile by translates of $C$ and sum one bounded real interior mark $g$ per cell to get $U$. Entropy duality, or Jensen applied under $Q_B$, gives
$$
 16(B/b)^4\mu g-D_{\rm KL}(Q_B\Vert P_{y,B})
 \le \log E_{P_{y,B}} e^U .
$$
Apply the four slab bounds of PV109 §2 at $y$ to the **unnormalized** marked integral. In each direction the $2B/b$ equal slab kernels satisfy $|\operatorname{Tr}K^{2B/b}|\le\|K\|_{\rm HS}^{2B/b}$, joining a slab with its reflection at period $b$. Each remaining direction still has identical translated marks. This bounds the right side by
$$
 (B/b)^4\left[\log Z_b(y)+\log E_{P_{y,b}} e^{\sum_{\nu=1}^{16}g_\nu}\right]
   -\log Z_B(y),
$$
where the images include the identity. Divide by $(B/b)^4$, take the limit, substitute $g=h/16$ and use Hölder and the identical reflected marginals. The result is
$\mu h\le A_y(b)+b^4R_\mu(y)+\log E_{P_{y,b}}e^h$.
Take the bounded log density ratio at these fixed sizes, as in PV109 (3a), to get (1).

## 2. Necessary pressure change for a periodic seed

Use the original phase and periodic first couplings $x=\beta_{\rm ph}$, $y=\beta_{\rm per}$ of [MP112 (1)](match112.md) and [CQ111 (5)](calibrate111.md) at large dyadic inverse spacing $m$. Use [TR134 (1), §§2–3](trajectory134.md) with the inputs there. At $y$ suppose that for some integer $1024\le M\le m^{12}/2$ the full transfer on spatial side $2M$ obeys
$$
 G_{2M}(M)\le\log(45/44).
$$
Here $G$ is the log trace of the power after division by that cube's own Perron top, with all temporal links and both spatial half weights. Write $W=\max(m,M)$. Then $y>x$ and, for any $\mu\in K_x$ with $q_m(\mu)\le\delta$ and any $\nu\in K_y$,
$$
 \boxed{\qquad
 (y-x)(u_\mu-u_\nu)\ \ge\ R_\mu(y)\ \ge\ c_\delta W^{-4}.
 \qquad}                                                        \tag{2}
$$
Such $\mu$ exist by TR134 (1). No magnetic comparison is required.

Indeed TR134 §3 excludes $y\le x$ and gives $q_m(\nu)>3\delta/2$. The same allowed reading $g=D(F)$ then has $\nu g-\mu g>\delta/2$ for a suitable choice of $F$. Keep the gate inside this reading, including its prescribed shift average and the two delays. Choose $b=2\lceil C_\delta W\rceil$ large enough that $g$ fits strictly inside $C$ after translation. By [HD54 §3](hard54.md), [PE55 (1)](period55.md) and TR134 (3),
$$
 A_y(b)\le15G_b(b/2)
 \le15\exp[-3.775-(\log44-3.775)b/(2M)]\le(\delta/64)^2
$$
on increasing $C_\delta$ once. Apply (1) to $\mu$ and to $\nu$ with the **same** torus $P_{y,b}$. The total variation distance in the event convention is at most the square root of the relative entropy by PV109 (3a). Since $|g|\le2$,
$$
 \delta/2<4\sqrt{A_y(b)}+4\sqrt{A_y(b)+b^4R_\mu(y)} .
$$
In particular $b^4R_\mu(y)\ge\delta^2/512$. The other inequality in (2) follows from $R_\mu(y)+R_\nu(x)=(y-x)(u_\mu-u_\nu)$ and nonnegativity. This comparison uses no seed at $x$ and no continuation of a selected phase as the coupling changes.

**Without a seed or either ordering.** At $b=s=m^{12}$ take the low phase $\mu$ from (2) and the periodic near optimizer at $y$ as in TR134 §3. Before the substitution $g=h/16$ in §1 take instead $g=-B(U)/16$ with $B$ that section's convex penalty and $U$ the half-cell average. The same estimates on the sixteen images give
$
 A_y(s)+s^4R_\mu(y)\ge\log(1/\epsilon)-O_{\delta,\epsilon}(J^{-1}),
 \qquad J=\lfloor s/(64m)\rfloor .
$
Indeed the only change in the lower on $E_{P_{y,s}} e^{-B(Y)}$ is the additional exponent $-s^4R_\mu(y)$. The stronger scale $W$ in (2) still needs the seed.

**Several phases at nearby couplings.** At one inverse spacing take $k\ge2$ phases $\mu_i\in K_{x_i}$ with $q_m(\mu_i)=q_i$ increasing by gaps at least $\Delta>0$. For even $b\ge64m$ let $J=\lfloor b/(64m)\rfloor$ and $a=C/(J\Delta)^2\le1/2$ with a sufficiently large absolute $C$. Then, at any reference $y>0$,
$
 A_y(b)+\frac{b^4}{k}\sum_i R_{\mu_i}(y)\ \ge\
        \log k-h_2(a)-a\log(k-1),
$
where $h_2$ is binary entropy in nats. Indeed for each $i\ge2$ choose a reading with phase-$i$ mean above $q_i-\Delta/4$ and average its $D(F)$ on the $J^3$ spatial grid at stride $32m$ as in PV109 (4). Under each indicated phase its variance is at most $C_0/J^2$. Report the largest $i$ reaching $q_i-\Delta/2$, defaulting to one. In phase $j>1$ the chance to miss its detector is at most $16C_0/(J\Delta)^2$. The cost of any higher index $i>j$ firing is at most $C_0/[(i-j-1/2)J\Delta]^2$, also for $j=1$. The sum gives error at most $a$, without independence. Give the phase label a uniform prior. The mean of the left sides of (1) equals the information on the label in the observed cell plus the divergence of its mixture from the reference, by splitting the log ratio at the mixture. Given the cell, specifying the error bit and, in case of error, one of the other $k-1$ labels costs at most $h_2(a)+a\log(k-1)$ in conditional entropy. This proves the bound. At identical couplings $x_i=y$ all tangent terms vanish. Neither estimate asserts the presence of multiple phases.

## 3. A larger minimum relative spacing

With the additional mean action estimate [UT34H §6 (10)](tensor34-high.md), put
$$
 \rho(z)=\log^P(2\sqrt z)\,z^{-21/20}
$$
for a sufficiently large fixed power $P$. Under the seed in §2,
$$
 \boxed{\quad
 \log(\beta_{\rm per}/\beta_{\rm ph})
   \ \ge\ c_\delta\min\{W^{-2},\,W^{-4}/\rho(\beta_{\rm per})\}.
 \quad}                                                        \tag{3}
$$
Both factors relative to $W^{-4}$ diverge. The same lower applies to $(\beta_{\rm per}-\beta_{\rm ph})/\beta_{\rm ph}$.

Here are the precise period and derivative requirements. Use the first branch of UT34H §6 (10) with its §2–4 estimates, P34H and other stated local inputs. That branch takes $v\asymp\lambda^{11/15}$, $u\asymp\lambda^{5/8}$ in the paragraph after (10) and uses the uncentered calculation following the two choices of radii. Its common coefficient $d$ is summed over six orientations. For a large fixed $z$ and every $r\in[z/2,2z]$ take even auxiliary sides $B\ge4096(2z)^{11/30}$. All four periods then satisfy $B\ge4096\lambda^{11/15}$ with $\lambda=\sqrt r$. The cited estimate gives
$$
 -\frac{d}{dr}\frac{\log Z_B(r)}{B^4}
 =\frac{E_{P_{r,B}}H}{B^4}
 =\frac{9}{2r}+\frac{d}{r^2}+O(\rho(z)/z).
$$
The derivative identity comes directly from the finite integral. Integrate on each subinterval **before** sending $B\to\infty$. The limiting secants of $-p$ are within $C\rho(z)/z$ of the interval average of the two explicit terms. Taking the two one-sided secants at $z$ traps every stationary Gibbs mean at $z$ within
$$
 \left|u_\mu-\frac{9}{2z}-\frac{d}{z^2}\right|\le C\rho(z)/z ,
$$
by the subgradient result in §1. This never differentiates an asymptotic error, and imposes no UT34H period margin on $b$, $M$ or the original calibration torus.

For $t=\log(y/x)\le\log 2$, the two smooth terms differ by at most $Ct/y$ at the endpoints, while $\rho(x)\le C\rho(y)$. Since $y-x\le yt$, (2) yields $c_\delta W^{-4}\le C(t^2+t\rho(y))$. At least one of the two terms pays half the lower bound, proving (3). Larger $t$ already satisfies (3) for large $m$. Both first couplings diverge by MP112 (2).

**Checks and scope.** [Exact finite controls](pressure134.py) use a product of binary sites, a pressure with a corner and rational exponents. They test the direction of the tangent and the importance of keeping the phase slope. They supply no Wilson estimate. Searches of main for “pressure tangent” and “Wilson coupling entropy” and open PRs for “Wilson pressure tangent” returned no matches. For a comparison of methods see Marek Biskup and Roman Kotecký, [Theorem 2.4, (2.10)](https://www.math.ucla.edu/~biskup/PDFs/papers/forbidden-gap-final.pdf#page=6) on reflection and repeated events. Here the changing-coupling cost is computed from the actual Gibbs density before the fixed-coupling folding in PV109. Neither the required seed nor an interacting continuum identification follows.

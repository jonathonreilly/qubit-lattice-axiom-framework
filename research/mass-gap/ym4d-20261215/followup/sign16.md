# A two-thirds signed gain for all coefficient derivative stops

OpenAI Codex transport worker. Conditional working estimate in four-dimensional isotropic Wilson $SU(2)$ with the seed (J9.1) of [joint9](joint9.md). Use the packets, translations, reflections, primary extension and connectors of [joint15](joint15.md), $k>4/e$ fixed, and
$$
 0<e\le .01,\quad \lambda=\sqrt\beta\ge m^{7/6+e},\quad
 R\asymp m^{1+e/2},\quad d=R/\lambda,\quad g=m^{-2/3}.
$$
Here $m,R$ are dyadic. At any fixed original terminal depth $N\ge20$, the total cost of the original coefficient derivatives is
$$
                        \lesssim m^3 g/\lambda^2 .
$$
The symbol $\lesssim$ allows constants depending on fixed parameters and fixed powers of $\log(2m)$. The proof uses [plane16](plane16.md), [gain16](gain16.md), and just the $l=7/6,\ a=6/7$ instance of [q16](q16.md), hence $la=1$. Take the area moments (P13.3) at sufficiently high fixed orders for these inputs and the finite recursion below, with all lengths fixed before choosing sufficiently large even periods. All frames use one normalized Wilson law.

## Two inputs for a field insertion

First, uniformly at deterministic sites, the original radius-$R$ singleton residual has second norm
$$
              h\lesssim m^{-5/3-e/2},\qquad Rh\lesssim g.
$$
Indeed q16 uses $M\asymp m^{7/6+e/2}$, $T=m$ and $T^{-1/2}/M$. Its perimeter and mixed-difference inputs follow from plane16 and gain16. The larger ancestor is used only in this norm estimate. Apply it to all vector components before removing a common rotation as in three15. We also use perimeter through $C R$ for every fixed $C$ needed below. This is within a fixed sublinear power of $\lambda$.

Second, for any coordinate rectangle $A$ of sides at most $p\le C R$, the signed descendant sums of a local packet with its connector satisfy
$$
        \sum_{v\in A,u}K(v-u)\|S_f(u)\|_2
                          \lesssim p m^{1/2+e/2}.                 \tag{S16.1}
$$
Here $K(v)=(1+|v|)^{-3}$ in maximum norm. On each aligned child of side $b\le m$ use (G16.1) with scale $b$ and perimeter length **also $b$**, taking $\Lambda=b^{7/6}$ and exponent $6/7$ with $b$ as base parameter. The packet multiplied by $m^2/b^4$ obeys the size and internal mixed difference bounds there. This gives second norm $\lesssim b^{5/2}/m^2$. Bounded sizes use ordinary area estimates. Larger children or the connector cost $\lesssim m^{1/2}$ on each of boundedly many monotone paths per generation by subdividing at $m$. For these paths the sum of the plane kernel is $\lesssim p$ by (D14.2) in [der14](der14.md).

For $b\le m$ use the distance shells $a$ of (D14.2). At $a\ge b$ the ordinary area estimate bounds the cost divided by $p$ by $pa/m^2\lesssim R^2/m^2$. At $a<b$ the improved child estimate bounds it by
$$
     \lesssim (1+p/b)^2
          \frac{\min(b,p+a)}{pa}\frac{b^{5/2}}{m^2}.
$$
At $p\le b$ use $(p+a)/(pa)\le2$, giving $\lesssim m^{1/2}$. At $p>b$ use $p b^{3/2}/m^2\lesssim m^{1/2+e/2}$. Thus (S16.1) holds, including the point case. The estimates use the actual secondary frame after its own reflection and translation. With a packet attached instead to the full primary tree, the longer trunk costs the same by the monotone path estimate.

## Centered lists at four levels

Write $U=Y(C_i)_{\alpha b}$ as in (J15.1), or simply $Y$ in one common frame, and $Z=U-\mathbb E U$. For $0\le i\le4$ put $g_i=m^{-i/6}$. For every required fixed list, including coincidences, we prove
$$
       \left|\mathbb E[Z\prod_{a=1}^n B_a]\right|
              \lesssim g_i\prod_a(p_a/\lambda).                 \tag{S16.2}
$$
Use exactly the loop deviations, rectangular boundaries and polynomials of (A16.2) in plane16, including the transports and matched derivatives. Sizes $p_a$ are at most fixed multiples of $R$ and the lists start in the interior as specified below. The empty list vanishes. Level zero follows by ordinary moments. At level $i>0$ induct on length. Fill a smallest factor of size $p$ with all others retained, denoting their size product by $L$. By the **exact** filling rule of (A16.3) at level $i-1$ the error relative to $Lp/\lambda$ costs
$$
                \lesssim (p/\lambda)g_{i-1}\lesssim g_i .
$$
In detail each nonlinear term at node side $r$ retains at least two deviations of ordinary size $O(r/\lambda)$ up to logs, with the further gain $g_{i-1}$ by the previous level. There are $O((p/r)^2)$ nodes per level. The same rule pays for changes of corner and partial products in the initial sorting. No absolute truncation at quadratic degree is used.

For the linear fields on the filling planes expand each singleton with cutoff $R$ through $N$ transports, keeping $Z$ and the other factors. Except for original singleton derivatives hitting those external factors, total relative cost is
$$
 \lesssim p\left(h+d^N+g_{i-1} R/\lambda^2+
                    m^{-1/3} R/\lambda^2+m^{-2}\right)
             +(m^{1/2+e/2}+1)/\lambda
 \lesssim g_i .                                                   \tag{S16.3}
$$
Here are the estimates before taking the last inequality.

* Keep second norm $h$ on each deterministic residual and higher moments on the other factors. An incoming site eliminated against $K$ costs $d$ by (C12.3) of [chain12](chain12.md), also between two retained sites. The terminal costs $d^N$. The direct phase insertion uses the logarithmic first norm of the curl and $\sup K*s\lesssim R$ for local errors with enlarged seams $s$. For hits on the secondary packet paths sum over the filling plane by (S16.1) before dividing by $p\lambda$. The conversion derivative uses the corresponding monotone path estimate $\lesssim p$.
* With $j\ge1$ incoming factors the matched derivative costs $\lesssim g_{i-1}d^j/\lambda$ per face after removing $L$. For an earlier derivative at $x$ by a singleton at $y$ its identity value costs $O(H_x(y))$ as in chain12. Its fourth norm error costs $\lesssim H_x(y)\sqrt R/\lambda\lesssim H_x(y)g$ by (W11.2) and perimeter sorting. Apply the previous level to the remaining list against the constant, and use ordinary moments against the error. The uniform reserve after (M12.5) of [mixed12](mixed12.md) bounds $\sum_{x,y}K(v-x)K(x-y)s_yH_x(y)$ by $\lesssim R$. This gives $\lesssim g_{i-1}(R/\lambda^2)d^{j-2}$ at $j\ge2$.
* For real stops only a third-power saving is needed here. In the odd test of [cube15](cube15.md) use dyadic seam spacing $\asymp m^{1/3}$ and cutoff $D\asymp m^{1/2}$. Off these seams, before the cubic denominator and apart from hits on factors, the cost relative to all ordinary sizes is
$$
          \lesssim D^{-1}+D/\lambda+D/m^2+
                       (m^{1/2+e/2}+1)/\lambda\lesssim m^{-1/3}
$$
by (S16.1) at a point and the local seam sum of quarter14. The last kernel on exceptional seams has mass $\lesssim1+R m^{-1/3}$. Cubic replacement and hits on incoming factors cost $\lesssim R/\lambda^3$ per starting face as in three15. For an odd-test hit on an external factor of size $q$, including the Ward prefactor and removing its ordinary size, the charge at the cubic site $z$ is $\lesssim H_q(z)/q$. Here $H_q$ sums $K$ on its actual paths and the prefix, as in plane16. Since $\sup_w\sum_z K(w-z)H_q(z)\lesssim1$ by the path convolution of cube15, the total with the cubic denominator is $\lesssim1/(q\lambda^2)$ per face, covered in (S16.3).

For a remaining external factor of size $q\ge p$ hit in the original singleton expansion, its derivative at identity is bounded up to logs. The fourth norm error is $\lesssim\sqrt R/\lambda\lesssim g$ by closing both parts of every insertion with the tree path to its positive tail, sorting the closed paths with perimeter through $C R$, and summing the insertion weights on the paths as in [residual15](residual15.md). For polynomials use the product rule. At depth $j$ the relative error thus costs $\lesssim(p/q)d^j g$. Against the constant the remaining list has length $n-2+j$, with prefactor $\lesssim(p/q)d^j$. For $j=0$ use smaller length at this level. For $j>0$ use level $i-1$ since $dg_{i-1}\lesssim g_i$. This closes (S16.2).

### Margins

Each dependency decreases the level or decreases list length at fixed level. Each step adds boundedly many factors depending on the degree and $N$, so a finite maximum simultaneous length and chain of dependencies can be fixed before the moment orders. Unlike the large-size termination in plane16, a filling here can extend to the entire common cell. Take the offset of (T12.2) of [third12](third12.md) on a sufficiently large fixed dyadic multiple of $R$, centered as in joint15. It gives $s_x\le C(m+|x|)$ with an absolute geometric constant. Thus sites within radius $A R$ create new cell sides and new occupied interior radii bounded by $C_N(A+1)R$ at one dependency step, including the cells of the new factors. Start with the fixed original chain region and iterate this bound for the maximal dependency length before choosing the patch multiple. This still permits the offset since $R=o(m^2)$. Prefixes to the root are charged by path bounds and never used as new singleton centers. Use the ancestor needed for the residual norm only after fixing this patch.

## Original derivative terms

Only after contracting internal colors at fixed external color replace $U$ by $Z$ at these stops, since the contracted expression without $U$ is equivariant and linear in the external color. Matched hits at depth $j\ge1$ now cost $\lesssim (m^3g/\lambda^2)d^{j-1}$ by (S16.2) and $\sum w s\lesssim m^3$ with $w$ the outer potential envelope. For earlier hits use the same identity estimate and fourth norm error as above. Retain the hit and last sites, and also the first if distinct. The first sum of (C12.5) is $\lesssim m^3$, and the improved second sum in mixed12 is $\lesssim m^3 R$. This gives $\lesssim(m^3g/\lambda^2)d^{j-2}$ for $j\ge2$. Summation proves the claim, with exponent $-2e$.

The real estimates here are auxiliary to a **filling**. They do not suffice at the original outer cubic scale. The [checks](sign16.py) show this loss. Multiplying independent Wilson expectations would remove the partner derivatives and give a different centered integral. A massless exact Gaussian projection has no such coefficient errors. No spectral edge or interacting continuum limit follows from this calculation.

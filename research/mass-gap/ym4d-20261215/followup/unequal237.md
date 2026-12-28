# UC237. Unequal Wilson circles remove the rare-row delay

28 December 2026 UTC. This bounded two-copy test needs heat at one earlier length, without a row density estimate. Its sufficient wait is subvolume on the stated Wilson inputs. At an earlier logarithmic length it can give almost maximal apparent loss on an actual gapless Wilson trajectory. Section 4 locates the transition.

## 1. Two permutations with one normalization

Use [TC236](circles236.md)'s ordinary four-dimensional isotropic pure SU(2) Wilson law, probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ once per face, $\beta>0$, periodic spatial side $s\ge8$ even. The transfer $T$ has both spatial half weights and integrated temporal links. Write $P$ for its Perron Markov conjugate, $\pi$ for the stationary row law, $K_j$ for the kernel of $P^j$ against $\pi$. The strictly positive continuous transfer is Hilbert–Schmidt with simple top, positive semidefinite by quaternion expansion and gauge projection. Let $a_i$ be all eigenvalues of $P^{2m}$ in decreasing order for integral inverse spacing $m\ge1$. Here
$$
 a_0=1,\qquad a=a_1=q_m^2,\qquad Z_j=\operatorname{Tr}P^{2jm}=\sum_i a_i^j.
$$
The index counts **pairs of physical intervals**. Take $a>0$ as in [SP235 (3)](shuffle235.md). Otherwise a physical step already kills the complement.

Read antipodes $(X_1,Y_1),(X_2,Y_2)$ on independent ordinary circles of periods $2(n-1)m,2(n+1)m$, respectively, $n\ge3$. Form
$$
 A=K_{(n-1)m}(X_1,Y_1)K_{(n+1)m}(X_2,Y_2).
$$
Let $B',C,D$ be the same expression with both $X,Y$ labels interchanged, only $Y$ interchanged, only $X$ interchanged, respectively. Keep the lengths in their original slots. With $S=A^2+(B')^2+C^2+D^2$, read
$$
 V=\frac{(A-B')^2+(C-D)^2}{S},\qquad
 U=\frac{(A-C)^2+(A-D)^2+(B'-C)^2+(B'-D)^2}{2S}.
$$
All four products use the same endpoints and total length, so the integrated $T$ arcs suffice. Even separate scalar normalizations at the two lengths cancel. Both reads lie in $[0,1]$, and $2U-V=(A+B'-C-D)^2/S\ge0$.

With $H=Z_{n-1}Z_{n+1}$, exactly
$$
 EU=1-\frac{Z_{2n}}H,\quad EV=1-\frac{Z_n^2}H,\qquad
 R=\frac{EV}{EU}=
 \frac{\sum_{i<j}(a_i a_j)^{n-1}(a_i-a_j)^2}
      {\sum_{i<j}(a_i a_j)^{n-1}(a_i^2+a_j^2)} .                  \tag{1}
$$
Indeed the density against $\pi^4$ is $A^2/H$. Each read is invariant under both permutations so inside its integral replace the density by $S/(4H)$. Each square integrates to $H$, each opposite product $AB',CD$ to $Z_n^2$, each other product to $Z_{2n}$ by composition. Expand the traces and cancel every diagonal before summing the two orders of each strict pair. In particular $0<R\le1$ for $0<a<1$.

## 2. A prescribed wait

Let $k\ge1$ be integral, $Z_k\le B$, $d=n-1-k>0$, $\ell=1-a$. Then
$$
 \boxed{\quad
 \frac{\ell}{\sqrt{(1+a^2)(1+B a^d)}}\le\sqrt R
 \le (1+2k/d)\ell+\frac{2(2\log B+2)}d .\quad}                   \tag{2}
$$
Indeed pairs $(0,j)$ have total denominator weight at least $\tau=Z_{n-1}-1$ and individual ratios at least $\ell^2/(1+a^2)$. The other weights total at most $\tau^2$, and $\tau\le B a^d$.

For the upper, use the denominator weights normalized to probability. Put $z=a_i a_j$, $x=a_j/a_i$ on positive-weight pairs. Then $z\le a$, $z\le x$ and $\sqrt R=\|h(x)\|_2$ with $h(t)=(1-t)/\sqrt{1+t^2}$ decreasing and 2-Lipschitz on $[0,1]$. For $0\le t\le a$,
$$
 \Pr(a-z>t)\le B^2(a-t)^d/a^{n-1}\le B^2 a^{-k}e^{-dt/a}.
$$
Use the $(0,1)$ weight below and $\sum_{i<j}(a_i a_j)^k(a_i^2+a_j^2)\le B^2$ above. Thus $a-z$ is dominated in distribution by $a(2\log B-k\log a+E)/d$ for $E$ unit exponential. Now $h(x)\le h(a)+2(a-z)$, $\|E\|_2=\sqrt2$ and $-a\log a\le\ell$. This proves (2).

Fix $0<\delta\le1/4$. Take $d=\lceil\max\{4k,8(2\log B+2)/\delta\}\rceil$, $n=1+k+d$. Then
$$
 \ell\le\delta/4\ \Longrightarrow\ \sqrt R\le5\delta/8,\qquad
 \ell\ge4\delta\ \Longrightarrow\ \sqrt R\ge2\delta.               \tag{3}
$$
The latter uses $Ba^d\le1$. Thus $EV\ge\delta^2 EU$ implies $\|P^{w+m}f\|^2\le(1-\delta/4)\|P^w f\|^2$ for **all** centered $f$ and integers $w\ge0$. For a common total unselected strongly continuous match by fixed-time Grams this gives simple vacuum and physical edge at least $-\log(1-\delta/4)/2$. It does not produce the match or identify a joint limit with a spatial-first construction.

On Wilson take $k=\lceil s/(2m)\rceil$. The finite cube conclusion of [SH170i §4](heat170i.md) on its inputs allows
$$
 \log B=C\log(1+\beta)s^{3-p},\qquad 0.2151298712<p<0.2151298713 . \tag{4}
$$
Thus the sufficient physical wait is $O_\delta(1+s/m+s^{3-p}\log(1+\beta))$, subvolume for fixed $\beta$ and for $\beta\asymp\log m$, $s\ge m\to\infty$. This saves a power over the sufficient [RE216](rare216.md) density scale in TC236 in the spatial-first limit. The SH170i constant is existential. A crude explicit input is $Z_1\le e^{36\beta s^3}$ by [RD236](return236.md). At $L=s/m\to\infty$, if [GA30.5](activation30.md#limits-and-discrimination) holds at the integer anchor $2k\sim C_*\log L$ with $\log B=L^{\gamma+o(1)}$, $0\le\gamma<1$, the wait is $O_\delta(\log L+\log B)$. This last input is open.

## 3. Independent cost and controls

All eight arc evaluations reuse the four endpoints. Permutations give no independent observations. For $u=EU$ both single-trial variances are at most $u$ since $EV\le u$. With exact arcs, $O(1/(\epsilon^2\zeta u))$ independent pairs suffice for additive $\epsilon$ on $R$ at failure probability $\zeta$, $0<\epsilon,\zeta<1/2$, by Chebyshev on each mean at tolerance $\epsilon u/4$. For a decision separating (3) put $u_*=(1-\delta/4)^{n-1}/4$. Accept if $\widehat U<u_*$ or $\widehat V\ge\delta^2\widehat U$ using sample means. With $O(1/(\zeta\delta^4 u_*))$ independent pairs the errors are at most $\delta^2\max(u,u_*)/8$ except with probability $\zeta$. In the first case of (3), $u\ge1-1/Z_{n-1}\ge a^{n-1}/2\ge2u_*$, so both acceptance tests fail on this event. In the second case either $u<u_*/2$ and the first test accepts, or the second accepts by (3). There is no claim for intermediate losses. Haar rejection at period $t$ costs at most $e^{12\beta s^3t}$ proposals in expectation by face counting. If each arc has logarithmic error at most $\rho\le1/4$, the positive four-vector normalized in Euclidean norm changes by $O(\rho)$ and so do both square roots of the reads. At the population level $\rho\le c\delta^2\sqrt{u_*}$ with a sufficiently small constant gives errors below the same mean tolerances by the $L^2$ triangle inequality. No efficient integration is assumed.

* For the reversible bit of TC236 with $a=e^{-2g}$, $R=h(a)^2$ at **every** wait independently of the stationary mass, however small. The false small loss of TC236 (8) disappears. Fixed $g>0$ passes for sufficiently small $\delta$. Both $g=2\pi/L$ and $g=L^{-2}$ fail. A static bit gives zero outside the strict positivity assumption.
* The anchor's age matters. Take the tensor product of the bit at $a=1/2$ with a uniform reset chain having $4^k$ centered levels at $c=1/4$ in $P^{2m}$. These come from the positive transition $r I+(1-r)\mathbf1\pi$ with $r^{2m}=c$. Then $Z_k=2(1+2^{-k})\le3$. At $n=k+1+\lceil\sqrt k\rceil$, the $(0,c)$ total weight is $(1+c^2)c^{\lceil\sqrt k\rceil}$. The $(0,a)$ and $(0,ac)$ weights are negligible by comparison and the remaining weights total at most $\tau^2$. Thus $R\to h(c)^2$, different from $h(a)^2$. A proposed uniform approximation with only $n-k\to\infty$ at bounded $Z_k$ fails.

## 4. A falsely reassuring reading on actual Wilson circles

Take integer $m\to\infty$, $\beta=m^3$, $J=\log\beta$, even $s$ with $L=s/m\sim J^A$ for fixed $A>0$, and $n\to\infty$, $n=o(L)$. On [SQ160i §5](pressure160i.md) and [WS158i (2),(4)](spectrum158i.md), including their chart and transport inputs, the first physical energy tends to zero yet
$$
 \boxed{\quad EU\to1,\qquad
 R=1-\exp\left[-\frac{\pi^2 L^3}{10 n^5}\right]+o(1).\quad}          \tag{5}
$$
In particular at $n\asymp\log L$ we get $R\to1$, with transition at $n\asymp L^{3/5}$. Even a positive fixed measured fraction there can coexist with arbitrarily slow states. This is a power trajectory for testing the method. It says nothing directly about the interacting tuning.

Indeed $\beta\ge s^{2+\epsilon}$ for some fixed $\epsilon>0$ eventually. By WS (4) extended by SQ, $sJ^b E_1\to0$ for each fixed $b>0$ in lattice units, hence $a=e^{-2m E_1}\to1$. WS (2) extended by SQ gives, with $t=2mn$, $h_0=2m$,
$$
 \log Z_n=\log(C_0\beta^{3/2}J)+\tfrac92\log(s/t)+6F_s(t)+o(1),
 \qquad F_s(t)=\sum_{p\ne0}-\log(1-e^{-t\omega_s(p)}),
$$
also at $t\pm h_0$, since every aspect is at most a fixed power of $J$. Here $\omega_s(p)=2\operatorname{arsinh}\big(\sqrt{\sum_{j=1}^3\sin^2(\pi p_j/s)}\big)$, $C_0=1/(16\sqrt{2\pi})$. Thus $Z_{n-1}\to\infty$ and $EU\to1$. Differentiate only the explicit sum. Uniformly for $|v-t|\le h_0$,
$$
 \frac{v^5}{s^3} F_s''(v)=
 \left(\frac vs\right)^3\sum_{p\ne0}
 \frac{(v\omega_s(p))^2 e^{-v\omega_s(p)}}{(1-e^{-v\omega_s(p)})^2}
 \ \longrightarrow\
 \frac1{2\pi^2}\int_0^\infty \frac{r^4 e^{-r}}{(1-e^{-r})^2}\,dr
 =\frac{2\pi^2}{15}.
$$
Use least absolute representatives, mesh $v/s\to0$ and $v\omega_s(p)\to2\pi|y|$ at $vp/s\to y$. The summand is bounded at zero and bounded by $C e^{-c|vp/s|}$ at infinity by the sine lower bound. The integral uses $\sum_{j\ge1}j e^{-jr}$ and $\sum j^{-4}=\pi^4/90$. Integrating against the triangular weight of area $h_0^2$ gives
$$
 \log(H/Z_n^2)= (4\pi^2/5+o(1)) s^3 h_0^2/t^5+O(n^{-2})+o(1)
               =(\pi^2/10+o(1)) L^3/n^5+o(1).
$$
The compact logarithm contributes $-(9/2)\log(1-n^{-2})$. We never differentiate a remainder. Substitution in (1) gives (5) including when the leading exponent diverges. At $n\asymp\log L$, retaining the modes $0<|p|\le c s/t$ gives $\log Z_n\ge c'(L/n)^3$, violating GA30.5.

## 5. What transferred and what did not

Compared [L29 §1](lift29.md), [PC170i (1)](curvature170i.md), [NP171i (1)](near171i.md), TC236 and [TG236](gram236.md). Here $-\log(1-EV)$ is exactly the log convexity excess at the physical separation, while $EU$ removes its undetectable common top. The NP171i lower when applicable has size $c s^3 j^{-3}\min(m/j,1)^2 e^{-C(2nm)/j}$ with $j\lesssim\sqrt\beta$. At the late wait (4) and logarithmic running it degenerates. Searches of main de138ed5e845d9bce916d6c91d4e20b413fc55f6 and open PRs for Wilson unequal circles heat curvature exterior square and Wilson thermal period swap heat loss returned no hits. The targeted literature search on replica heat, spectral gap and Hellinger comparisons supplied no estimate used here.

Reused [the OpenAI record](reading-openai.md). Read the [original build sources at d8a83e9](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints). Euclidean intro.tex 70–123 separates one common label from independent edge labels and tests direct sums. Arithmetic main.tex 431–485 deletes inconsistent repeated indices and locates a low-error identity block. Its dyadic and divisible hypotheses are absent here. Adelic main.tex 401–457 bounds the sum of expected local gaps by one height. Simultaneous main.tex 924–1010 gives two evaluations of opposite entries with exterior degrees differing by one, using the large-copy limit before each further halving. Dedekind main.tex 6080–6140 selects extrema on different sides of a perturbation and fixes one sector before comparing places. In (1) the two opposite and four adjacent terms are contractions of one array. Their common squared norm pays for every pairing. One must use both orderings of the same pair of spectral labels, including tiny weights. No arithmetic product inequality holds by this calculation.

Separately read Levent Alpöge's [outline](https://alpo.ge/remark.pdf) pp. 1, 3 note 4 and 4 items 8–10, 12, 14–16 on iterated theta lifts, multiplicity, divisibility, the common Bessel period, cost per lift and averaging over integral structures. The four permutations reuse one product of periods. They give four contractions and no gain in independent sample count. The distinct December [Alpöge–Anonymous–Claude distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's verification report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) were consulted. Following [the saved record](reading-alpoge.md), read portions of the [unofficial December mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P), M40988 on the integral profile and alternative truncations, M71675 lines 44–60 on metric and arithmetic requirements, M62381 lines 41–70 on square-root rounding, M98999 lines 45–87 on the positive tail beyond the cutoff and splitting the remaining difference. The analogous tail bound in (2) retains the anchor's age. Dropping this charge fails in §3. No archive comparison, Lean replay or arithmetic theorem as premise.

**Decision.** Prefer (3) over the density-dependent sufficient wait for a fixed-fraction test. Attack $EV\ge\delta^2 EU$ there at the same tuning as a total match, or bound the signed second level of TG236 at the earlier logarithmic period. Retire interpreting a large early curvature as evidence for uniform loss by (5). [Finite checks](unequal237.py) test the orbit, small overlaps, multiplicity obstruction and radial coefficient. Same-lineage working mathematics. No uniform physical loss, unique unselected vacuum, total interacting match or general-group result is established.

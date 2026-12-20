# EX107. Normalized waits and large excursions during complete Wilson sweeps

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, same-lineage adversarial reading. Working argument on [VC107 (1)](volume107.md), [BW107 (1)](band107.md) and [CF106 §3](critic106.md). Independent verification open.

## 1. A bound by the heat of the same reading

Use [CT107 §1](clock107.md), including the true Perron normalization, infinite stationary time at each finite cutoff first, and its schedule restrictions. Write $M_t=\langle f,P^t f\rangle$ for a centered unit row function and $L=\lceil\sqrt{s}\log(2+\beta)\rceil$. For every integer wait $w\ge0$ with $M_{2w}>0$,
$$
 D_s(P^w f/\sqrt{M_{2w}})
 \le C(1-M_{2w+L}/M_{2w})
 \le C(1-M_j^{L/\min(j,2w+L)})\qquad(j\ge1).                       \tag{1}
$$
Indeed $D_s(g)\le2\|g\|^2$ by stationarity and $D_s(g)\le C Ld(g)$ by VC107. Split spectrally at $1-1/L$, use the smaller bound on each piece and the squared triangle inequality. Since $1-x^L\ge(1-e^{-1})\min(1,L(1-x))$ on $[0,1]$, this gives $D_s(g)\le C\langle g,(I-P^L)g\rangle$ without commuting the scan and physical transfer. For $M_j>0$ the increments of $-\log M_t$ decrease by Cauchy. Their mean over the last $L$ steps through $2w+L$ is at most their mean over the first $\min(j,2w+L)$. This proves (1), trivial in the second inequality also for $M_j=0$. Thus a positive lower bound on $M_j$ suffices for uniform endpoint persistence when $L=o(\min(j,w))$, with no band restriction on the initial state.

## 2. The maximum over intermediate readings can be much larger

Take even tori in BW107 with $j=m\to\infty$ dyadic, $\beta=C_0 j^6\log^2(2j)$, and a real centered neutral unit $h$ in its band. One complete sweep uses twelve full spatial column colors, by direction and the parities of the two transverse coordinates. Parallel edges of a face have different colors. Run $q=\lfloor j^{3/2}\rfloor$ sweeps, $s=12q$, each time using the changed path. For any prescribed integer wait $w=w_j\ge0$ there are centered neutral unit inputs $u$ such that $f=P^wu/\|P^wu\|$ satisfies
$$
 \|f-h\|=O(j^{-1/2}),\quad d(f)\asymp j^{-1},\quad D_s(f)=o(1),
 \qquad E\max_{i\le s}|f(X_0^{(i)})-f(X_0^{(0)})|^2\ge c q/j.         \tag{2}
$$
Here $i$ counts spatial moves. The maximum reaches the order of $s d(f)$ even as the endpoint loss vanishes. These outputs need only have bounded mean one-step loss times $j$. They need not lie in the exact band.

Fix a spatial plaquette containing an edge $e$ at row zero. Let $Y$ be its half-trace transformed by the continuous Haar half-trace distribution function. Under Haar in $e$ alone, $Y$ is uniform since left and right multiplication and inversion preserve Haar. For $p=1/q$ set $A=\{\{K Y\}<p\}$ with inner braces denoting fractional part. At fixed cutoff choose an integer $K$ so large that
$$
 |\Pr(A\mid\mathrm{rest})-p|\le p/j,\qquad
 |E[\mathbf1_A h^2\mid\mathrm{rest}]-pE[h^2\mid\mathrm{rest}]|\le p/j. \tag{3}
$$
Here the rest includes every raw link except $e$ at zero. Its one-link posterior has density proportional to $\exp(v\cdot x)$ on the unit three-sphere with $|v|\le6\beta$ by the six incident faces. Rotate or invert the integration variable to the plaquette. The densities and densities times $h^2$ then range in compact families in the uniform norm by continuity on compact parameters. The band has continuous representatives since $P$ has a continuous kernel with strictly positive vacuum and the band is finite dimensional away from zero. For each continuous integrand push forward the weighted Haar law under $Y$. Its density is integrable by absolute continuity. On interval indicators the fractional-part test converges to its mean by counting whole periods. Approximation in $L^1$ gives the same on all densities, and a finite uniform net on the original integrands gives (3). There is no uniform frequency requirement across cutoffs.

Put $B=\sqrt{q/j}$, $g=h+B(\mathbf1_A-\pi(A))$. Then $\|g-h\|\le C/\sqrt j$, so $d(g)\le C/j$ by contraction of $(I-P)^{1/2}$. The BW107 band projection retains norm $1-o(1)$, giving the matching lower. Normalization preserves these orders. At the move hitting column $e$ in each sweep, conditional on the past and all other fresh links the law used in (3) is still the one-link posterior. Thus the probability of no hit of $A$ in those $q$ readings is at most $(1-p+p/j)^q$. By stationarity and (3), the union probability of hits with $|h|>B/4$ is at most $16 q p(1+1/j)/B^2=o(1)$. The start is outside $A$ with $|h|\le B/4$ except with probability $o(1)$. Hence with probability at least $1-e^{-1}-o(1)$ there is a change of at least $B/2$ in $g$. Taking instead $p=(\log j)/q$ and $B=(jp)^{-1/2}$ gives diverging excursions with probability tending to one, with the same order of $d$.

For either construction approximate $g/\|g\|$ within $j^{-3}$ by a normalized output after the prescribed wait using the dense range in CF106 §3. This uses positive Wilson kinetic coefficients on gauge invariants and allows the surviving norm to be tiny. By stationarity the expected sum of squared approximation errors on all $s+1$ readings is at most $(s+1)j^{-6}$. This preserves the excursions and physical estimates. VC107 gives the vanishing endpoint bound. This example changes the initial input with the cutoff and wait. It does not contradict [PS105 (2)](period105.md) or give a slow physical eigenmode.

## 3. Two changed-law controls for the order of limits

At $a=1/j$, physical side $j$, take independent fair bits numbered $0,\ldots,r$, $r=\lfloor\log_2 j\rfloor$, each with transition $\Pi+e^{-aE_i}(I-\Pi)$, $\Pi$ the fair refresh. Put $E_0=1$ and use either $E_i=1/2$ or $E_i=2^{-i}$ for $i>0$. At every physical period the log heat is at most $(r+1)\log 2$, passing the **numerical** [GA30.5](activation30.md) allowance. In the countable product limit the finite Walsh characters form a complete basis with energies the corresponding finite sums. Each vacuum is simple. One model has edge $1/2$, the other arbitrarily small positive energies. Neither offers the spatially local relativistic reconstruction of GA30.

For coordinate signs $u_i$ start from $\sqrt{1-e^{-j}}u_0+e^{-j/2}u_r$. Every fixed physical lag $T$ gives limiting pairing $e^{-T}$ in both laws. After $w=2j^2$ steps the ratio of last to first squared weights is $e^{-j+4j(1-E_r)}/(1-e^{-j})\to\infty$. The normalized lag-$j$ pairing tends to $e^{-1/2}$ or $1$, respectively. A fixed-time test on one family misses this difference. No Wilson heat upper, total match or limiting vacuum statement follows.

[Finite checks](excursions107.py) and [recorded output](EXCURSIONS107.txt). These test identities and controls only.

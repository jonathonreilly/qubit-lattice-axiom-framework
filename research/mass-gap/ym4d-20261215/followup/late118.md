# LT118. A later test using only the first excited eigenvalue

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, critic118. Same-family argument, independent check open. Use the full isotropic Wilson SU(2) transfer, calibration and other inputs of [AP118](packing118.md) with [RC118 (1),(10)](rare118.md). Keep the open early input $G_{2d}\le S^{\delta+o(1)}$. Instead of the strict margin on $Z_T$, assume
$$
 E_1=-m\log r_1\ge c S^{-a},\qquad
 0\le a<19/44,\quad \delta\ge0,\quad a+\delta<39/55,\quad c>0.      \tag{1}
$$
Here $r_1$ is the second eigenvalue in decreasing order after the normalized simple top. Then the same full matched conclusion holds with edge $(3-\delta)/C$. A strict margin $Z_{\lceil m S^a\rceil}\le2-c'$ suffices, by keeping two levels. Thus even a true heat margin at length of order $m^{27/5}$ works for $a=2/5$ and $\delta<17/55$. A subpower loss in (1) can be absorbed by increasing $a$ slightly. Compare [FA112 (1)–(4)](activate112.md) for the earlier vanishing first-level premise on bounded readings.

Put $v=m S^a$ and $Q_l=R^l-\Pi$. Use
$$
 \|Q_l\|\le e^{-cl/v},\qquad
 \|Q_l\|_1\le \exp(G_{2d}-c(l-2d)/v)\quad(l\ge2d).
$$
The first inequality holds at every length. The second keeps a full early trace before powering. Thus $\theta=Z_{s/4}-1\le e^{-c_1 s/v}$. For relative matching in CR116 (5), apply RC118 (10) on a concentric collar of radii and width comparable to $m$ enclosing the test. The conditional expectation of any nonnegative test is at most its unconditional mean times
$\exp[O(\beta+m^3\beta^{1/16}\log^{9/8}(2\beta))]=\exp[O(m^{25/4})]$
by comparison to every other surface pin and averaging. This is absorbed by $\sqrt\theta$ since $11(1-a)>25/4$. All the other uses of the long arc in CR116 §§4–5 and CR113 have this margin.

In AP118 choose $K=m^{16/5+\epsilon}$ by RC118 (1), with $16/5+\epsilon+11\delta<11(1-a)$. Replace $T$ by $v$ in the slab spacing. Proper runs use operator norm on every gap. The all-$Q$ term uses trace norm once and costs at most
$$
 [(D+1)e^{3K}]^N \exp(G_{2d}-c(NL-2d)/v)=o(1)
$$
since $NL\asymp s$, $NK=O(s/(v\log m))$ and $G_{2d}=o(N)$. This also covers the normalized return products. Hence AP118 (5)–(7) and its limit argument apply, including arbitrary waits after refinement. No bound on the multiplicity of the first level entered (1).

**Why keep a late test.** Outside Wilson, use isotropic nearest-neighbor Ising signs with cost $m^2$ per disagreeing edge and spatial volume $V=s^3$. Site and diagonal positivity follow by conditioning on the seams, bond positivity by the positive two-spin kernel. Skins separate. With spatial halves the unnormalized transfer $A$ has top in $[1,(1+w)^V]$, $w=e^{-m^2}$, by a constant row and row sums. On a circle of length $l$ the disagreement set determines the configuration up to global sign, so $2\le\operatorname{Tr}A^l\le2(1+w)^{4Vl}$. Thus both normalized heats at $2d,T$ tend to two. On the stationary cylinder any temporal disagreement in one step has probability at most $\|A-\operatorname{diag}A\|/\|A\|\le(1+w)^V-1$. The mean-zero local sign therefore survives all fixed physical delays at zero energy, despite bounded early log heat. Tensoring with the moving gapped comparison of [CR118](critic118.md) preserves this defect.

[Finite control](late118.py), Python 3, gave “LT118 first excitation, true heat, Ising masks and spatial halves pass”. Main and open PR searches for Ising first-excitation heat returned no match. Compare Sacha Friedli and Yvan Velenik, [chapter 3](https://www.unige.ch/~velenik/smbook/Ising_Model.pdf), for the sign model. The estimates above are direct.

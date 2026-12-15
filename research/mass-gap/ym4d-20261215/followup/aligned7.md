# A finite recurrence without a continuum momentum list

OpenAI Codex lead, building on the audit worker's check of the premises. Here are two ways to run the [sparse growth test](rare.md) without assuming that the shifted partition functions converge to a common continuum representative or that the lattice momenta are tight. The first uses a [finite joint distribution](pair7.md). The other keeps the earlier score and uses a return translation at a single mesh. The price is a hypothesis on specific aligned families of **finite** meshes. Neither probability hypothesis has been proved.

## Common choices and conclusions

Use the integers $L_i,u_i,q_i,\ell_i$ of (S4), starting at any sufficiently large $L_0$, and set $u_0=u_1$. In all the finite tests at a mesh $a$ choose a common even scale $b$ with $ab\to1$ such that $b$ is eventually divisible by every fixed integer. For instance use $b=d!\lfloor1/(ad!)\rfloor$ where $d$ is the largest integer with $d!\le a^{-1/2}$ at fine meshes. These are auxiliary boxes at exactly the original coupling. They need not divide the supplied physical period. Write $n_i=bL_i$, $t_i=bu_i=2m_i$.

Assume a fixed finite $B_0\ge0$ and, for every fixed finite prefix $1,\ldots,k$, cofinally many physical periods with arbitrarily fine meshes at each on which simultaneously

* $\log M_{m_0}(n_0^3)\le B_0$, and
* at every step in the prefix at least one of the tests below holds on that mesh.

A prefix can use a cofinal family depending on its length. No uniformity as $k\to\infty$ in the mesh threshold is required. Strict slack allows the tests to come from ordered lower limits on a **common** family. In particular one may use thresholds $16/\sqrt{q_i}$ for A and $3/\sqrt{q_i}$ for B in such lower limits, with the other assumptions eventual. Separate lower limits optimized on unrelated families are insufficient.

**A.** With $\beta\ge2400$, $j=\lceil6\log n_i\rceil$ and $g=(n_i/q_i,n_i/q_i^2,n_i/q_i^3)$, require the affinity $A(g)$ of the two actual binned collars in (P7.1) to be at least $15.6/\sqrt{q_i}$.

**B.** Require the physical fraction $p_i$ of (S1) above threshold $26/27$ to be at least $2.96/\sqrt{q_i}$. For the optional binned version take $j=\lceil 6\log n_i\rceil$. Another sufficient input, when $\beta\ge2400$, is a fraction at least $2.99/\sqrt{q_i}$ for the conditional score of (B7.2) above $0.97$. Indeed $0.97>26/27$, and the discrepancy probability is at most the mean square error divided by the squared threshold difference.

**Conclusion conditional on these inputs.** The heat test (1050) in the [pinned Wilson notebook](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md#L17243) holds at one fixed index, with a fixed heat constant, for cofinally many periods and arbitrarily fine meshes there. Importing its Theorems 499 and 144 and **all** the matched setting of Proposition 32 gives a positive translation gap in every nontrivial phase covered by those hypotheses. The detector assumes vacuum uniqueness in a phase. No existence, nontriviality, uniqueness of the phase or uniqueness for a periodic mixture follows. This is a conditional SU(2) argument only.

## A uniform number of relevant frequencies at each fixed shape

Fix any prefix. Apply the finite-rectangle inequality (105) at time $v=m_0$ in each of three directions and then decrease the trace by increasing the time. This gives
$$
 \log M_{m_i}(n_i^3)
       \le (n_i/(n_0-v))^3 B_0.
$$
This shape-dependent upper bound is finite independently of the mesh. It controls $G$ in the bin and pair estimates, so their errors vanish for the fixed prefix, taking only finer admissible meshes. In A, (P7.1) now yields
$$
 Z(q_i^3t_i;n_{i-1}^3)/Z(t_i;n_i^3)\ge 1.9/\sqrt{q_i}.              \tag{A7.1}
$$
Indeed the cost of eight leaves $15.6-8(1.9)=0.4$ for the error coefficient.

For B suppress the shape index. To handle arbitrarily high lattice momenta, let $B$ bound $M_m$ as above, $w=(q^2,q,1)$ and $\tau=1/(8000\sqrt q)$. Pick integers $K\ge4B^2/\tau$ and $R\ge2\pi/\sqrt\tau$. In a common eigenbasis of $T$ and translation by $w$, keep the first $K$ decreasing normalized eigenvalues $\rho_i$ of $T$, including the top. The omitted weight $\sum_{i>K}\rho_i^{2m}\le B^2/K$ by monotonicity. Among powers $0,\ldots,R^K$ of the translation, two put the leading phases in the same product box of side $1/R$ in turns. Their positive difference $d\le R^K$ gives
$$
 1-\phi(dw)\le \tau/2+2 B^2/K\le\tau.
$$
Here $\phi$ is the normalized translated trace in (S3), real by kernel positivity. Use $1-\cos x\le x^2/2$ and $M_{2m}\ge1$. This stride can depend on the actual spectrum. Nonetheless $d\mid n/q^3$ on all sufficiently fine admissible meshes because $R^K$ is bounded **at the fixed shape** and $b$ absorbs every integer up to that bound times $q^3$. No computational efficiency is implied.

Thus $g=(n/q^3)w$ belongs to the group generated by $dw$. The first-crossing proof of (S3) only needs this one generator. Along its orbit the successive distances from the initial prediction change by at most the one-step distance by equivariance. On an accepted row they cannot cross $\sqrt{2/3}$ if that step is at most $1/20$, by (S2). The exceptional probability is at most $800\tau$. Hence
$$
 \phi(g)\ge \tfrac23(p_i-800\tau)\ge 1.9/\sqrt q.
$$
Lemma 147 of the notebook gives (A7.1) again. A small return by itself would be insufficient. On a circle of size 24 with $q=2$ the parity character returns exactly at stride two along $w$ using its third coordinate, yet the target advances by three and reverses the character.

## Growth on a single mesh

Use the finite log partition function $F(t,n)$ after subtracting the infinite-volume log density at that coupling times the volume. The subtraction cancels in (A7.1). Write $g_0(t,n)=\log M_t(n^3)$ to distinguish the heat log from the translation. The transfer gives $F(t,n)=t e(n)+g_0(t,n)$ with $e(n)\ge0$ since the bulk density is the infimum of finite densities by monotonicity in every side. With $v\le n/2$,
$$
 n e(n)\le F(n,n)\le 15g_0(v,n).
$$
This is the finite part of the proof of Lemma 529. Enlarge each cube side successively to $W$. With $s$ sides previously enlarged the drop in log density multiplied by $n^4$ is at most $(n/W)^s g_0(n;W^s,n^{3-s})$ by the ground-state lower bound at the new length. Lower the heat time to $v$, use (105) on the enlarged spectators, sum $(n/(n-v))^s$ for $s=0,\ldots,3$ and take $W\to\infty$ at fixed cutoff.

It follows that $F(t_0,n_0)\le (1+15u_0/L_0)B_0=:H_0$. Since $t_{i-1}\le n_{i-1}/2$, $t_{i-1}\le q_i^3 t_i$ and $q_i^3 u_i/L_{i-1}\le1/(64\ell_i)$, (A7.1) and the same cube bound imply $F(t_i,n_i)\le H_i$ on this prefix, where
$$
 H_i=(1+15/(64\ell_i))H_{i-1}+\tfrac12\log q_i-\log 1.9 .
$$
Only these deterministic majorants are iterated indefinitely. As in (S4), $\log L_i/\ell_i\to4/3$. For any late starting index drop the subtraction and telescope the half-log increments, bounding all multipliers by the infinite tail product. Divide by $\log L_i$, take limsup and move the starting index to infinity. The tail product tends to one by geometric growth of $\ell_i$, so $\limsup H_i/\log L_i\le1/2$. Consequently $H_{i-1}\le\ell_i$ eventually and
$$
 H_i\le\tfrac12\log L_i-i(\log 1.9-15/64)+O(1).
$$
Since $(\log u_i)/(2i)\to\log(4/3)<\log 1.9-15/64$, choose a **fixed finite** index $k$ with $L_k/u_k>C B_*^2$ for the absolute constant of (1050) and $B_*=\max(2,\exp H_k)$. Now use only that prefix. Then $M_{t_k}\le B_*$, $t_k\ge3$ and $n_k$ grows unboundedly at each selected period. Theorem 499 would yield (428) for $r=\lceil16B_*\rceil$ at some length in $[n_k,C(B_*)n_k]$. Its physical length stays bounded by $2 C(B_*)L_k$ as required by Theorem 144.

The [finite checks](aligned7.py) test return phases, divisibility failures and constants. Even a vanishing error at every fixed shape leaves the central open estimate untouched. Test A asks for overlap of two finite-record laws, not a probability of matching independently redrawn microscopic links.

### Finite negative control

In the initial numerical trial $L_0=10^{30}$ and a synthetic $H_0=40$ gave $\tfrac12\log(L_{26}/u_{26})-H_{26}\approx-2.982$. The trial failed to give a positive margin at that index. A later trial used $H_0=34$ and gave about $+3.111$. [Both runs](PAIR7.txt) are now included. The proof allows the stopping index to depend on the starting bound. Neither numerical sign tests the unknown constant in (1050), derives a Wilson starting bound, or verifies either lower bound. The integer cube root in the script uses the floating-point approximation to the log in (S4).

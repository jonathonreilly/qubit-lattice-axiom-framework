# MP303. Matching every shorter heat while changing the slowest direction

30 December 2026 UTC. Working comparison on positive transfers and a local spin model. [Exact checks](moments303.py). Same family, separate context. No independent verification. The results below distinguish scalar data from the off-diagonal kernels in [PC302](calibrate302.md). No Wilson counterexample is claimed.

## 1. Every shorter trace and every single diagonal

For every even integer $M\ge 2$ put $q=M^6$, $r=1-M^{-2}$. Define positive integers $c_l$ by
$$
 \prod_{j=0}^{M-1}(1-q^j z)=\sum_{l=0}^{M}(-1)^l c_l z^l .
$$
On the same uniform product space $X=\prod_{l=0}^M\{1,\dots,c_l+1\}$ take the two stochastic kernel densities
$$
 k_\epsilon(x,y)=1+\sum_{l\equiv\epsilon\ (2)}
 r q^{-l}\big[(c_l+1)1_{\{x_l=y_l\}}-1\big],\qquad \epsilon=0,1 .
$$
The bracket is the projection to centered functions of coordinate $l$, of rank $c_l$, orthogonal to the constants and to all the other brackets. Both kernels are positive semidefinite and strictly positive pointwise since $r/(1-q^{-2})<1$. Their Perron eigenvalue is one, simple. For the operator $P_\epsilon$ write $z_\epsilon(t)=\operatorname{Tr}P_\epsilon^t$, $\rho_\epsilon=\|P_\epsilon|_{1^\perp}\|$. For every positive integer $t$ the kernel density of $P_\epsilon^t$ has constant diagonal $z_\epsilon(t)$. Thus
$$
 z_0(t)-z_1(t)=r^t\prod_{j=0}^{M-1}(1-q^{j-t}),
 \qquad z_0(t)=z_1(t)\quad (1\le t<M).                            \tag{1}
$$
All shorter scalar heat ratios and even the diagonal densities agree. The normalized thermal pin is uniform at every period for both transfers. In contrast,
$$
 z_1(M)-1\le \prod_{j=0}^{M-1}(1+q^{j-M})-1
 \le e^{1/(q-1)}-1\le 3/q,\quad z_0(M)-1\ge r^M,\qquad
 \rho_1^M=(r/q)^M,\quad \rho_0^M=r^M\longrightarrow1 .             \tag{2}
$$
Here $z_0(M)-1\to 1$ also follows by bounding all $l>0$ together by $3/q$. In particular the two alternatives eventually straddle the [OR263 (1)](orbit263.md) seed. Any predictor given only the common data of (1), including the exact shorter diagonal kernels and arbitrarily many independent single pins, has worst-case absolute error at least half the separation for deterministic output. For randomized output and smaller tolerance, at least one alternative has success probability at most $1/2$ by disjointness of its success intervals. This is a statement about recovery on the class, not about the usefulness of particular small upper bounds. The off-diagonal information used by PC302 is different. Averaging $k_\epsilon$ against the centered first coordinate already distinguishes these examples.

## 2. Waiting, small weights and different limits

At each finite $M$ the worst norm ratio $\|P^{a+M}f\|/\|P^a f\|$ on centered, nonzero survivors is exactly $\rho^M$ for **every** integer $a\ge0$. An eigenvector attains it. In model zero take a unit centered sign on coordinate zero with arbitrarily small nonzero coefficient and add a centered unit on coordinate two. After sufficiently long waiting the ratio approaches $r^M$ for any such coefficient since the competing eigenratio is $rq^{-2}$. For a rare-event version give coordinate zero masses $p,1-p$, $0<p<1$, replacing its bracket by $1_{\{x_0=y_0\}}/\pi_0(y_0)-1$ with those masses $\pi_0$. Positivity and the two spectra persist. The centered indicator has squared norm $p(1-p)$. The diagonal agreement need no longer hold.

For a nontrivial positive-energy comparison tensor both uniform alternatives with the same fair two-state refresh of centered level $e^{-4/M}$. All equalities of shorter traces and diagonal data persist. The odd alternative still passes the seed eventually since $1+e^{-4}<10/9$. With $t/M\to T>0$ only the common bit persists in that alternative. In the even alternative coordinate zero also persists, with eigenvalue tending to one. All other nonzero levels with any fast factor are bounded after powering by $q^{-t}$. The limiting transfers on these persistent coordinates have respectively a simple vacuum with gap four, and an additional zero-energy direction. This comparison of time semigroups retains the sign when it survives.

A gapless example with a simple limiting vacuum instead tensors $\lfloor\log M\rfloor$ independent instances of (1), changing $r$ in instance $j$ to $r_j=e^{-1/(Mj)}$ for $1\le j\le\lfloor\log M\rfloor$, keeping the common bit. The positivity test holds for all sufficiently large $M$ since $1-r_j\gg q^{-2}$. The odd alternative still passes by $(1+3/q)^{\lfloor\log M\rfloor}\to1$. On the fixed product cylinders of persistent bits of the even alternative a finite sign product indexed by a subset $J$ has limiting energy $\sum_{j\in J}1/j$, plus four if the common bit is present. These products are total in the infinite fair product space by density of cylinders. Only the constant has zero energy and there is no positive lower edge. This specifies the completion used for this comparison, without asserting that every moving cutoff vector is represented. None of these abstract row limits is a relativistic field construction.

## 3. Geometry and costs

As in [JP262 §5](parity262.md), give each site of a four-dimensional torus one $X$ variable per axis and use the kernel density of §1 between corresponding species on each bond in its own direction, with product probability measure. This is a homogeneous nearest-neighbor model invariant under simultaneous axis and species permutations and coordinate reflections. In any time reading the three spatial species supply a rank-one spectator factor because their row weights split into spatial halves. After Perron normalization the time species give $N=s^3$ independent chains on a spatial cube of side $s$. Hence
$$
   Z_\epsilon(t)=z_\epsilon(t)^N,\qquad
   \rho(P_{\epsilon,\mathrm{cube}})=\rho_\epsilon                     \tag{3}
$$
where $\rho$ denotes the centered norm. The normalized scalar heats agree at every positive integer $t<M$ on every side. The homogeneous model also matches the normalized trace with a spatial permutation preserving the spectator vacuum when every cycle length $b$ satisfies $bt<M$, since each cycle contributes $z_\epsilon(bt)$ by contraction. This includes all products of spatial half shifts at $2t<M$. Reorientation is exact within each model. Raw rectangular partitions agree when every axis length is less than $M$, by factoring the lines. The spectator probability laws can differ. There is no claim of common full pin laws for these four-dimensional models. On $s=2M$ the odd heat tends to one at $M$ while the even heat diverges. The local alphabet grows and the homogeneous model has too much short heat for the Wilson power bound.

We can preserve the **numerical size** of both the [SH170i §4](heat170i.md) heat ceiling and [PC301 §1](slab301.md) log cross ceiling by sacrificing unit translations. Set $M=L^{10}$ for even $L$ and $h=L^9$. Keep a line active only when its three transverse coordinates are multiples of $h$, using density one on inactive bonds. Take aligned sides $s\ge 2M$ divisible by $h$. The rule preserves coordinate reflections, axis permutations and translations by $h$. Equation (3) holds with $N=(s/h)^3$. The normalized ordinary heat comparison still holds through $M-1$ and separates at $M$ on $s=2M$.

Indeed $\log z_\epsilon(t)\le C M^2\log M$ for all $t\ge1$ by the coefficient product at $z=-1$. For $t\ge M$ the $l\ge1$ terms cost at most $(3/q)q^{M-t}$ in the trace, and the $l=0$ term at most $e^{-t/M^2}$. For every fixed $0<p<1/2$ this gives
$$
 \sup_{t\ge1}t^p\log z_\epsilon(t)
 \le C_p(M^{2+p}\log M+M^{2p})\le C'_p h^3,
 \qquad \log Z_\epsilon(t)\le C'_p s^3 t^{-p}.
$$
Here and throughout $t$ ranges over integers. Each one-line kernel density at any such $t$ lies between $1-r/(1-q^{-2})\ge 1/(2M^2)$ and $z_\epsilon(t)$. The stationary cylinder transfer has the same active lines and independent refreshed spectators, so its absolute log cross ratio is at most $C N M^2\log M=O(s^3 M^{-7/10}\log M)$. At $\beta\asymp\log M$ this is below even the smallest scale of the PC301 ceiling for all large $M$. This parameter comparison imposes no Wilson action on the spins.

For [GA30.5](activation30.md#limits-and-discrimination) set $m=M$, $s=M^2$, $t$ even with $t/M\sim C_*\log(s/M)$ for fixed $C_*>0$. In either geometry the odd $\log Z_1(t)\to0$ since $N$ is polynomial and the $q^{M-t}$ bound applies. The even $\log Z_0(t)\ge N\log(1+r^t)$ with $r^t\to1$ grows faster than $(s/M)^\delta$ for every $\delta<1$. Thus even matching all sub-$M$ scalar data along with the two ceilings in the diluted example does not determine whether this long-period upper holds.

**Sources and decision.** Compare Yujia Jin, Christopher Musco, Aaron Sidford and Apoorv Vikram Singh, [Appendix B, Lemma 20 and proof](https://proceedings.mlr.press/v195/jin23a/jin23a.pdf#page=19). Their two cycle systems have matching short return moments because a shorter walk cannot wind, and removing the common spectral multiset preserves moment matching. They study normalized spectral distributions in Wasserstein distance. Here integer multiplicities cancel shorter powers on a geometric progression and the unnormalized trace and extreme level separate together. No external estimate enters. Targeted default-branch searches for Prouhet, q-binomial, Wilson heat moments and Krylov Wilson moments returned no result. Open-PR searches also returned broader recovery and record-consolidation items. No completeness or priority claim.

Keep the off-diagonal comparison in PC302 or seek direct control of the long-lag kernel, for example its inverse normalized overlap averaged over both ends. A successful Wilson argument must exploit additional structure or sharper values than the common data used here. An actual physical upper, a total nontrivial Wilson match and the unselected vacuum remain open.

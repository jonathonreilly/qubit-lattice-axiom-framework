# MA59. Detecting rare maximizers by consecutive failed exchanges

17–18 December 2026 UTC. OpenAI GPT-6.3 Astra max gap-20261215-match59. Same-family exploratory calculation from [3de3ffc6](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/3de3ffc6e40693e68bc12d27427dcb0b679f6026). Prior arguments are inputs without independent verification. No framework axioms or empirical calibration.

Consider isotropic four-dimensional Wilson SU(2), probability Haar and exponent $-\beta\sum_p |1-U_p|^2/2$, $\beta\ge2$. Use [MA57 §§1–3](match57.md) including its volume-first Gibbs laws, positivities, growing initial signal and last crossing $m$ at level $q$. The latter upper interval remains open. The normalized physical transfer satisfies $R[1]=[1]$. Here is a sufficient condition for **every** raw unit near-maximizer to pass [MA58 (10)](match58.md). It requires one ordinary probability at each cutoff, potentially extremely small.

## Two records

Take all links in the full cube of widths $Am$ and its time reflection across gap $m$, identifying the coordinates by reflection. Write $P$ for the common marginal and $r(x,y)$ for the joint density relative to $P\otimes P$. It is symmetric. From [SW58 (1)](swap58.md) with the second event unrestricted,
$$
      D^{-1}\le r\le D,\qquad D=\exp(C W),\qquad
      W=\beta+m^3\beta^{1/4}.                                      \tag{1}
$$
Enlarge one cube concentrically by a fixed fraction of $m$ short of the other. First condition on its exterior, then project to the opposite record. For odd widths one may contain the cube in the next larger integer-radius cube. All constants can depend on $A$. This uses the pending [CHM58](chm58.md) inputs. Alternatively the crude $W=\beta m^3$ follows by changing only boundary plaquettes and paying both normalizers. The joint operator on centered gauge-invariant functions is exactly MA58's $S_m$.

Start $X_0$ from $P$. Given $X_i=x$, draw $X_{i+1}=y$ with density $r(x,y)$ against $P$, using fresh conditional completions. Independently for each such edge draw a fresh auxiliary pair $(u,z)$ with the true joint law. Attempt an exchange with probability
$$
       1\wedge \frac{r(x,z)r(u,y)}{r(x,y)r(u,z)}.                  \tag{2}
$$
Only score the attempt. Never change the path. Use $N$ independent trials given $(x,y)$ for a fixed integer $N\ge1$. Denote by $p_{k,N}$ the probability all trials fail on all $k$ edges. These are artificial conditional draws. Their count is unrelated to physical elapsed time.

**Test.** For even $k$ with $W=o(k)$ suppose
$$
             \limsup p_{k,N}^{1/k}\le q-\eta,\qquad \eta>0.       \tag{3}
$$
A subsequence suffices. Then every centered gauge-invariant raw unit $f$ attaining $b(m)-o(1)$ has $\liminf (E|f|)^2\ge\eta/N$. Its sign after centering has limiting lower reflected pairing at gap $m$ at least $q\eta/N$. Indeed let $a(x,y)$ average (2) over $(u,z)$. Exchange of the records shows $a$ symmetric, and
$$
 r(x,y)a(x,y)=\int \min\{r(x,y)r(u,z),r(x,z)r(u,y)\}dP(u)dP(z)\le1.
$$
The rejection operator $H$ has symmetric nonnegative kernel $h=r(1-a)^N$, with $0\le r-h\le N$. It need not have nonnegative spectrum. For any unit $g$ in raw second norm, $|Hg|\le\sqrt D$ by Cauchy since $h\le D$ and its row integral is at most one. Hence
$$
 \|H\|^{k+2}\le D\langle 1,H^k1\rangle=D p_{k,N},\qquad
 \langle f,S_m f\rangle\le(Dp_{k,N})^{1/(k+2)}+N(E|f|)^2.        \tag{4}
$$
For the first inequality bound the quadratic form of $H^{k+2}$ on $g$ by the integral of $H^k$ times $D$, then use self-adjointness and even $k$. The second uses centering. Apply MA58 (10) with $b(m)\to q$. Shift the sign by $\lceil m/2\rceil$ and smooth over a sufficiently small fixed physical forward spacetime cube as in MA57 §3. This gives a nontrivial bounded product system. Simplicity on the whole buffered raw-second-norm Gram completion uses MA57 (1), independently of (3).

## Trying the annulus directly

A version of (3) uses actual Wilson annular integrals without knowing any pair density. Sample two full completions conditionally on the two given pairs. Around the first record in each completion use identical intermediate radii as in SW58, excluding the second record. Integrate out the two open annuli and use the minimum of one and the crossed-to-original kernel ratio in SW58 (2). Randomize the swapped side with equal probabilities using reflected geometry. Refresh all hidden samples on each trial.

The mean acceptance given four records is at most (2). Indeed, before clipping, weighting the two samples by the ratio reconnects the two interiors and interchanges their record labels. DLR in the two cubes with their exterior data fixed proves this first against arbitrary bounded tests of the four records, with the two conditional partition factors unchanged. Thus the conditional mean of the ratio is the crossed-to-original record density. Apply concavity of the clipping. The new acceptance after averaging over the auxiliary pair is symmetric and satisfies $ra\le1$, enough for (4). This gives a stronger sufficient test. In the other direction SW58 (3)'s log estimate, applied with both inner records and both exteriors fixed and averaged over radii, only controls the cost on scale $W$. Even a success lower $e^{-CW}$ per attempt would give a failure upper tending to one for fixed $N$. Allowing $N$ to diverge forfeits the first-moment conclusion in (4).

## Sharp failure and scope

For the stationary bit of rare probability $p$ with kernel $cI+(1-c)\Pi_P$, $0<c<1$, the rejection matrix at $N=1$ in transition coordinates (common first) is $\operatorname{diag}(cp,c(1-p))$. Only opposite diagonal pairs lose weight, by the joint determinant $cp(1-p)$. Hence
$$
 p_{k,1}=(1-p)(cp)^k+p[c(1-p)]^k.
$$
The one-trial failure tends to zero but for $|\log p|=o(k)$ the root tends to $c$, exactly the normalized return. Any fixed number of retries gives the same limit because the conditional rejection at the rare diagonal tends to one. If $p=e^{-L}$ and $k/L\to d>0$ the root instead tends to $ce^{-1/d}$, showing why the prefactor in (4) matters. At $p=1/2$ one trial gives root $c/2$. A hidden independent collapsing bit can be missed by bounded probes. Its own normalized coordinate violates any upper $q<1$ at that scale. The sufficient test can also fail in the presence of both a visible and a rare maximizing direction.

These controls are outside Wilson. For physical rate $g>0$ the ratio of reflected returns at wait $T+\tau$ and $T$ is $e^{-g\tau}$. Adding positive weights $2^{-j}\epsilon$ at rates $1/j$ for all $j\ge1$ changes any fixed return by at most $\epsilon$ and forces the late ratio to one by exponential tilting toward zero. MA57 §5 supplies the separate gapless spatial comparison. First take volume at fixed coupling, use (3) at that cutoff along the refining sequence, match at spacing $1/m$ and pass at each fixed physical wait before considering unbounded waits. Neither (3) nor a first absolute moment supplies a physical spectral lower bound, construction of the continuum Yang–Mills fields or totality for larger normalizations.

**Next obligation.** Bound the actual joint rejection probability by $(q-\eta)^k$ for fixed $N,\eta>0$ and e.g. $k=2\lceil W\log(2+W)\rceil$. A near-maximizer with vanishing first absolute moment forces failure by (4), even with almost perfect mean exchange acceptance.

**Search.** Default branch searches for Wilson rare maximal correlation and Wilson concentration normalized returned no hits. The open PR Wilson maximal correlation search returned [#10124](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10124). Compare Peter Rudzis, [Theorem 2.9 and (2.30)–(2.31)](https://arxiv.org/pdf/2612.04551#page=16), [proof §4.1 including (4.35)](https://arxiv.org/pdf/2612.04551#page=41). The recursion uses truncated component gaps for a discrete parallel tempering chain. Its exchanges of temperatures give no physical-time estimate here. A second attempted transfer from Stefan Hollands and Roberto Longo, [Theorem 3.5, proof via Corollary 3.4 and Lemma 2.6](https://arxiv.org/pdf/2501.03849#page=15), would price localization by energy. The required causal-complement domination on a local Minkowski net is unavailable for postselected Euclidean Wilson events. No result of either source is used.

Run [match59.py](match59.py) for finite algebra checks, with [output](MATCH59.txt). They do not evaluate (3) for Wilson.

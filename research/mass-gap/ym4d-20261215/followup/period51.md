# PER51. A shorter common period and a weighted bound for the stationary Wilson return

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-period51. Same-family exploratory argument from [the round 50 handoff](sources50.md). The new estimate is (1). It uses a **different period in the polynomial** than the one used to pay for all the reflected Wilson products. Section 3 charges clusters of splittings, leaving arbitrarily slow invisible states out of the price. The heat bound at the positive calibration, the exclusion of a visible slow sector, nontrivial matching and independent verification all remain open. No empirical premise.

## 1. A weighted finite-cutoff estimate

Use four-dimensional isotropic pure Wilson SU(2), half trace, probability Haar, even periodic spatial side $n$, stationary time first, $\beta>0$ unchanged on every rectangle. Use dyadic $m=1/a\to\infty$, $n/m^2\to\infty$, $L=n/m$, even $j$ with $T=j/m\sim C_*\log L$, $0<C_*<\infty$. In stationary coordinates with slice law $\pi$ let $R$ be the physical transfer divided by its true Perron top, $E=-m\log R$ in the spectral calculus, $P$ the spatial translation average, $\Pi_0$ the flat-neutral projection. Set
$$
 Z_i=\operatorname{Tr}R^i,\quad B_i=\operatorname{Tr}P\Pi_0R^i,\quad
 G=1+\log Z_j,\quad \ell=2\lceil j/(2G)\rceil,\quad
 h=\ell/m\asymp \max(T/G,1/m).
$$
One can replace $G$ throughout by any deterministic upper, e.g. $1+\log(8n^3 B_j)$ by [ZM49 §2](zero49.md). Take $G=o(\sqrt L)$. For each real gauge-invariant mark $|F|\le1$ with link endpoints in $[0,d]\times[-d,d]^3$, $d$ even and $d/m$ in a fixed compact subinterval of $(0,\infty)$, write $g=V(F)$ for its initial prediction. Allow cutoff-dependent marks. They are flat neutral. With $\nu$ the energy measure of $Pg$,
$$
 \boxed{\qquad
 \int \min(1,L^2 E/h)\,d\nu(E)\ \le C\,G^2/L .
 \qquad}                                                         \tag{1}
$$
The constants are uniform at the indicated support and aspect bounds. In particular for every previous wait $w\ge0$ and displacement $s\ge0$ in physical time,
$$
 \int e^{-wE}(1-e^{-sE})\,d\nu(E)
 \le C\left(\frac{G^2}{L}+\frac{sG^2 h}{L^3}\right).
                                                                    \tag{2}
$$
This is absolute, including all high energies. For polynomial $B_j$ take $G\asymp\log L$ to get $h\asymp1$. The growing waits are then $o(L^3/\log^2 L)$, gaining a logarithm over the generic $D=O(\log L)$ case of [ZC46 (1)](zcritic46.md), $D=1+\log Z_{n/2}$. A smaller actual $D$ may favor ZC46. No count of distinct eigenvalues enters (1).

### Charge each plane before taking the mean

Let $Y=\bar F$ be the average over **every** spatial translate on one field and $U_0$ the unit time shift. Put $M=L/T$. We show that for a sufficiently large fixed $A$ and $\eta=A G/\sqrt L$,
$$
 \Pr\{|Y-U_0^sY|\ge\eta\}\le e^{-c A M G}
 \quad(0\le s\le n/4,\ s\ \text{even in lattice steps}).             \tag{3}
$$
Keep $p=6j$ in the geometry of [JD50 (1)](diagonal50.md) and [SC47 (1)–(4)](scalecritic47.md), with $b=1$. Take the cube of $r^3$ translates of pitch $8d$, $r\asymp L$, $8dr\le n/4$, with a fixed positive lower bound on $r/L$. At each $y$ grid point let $X_i$ be the absolute difference of the two $x,z$ plane means at lag $s$. With $Q'=Q_{2n,2n,p,2n}$ in order $t,x,y,z$ and $B=(2n,p,2n)$, JD50 gives by tail integration
$$
 E_{Q'} e^{2\lambda X_i}\le C D_1,\qquad
 \lambda=c_0\sqrt L,\qquad D_1=Z_n(B)^2/Z_{2n}(B)
$$
for $c_0>0$ small. The price is independent of the height at which we will test the cube.

Split the grid in $y$ into classes modulo $\lceil4j/(8d)\rceil$, each of size $q\asymp M$, with cyclic spacing at least $4j$. In $Q=Q_{2n,2n,n,2n}$, use the **entire positive insertion** $e^{\lambda X_i}$ in each strip of width $j$ of one class. With $C_1=(2n,2n,2n)$, the extension of SC47 (2) is
$$
 E_Q e^{\lambda\sum_{i\ {\rm in\ class}} X_i}
 \le Z_j(C_1)\prod_i\big[Z_p(C_1)\, E_{Q'}e^{2\lambda X_i}\big]^{1/2}
 \le \exp(C qG).                                                   \tag{4}
$$
Indeed with the $y$ transfer at its own top, pad the strip by $j$ on each side. Its squared Hilbert–Schmidt norm equals $Z_p(C_1)$ times the expectation of the product of the mark and its reflected copy on that short circle. Cauchy and reflection invariance bound it by the displayed second moment times $Z_p(C_1)$. Keep one gap of length at least $j$ in trace norm, all other gaps in operator norm, and divide by the actual $Z_n(C_1)\ge1$. Both $\log Z_j(C_1)$ and $\log[Z_p(C_1)D_1]$ cost $O(G)$ by SC47. This last cancellation uses the **same** $p$ on the two readings. The copies on a circle are correlated.

A cube change of $\eta/2$ requires a class mean of the $X_i$ at least $\eta/2$. By (4) the class costs at most $\exp(C qG-\lambda q\eta/2)$. The $O(T)$ choices, the factor $\exp(O(G))$ and the fixed root $1/32$ for the stationary enlargement SC47 (1) are harmless for large $A$. The time width $s+d$ is below $n$ and the two long spatial widths are below $n/2$. Translate this estimate for every placement. A change of $\eta$ in $Y$ requires a fraction at least $\eta/4$ of cube changes of at least $\eta/2$, since the cube differences are bounded by two. This costs at most $4/\eta$ in probability. All logarithmic prefactors are $o(MG)$. This proves (3).

### Average the common-period products

Here is the signed averaging step also used in §3. Let $u$ be a positive even number of lattice steps, $X=P\Pi_0 R^u$ and $p_0(x)=\sum_{i=0}^k c_i x^i$ real with $p_0(1)=1$, $|p_0|\le1$ on the spectrum of $X$. Suppose
$$
 \max_{0\le i\le k}\Pr\{|Y-U_0^{d+iu}Y|>\eta\}\le\epsilon .
$$
Then
$$
 \boxed{\quad
 \langle Pg,(I-p_0(X)^2)Pg\rangle
     \le C\eta^2+C\epsilon\sum_i|c_i| .
 \quad}                                                           \tag{5}
$$
To prove it, form a signed measure on two values of $Y$ by summing the actual two-slab laws with coefficients $c_i$. Both marginals are the same one-value law $\rho$. For any value sets the mass is the pairing of the final prediction of the first indicator with $p_0(X)$ applied to the initial prediction of the second. This uses [SL47 (6)](lag47.md) including the shared boundary at $i=0$. Taking events **after** the full mean makes both predictions exactly invariant under the projections.

The integral of the squared difference against this signed measure is bounded in absolute value by $C\eta^2+4\epsilon\sum|c_i|$. For detail, partition $[-1,1]$ into bins of width $\eta$ except possibly the last. Far rectangles with bin indices differing by at least three have separation greater than $\eta$ and cost the second term **in total**. On a near rectangle subtract the first bin's left endpoint from both variables. Expand the square as three products. The corresponding predictions have norms bounded by the suprema on their bins times the square roots of the bin masses, by conditional expectation. The total per rectangle is at most $C\eta^2\sqrt{\rho_i\rho_l}$ by operator contraction. There are at most five neighbors per bin, so summing costs $C\eta^2$. No positivity of the polynomial kernel or total variation bound on near rectangles was assumed. If $a$ is the final prediction of $Y$, the signed integral is $2 E Y^2-2\langle a,p_0(X)Pg\rangle$. Both $\|a\|^2$ and $\|Pg\|^2$ are at most $E Y^2$. The inequality $2\langle a,p_0(X)Pg\rangle\le\|a\|^2+\|p_0(X)Pg\|^2$ gives (5).

Take $u=\ell$, $k=\lfloor n/(8\ell)\rfloor\asymp L/h$ and $\delta=k^{-2}$. All the lags fit (3), and $k\le MG/8$. Use the first-kind Chebyshev polynomial $T_k$ and
$$
 p_0(x)=\frac{T_k(2x/(1-\delta)-1)}{T_k(2/(1-\delta)-1)} .
$$
For large $k$ the coefficient norm is at most $11^k$ by the three-term recurrence. The denominator is $\cosh(2k\operatorname{artanh}\sqrt\delta)\ge\cosh 2$. Thus $|p_0|\le1/\cosh 2$ up to $1-\delta$. From there to one it is positive increasing and convex, since $T'_k(\cosh t)=k\sinh(kt)/\sinh t$ is increasing by pairing opposite powers of $e^t$. Its chord therefore gives
$$
 1-p_0(x)^2\ge c\min(1,k^2(1-x)),\qquad 0\le x\le1.
$$
Choose $A$ in (3) large enough to pay for $11^k$. In (5) use $x=e^{-h E}$ on the projected subspace. This proves (1), since $k^2 h\asymp L^2/h$. Inequality (2) follows by splitting at $E=h/L^2$.

## 2. Which invariant does this test?

Retain all positive [MC35 §4](matching35.md) input, bridge and shift hypotheses and [ZM49](zero49.md)'s positive-time Gram matching, constant pairings, strong continuity and generation by the bounded local predictions. With $G=o(\sqrt L)$ put $D=1+\log Z_{n/2}\le G$. Choose
$$
 L(D+\log L)\ll_{\!o} v\ll_{\!o}\min\{L^2,(L/D)^3\},
$$
where each quantity is little-oh of the next. This is possible since $D^3(D+\log L)=o(L^2)$. By [PER50 §1, shorter window](per50.md) using ZM49 with time average $v$, the nonzero momentum return is $o(1)$ there. The close-pair fraction is $O(L/v)$ and convexity costs $O(D+\log L)$. By ZC46 (1) the whole return at $v$ tends to the limiting zero atom. Since $G^2h=o(L)$, (2) gives
$$
 \|Pg\|^2\longrightarrow\nu_{\rm lim}(\{0\}),\qquad
 \langle g,e^{-sE}g\rangle\longrightarrow\nu_{\rm lim}(\{0\})
 \quad(s\to\infty,\ s=o(L^3/(G^2h))).
                                                                    \tag{6}
$$
For smaller diverging waits squeeze between $v$ and fixed large waits, then increase the latter. This identifies the entire zero atom, including a possible extra invariant. In particular the centered excess is the limit of $\|Pg-\pi g\|^2$.

If this excess vanishes on the generating marks, [RR46 (1)–(2)](rows46.md) gives on their matched completion
$$
 \|e^{-(w+\tau)\mathcal H} f\|\le e^{-(3-\gamma)\tau/C_*}\|e^{-w\mathcal H} f\|,
 \qquad w\ge0,\quad\tau>0,\quad f\perp1 ,
$$
where $G\le L^{\gamma+o(1)}$ with $0\le\gamma\le1/2$. For polynomial $B_j$ take $\gamma=0$. This step needs both simplicity and the stated matching. Normalizing disappearing cutoff vectors can invalidate a conclusion drawn solely from (2).

## 3. Pay for a cluster once and keep the slower states visible

Assume polynomial $B_j$ here. Use $X=P\Pi_0R^m$, one physical unit, and $W=L^{3/2}/\log L$. Write $y=1-x$ for a splitting of $X$. Choose $0\le r<\delta\le1/2$, $W\sqrt\delta\to\infty$. Use a finite multiset $\mathcal A$ of centers in $[r,\delta]\cap(0,\infty)$, including repetitions in every product and price. Suppose
$$
 H=\sum_{t\in\mathcal A}(1+\log(\delta/t))=o(W\sqrt\delta),\qquad
 \sup_{\substack{y>0,\ r\le y<\delta\\1-y\in\operatorname{spec}X}}
               \prod_{t\in\mathcal A}|1-y/t|\le\rho<1              \tag{7}
$$
with a fixed $\rho$, and zero supremum on the empty set. Then for every mark as above
$$
             \|\mathbf 1_{[r,1]}(I-X)(Pg-\pi g)\|^2=o(1).           \tag{8}
$$
In the indicator notation here the interval selects spectral values of $I-X$. Finite Perron simplicity means the centered vector has no atom at $y=0$. Thus $r=0$ suffices for simplicity. At $r>0$ this is a **weighted exclusion**, with no charge for the number or closeness of levels with $0<y<r$. Exact roots on the intervening distinct levels work. One root at $t$ can cover a whole isolated cluster in $[t/2,3t/2]$ if these are the only intervening splittings. For several clusters the product condition matters.

To see the period choice, fix a small tolerance $\eta>0$. The proof of [JD50 (6)](diagonal50.md) bounds the separated probability by $e^{-c_\eta W}$ for every even lag $d+im$, $0\le i\le k=\lfloor c'_\eta W\rfloor$. Indeed with $b=\lfloor\epsilon_\eta\sqrt L/\log L\rfloor$ that proof tests every even shift fitting $2d+im\le bn$ before choosing a spacing. The five time classes of [CH47 §§3–4](chunk47.md) and the $y$ strips of spacing $4j$ are unchanged. Nothing replaces their heat by $Z_m$. Decrease $c'_\eta$ below as needed.

Use the Chebyshev factor of §1 of degree $D_0=\lfloor k/2\rfloor$ with cut $\delta$, multiplied as in [JC50](jdcheck50.md) by
$$
 \prod_{t\in\mathcal A}
 \left(1-\frac{1-T_a(2x-1)}{1-T_a(1-2t)}\right),
                      \qquad a=\lfloor1/\sqrt\delta\rfloor .
$$
The denominator is $2\sin^2(a\arcsin\sqrt t)\ge c t/\delta$ since $a\arcsin\sqrt\delta\le\pi/2$ and $a\ge1/(2\sqrt\delta)$. Thus the product costs at most $e^{CH}$ on $[0,1]$ and has degree at most $aH=o(k)$. The coefficient norm of the full polynomial is at most $\exp(C(D_0+aH+H))$, by the same recurrence as before. Choose $c'_\eta$ sufficiently small to absorb this in (5). For $x\le1-\delta$ the first denominator is at least $\exp(2D_0\sqrt\delta)/2$, giving $o(1)$ there.

For $0\le y\le\delta$, the function $f(y)=1-T_a(1-2y)$ increases and $f(y)/y$ decreases. Indeed $\sin(a\theta)/\sin\theta$ is a sum of cosines with nonnegative coefficients and frequencies at most $a-1$, nonnegative and decreasing on $[0,\pi/(2a)]$. Square it and put $\theta=\arcsin\sqrt y$. Consequently $|1-f(y)/f(t)|\le|1-y/t|$. On $y<r$ the factors lie in $[0,1]$. The full polynomial has norm at most one **on the actual spectrum**, and absolute value at most $\max(\rho,o(1))$ on the excited nodes tested in (8). Apply (5), first at fixed $\eta$ and then send $\eta$ to zero. This proves (8).

At a cut $\delta_j$ on $P\Pi_0R^j$, the equivalent unit cut is $1-(1-\delta_j)^{1/T}\asymp\delta_j/T$ for $\delta_j\le1/2$. This gives a budget of order $W\sqrt{\delta_j/T}$ in (7), gaining $\sqrt{\log L}$ over using only multiples of $j$ in JC50. For example $L^2$ distinct unit splittings in $[L^{-4},2L^{-4}]$, with no other positive splitting below $1/2$, pass (7) at $r=0$ with one center $3L^{-4}/2$. A count of all distinct levels would fail. This is a spectral test example only.

**Later heat and an actual bounded witness.** If $B_{n/2}=O(1)$ in addition to polynomial $B_j$, any extra invariant in the matched completion requires real centered unit vectors $v$ in the exact sector, with constants $C,c>0$ independent of cutoff, such that
$$
 \|v\|_\infty\le C,\qquad
 \langle v,(I-P\Pi_0R^j)v\rangle \le e^{-cV},\qquad V=L/\log L .     \tag{9}
$$
Indeed by (6) a generating mark has centered $Pg$ norm squared tending to $s_0>0$. At $\delta=1/L$ there are only boundedly many nodes with $0<y<\delta$, **including multiplicities**, since each contributes at least $(1-1/L)^{L/2}$ to $B_{n/2}$. There is a fixed $b>0$ such that eventually at least $s_0/2$ of the centered squared norm lies in $y<r=e^{-bV}$. Otherwise take a violating subsequence with $b\downarrow0$ slowly enough that $bV\gg\log L$. The intervening exact roots cost $O(1+bV)=o(W\sqrt\delta)$, contradicting (8). Apply $X^{\lfloor1/r\rfloor}$ to the centered prediction. Its norm stays bounded below, its supremum is at most two by the Markov property, and the $X$ loss is at most $C r$ by maximizing $y(1-y)^{2\lfloor1/r\rfloor}$. Normalize and use $1-x^T\le T(1-x)$. This proves (9) without a lower bound on every splitting.

## 4. A positive average for testing the witness

A separate consequence removes the bounded-heat premise in the converse of [CR50 §3](crit50.md) by changing the length distribution. Put $K=P\Pi_0R^j$ and on independent stationary endpoints form the density
$$
           J(x,y)=\sum_{i\ge0}\tfrac34\,4^{-i}K^{2^i}(x,y).          \tag{10}
$$
The mean period count is $3/2$. For any $V\to\infty$ with $\log(1+\log B_j)=o(V)$, the existence of a bounded witness as in (9) with this $V$ and
$$
             \Pr_{\pi^2}\{J\le e^{-bV}\}\ge p_0>0                  \tag{11}
$$
are equivalent with possibly changed constants, including along subsequences. Thus with the two heat bounds of (9), a vanishing lower limit for each fixed threshold exponent in (11) would give simplicity under the stated matching. A visible full-slice witness need not be a local invariant.

From (9), the $J$ loss is at most $3e^{-cV}/2$ by spectral calculus. In the independent-pair variance formula split at $J=e^{-cV/2}$. The contribution on the larger entries is at most $3e^{-cV/2}/2$, the remaining term at most $2C^2$ times its probability. Conversely take a dyadic $N\asymp e^{bV/4}$. On the set in (11), $K^N\le (4/3)N^2 e^{-bV}=o(1)$, so the stationary pair at $N$ is at total variation distance at least $p_0-o(1)$ from independence. Apply [PER50 (4)](per50.md). Some $1\le q\le N$ has information decrement at most $(\log B_j)/N$, by telescoping from $I_1\le\log B_j$. The common Gaussian hyperplane on the root rows of $K^q$ then gives expected sign variance bounded below by a positive constant and expected loss at most $\sqrt{2\log B_j/N}$. Markov's inequality selects a sign with variance bounded below and loss $\le e^{-bV/16}$ eventually. Center and normalize. The row signs are orbit invariant. This proves the converse.

**Prices.** Truncating (10) to $i<I$ costs $4^{-I}$ in mean under $\pi^2$, hence at most $e^{bV}4^{-I}$ in probability at additive threshold error $e^{-bV}$. Taking $I=\lceil 2bV/\log 4\rceil$ uses $O(1+bV)$ integrated arcs, up to length $2^{I-1}j$. This can be exponential even though the random length in (10) has finite mean. The densities require Perron normalization and the full orbit sum, up to $8n^3$ terms per arc. Alternatively, on independent stationary pairs of roots use the conditional score of [PER50 (1)–(2)](per50.md) at each $a=2^i$. At fixed crossed endpoints the conditional mean is $K^a(x,y)$ **for every** auxiliary length. Only now mix the means with the weights in (10). Fresh conditional replicates may share the crossed endpoints and must redraw the other slices. With exact Haar arcs the four-entry ratios cancel the Perron factors. A truncated hinge $(1-J/t)_+$ is bounded above in conditional expectation by the corresponding hinge of a randomized unbiased score for the truncated sum, by convexity. This one-sided comparison need not be sharp. One bounded population reading to absolute accuracy $u$ at fixed confidence costs $O(u^{-2})$ independent outer groups. No uniform variance for raw ratios or efficient exact Wilson sampler is assumed. The signed polynomial experiment in (5) has a different cost. At absolute accuracy $u$, sampling an index proportional to $|c_i|$ and multiplying the bounded pair reading by the sign and the sum of absolute coefficients can cost $O(u^{-2}(\sum|c_i|)^2)$ groups.

## 5. Controls, sources and next estimate

* In a comparison of $L^3$ independent translated fair bits of fixed physical energy $E_0>3/C_*$ on integer sides, $\log Z_j\le L^3e^{-TE_0}\to0$ for $T=C_*\log L+o(\log L)$. A single centered site mean has projected squared norm $L^{-3}$. The centered operator at $j$ has norm tending to zero, excluding (9). In the massless Bose comparison with the zero oscillator removed, independent opposite-momentum occupations on $c(L/\log L)^3$ pairs already give $\log B_j\gtrsim(L/\log L)^3$ as in ZM49. It fails the heat input.
* A spatially constant independent sign with stationary masses $p,1-p$ and multiplier $z=\exp(-T e^{-L^2})$ at period $j$ adds at most $\log 2$ to log heat. Its contribution to (1) at energy $e^{-L^2}$ is tiny. On the sign alone both off-diagonal densities in (10) lie between $3(1-z)/4$ and $3(1-z)/2$, and both diagonal densities are at least one. Thus (11) detects this sector at fixed $0<p<1$ but permits it when $p\to0$. The centered unit sign then has diverging supremum. Reusing an endpoint hides the fixed-mass failure. An exactly invariant extra sign gives the same obstruction at $z=1$, outside the finite positive Wilson hypothesis. These controls are not claims about the Wilson field.
* The [finite test](period51.py) and [output](PERIOD51.txt) use Python 3 rational arithmetic with rounded display. They compare the signed integral in (5) to a reversible three-state path with a time-asymmetric two-slice mark, reject the wrong orientation, test a cluster enlargement invalidating a nearest-center check, and compare independent and reused endpoints for the dyadic sum. Run the script from the followup directory and compare stdout. These are algebra tests only.

Reused [the prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round51.md), [PER50](per50.md), [JC50](jdcheck50.md) and the [Alpöge reading](reading-alpoge.md). Default-branch searches for “Wilson transfer thermal entropy” and “stationary Wilson overlap” returned no files. The open-PR search for “Wilson” with “thermal” returned [#9868](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/9868) among the hits. A short literature screen on heat traces, reversible chains and Chebyshev distance bounds found, among others, [Sébastien Roch's §5.2.3](https://people.math.wisc.edu/~roch/mdp/roch-mdp-full.pdf#page=378) and the [three-dimensional SU(2) preprint](https://hexagonmath.org/2612.00919v1). No external spectral or gauge theorem enters this proof.

Levent Alpöge's [original outline with Claude](https://alpo.ge/remark.pdf), p. 1, p. 3 n. 4 and p. 4 items 7–16, distinguishes the multiplicity acquired by iterated theta lifts, the cost and divisibility of the lifts, a period independent of the Hecke characters, and additional averaging. The outline qualifies its own account. Here successive factors act on one and the same normalized transfer and all coefficients, including repetitions, are charged before using (5). In (10) a common conditional mean at each period must be established before averaging over auxiliary lengths. No Wilson theta correspondence or arithmetic divisibility input is available.

For the **separate December Alpöge–Anonymous–Claude work** see the [MIT distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's check report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). The following further readings use the **unofficial Deicyde mirror** at e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92. [M29208 lines 18–58][sh] separates the per-element weighted bound and the displaced finite version. [M13249 lines 24–37][join] assembles hypotheses and passes the displaced version to the next step. [M18855 lines 18–83][split] restricts the sum to a fixing subgroup of size $m$ in a group of order $n$, keeping the factor $n/m$ and a finite exceptional-prime term. [Lines 88–124][sum] retain the entire correction and add the $m$ individual contributions of $1/(n(w-1))$ with that factor to obtain the full pole. [M15433 lines 14–49][field] and [M58923 lines 12–20][pass] use transport of ideal norms and passage through a normal closure. These are source readings, separate from [the OpenAI work](reading-openai.md). No official-archive comparison, local Lean replay, arithmetic verification, or transfer of an arithmetic assertion to Wilson dynamics is claimed.

The next Wilson estimates are polynomial $B_j$, bounded $B_{n/2}$ and the failure of (11) for each fixed exponent at $V=L/\log L$ on the unchanged positive trajectory, or a spectral cover satisfying (7) through $r=0$. Neither (1) nor the costs above prove those inputs. The broader construction and other gauge groups remain outside these implications.

[sh]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M29208.lean#L18-L58
[join]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M13249.lean#L24-L37
[split]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M18855.lean#L18-L83
[sum]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M18855.lean#L88-L124
[field]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M15433.lean#L14-L49
[pass]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M58923.lean#L12-L20

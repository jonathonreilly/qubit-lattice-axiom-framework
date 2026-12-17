# ZC46. Cubic delay from unrestricted cube occupancies

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, zcritic46. Fresh same-family adversarial reading and extension of [ZR46](zero46.md), based on [ad926229](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/ad926229e4293bb7aefe485c945b394c352513da). This is a working argument. I find no failing mathematical step in the stated ZR46 implications with its specified Wilson inputs. The stronger estimate below replaces both the projected matching and the threshold integration. Independent review remains open.

## 1. Statement and dependencies

Take the ordinary isotropic four-dimensional pure Wilson SU(2) model with probability Haar, action $\beta\sum_p(1-\operatorname{Re}U_p)$ with half trace, $\beta>0$. First take stationary time at each even spatial side $n$. Use the actual Perron-normalized physical transfer $R$, $H=-a^{-1}\log R$ on positive spectrum, $Z_j=\operatorname{Tr}R^j$, $a\downarrow0$, $L=an\to\infty$. Write
$$
 D=1+\log Z_{n/2}=o(L),\qquad S=L/D .
$$
The upper surrogate $1+\log Z^0_{n/2}+\log 8$ also suffices by [J9](joint9.md). Use the ordinary torus in the proof. Let $F$ be a real gauge-invariant mark, $|F|\le1$, with link endpoints in $[0,d]\times[-d,d]^3$, $d$ even, $ad$ bounded above and away from zero. Let $g=V(F)$ be the stationary initial prediction and $\nu_g$ its energy measure.

For $0<E<c$, physical waits $w,B\ge0$ and $1\le t\le 1+3\log S$,
$$
 \boxed{\displaystyle
 \int_{[0,E]}e^{-wx}(1-e^{-Bx})\,d\nu_g(x)
 \lesssim E^2+B\left(\frac{D+t}{L}\right)^3+e^{-t}.}                 \tag{1}
$$
In particular, with positive-time Gram convergence to a strongly continuous positive-energy limit, at **every** $B\to\infty$ with $B=o(S^3)$ the return converges to the limiting atom at zero. The time of $n/2$ lattice steps is allowed at $D=o(L^{2/3})$. Only the long heat hypothesis enters.

* [CE43 §§1–2](cone43.md), [GA30.3–4](activation30.md) and [TR42 (1)](tensor42.md) give a joint moment with an explicit penalty for every repeated projection. Summing those penalties proves a cubic bound for the squared raw difference.
* The stationary parity step of ZR46 §4 gives the first energy moment of the averaged prediction. [CE43 §4](cone43.md) controls the exceptional momentum of the original prediction. Keeping the desired exception tolerance free removes a logarithmic loss in the delay.
* The short-period exclusion is a separate input. Both a pressure upper estimate at the actual [MC35 §4](matching35.md) calibration and simplicity of the limiting kernel remain open.

## 2. Raise the mean of squares on one field to a power

Use ZR46's $k=8$, $h$ a sufficiently large fixed even multiple of $d$, $p$ a sufficiently large fixed multiple of $h$. For any integer $1\le r\le c_0 L$ set
$$
 F_r=r^{-3}\sum_{j\in\{0,\ldots,r-1\}^3} U^{pj}F,\qquad
 Y_r=2^{-8}(1-U_0^h)^8 F_r,\qquad M=\lfloor n/(8rp)\rfloor\asymp L/r .
$$
Here $U$ denotes spatial translations and $U_0$ time translation. Take $c_0$ small enough that $M\ge2$. Let $Y_r(i)$ be the translate at $2rp\,i$, $i\in\{0,\ldots,M-1\}^3$. With $P$ the stationary law and $Q$ ordinary $n^4$ torus probability define
$$
 W_r=M^{-3}\sum_i |Y_r(i)|^2 .
$$
For every integer $v\ge1$,
$$
 P W_r^v \le Z_{n/2}\big[C(1/r+v/L)^3\big]^v.                     \tag{2}
$$
The power is inside $P$. All readings are on the same field.

To prove this, **fix** an ordered list of $v$ origin triples with any repetitions. Let $b_{j,u}$ count visits to coordinate $u$ in axis $j$. Omit zero counts. The needed torus estimate is
$$
 Q\prod_{i\text{ in list}}|Y_r(i)|^4
 \le \frac{Z_{n/2}^2}{Z_n}
       \prod_{j=1}^3\prod_{u:b_{j,u}>0}
                (C b_{j,u}/r)^{2b_{j,u}} .                          \tag{3}
$$
Here and below products over the list retain multiplicity.

Expand four spatial labels independently per list slot, including at repeats, before evaluating the torus expectation. For each axis $j$ pool the $4b_{j,u}$ labels with that same projected origin $u$. In the pool use the cyclic nearest-other distance $d_{j,l}$ for label $l$ in the length-$r$ grid. Count a tie as zero. At the base time the actual distance from this label to any other in either projection $e_0\pm e_j$ is at least $p d_{j,l}$ in levels, since other pools have gaps at least $rp$ and the total range is less than $n/2$.

For clarity the displacement argument for each fixed set of labels runs as follows.

1. In axis $j$ write $A_\pm=U_{e_0\pm e_j}^{h/2}$ and expand $(1-U_0^h)^8=((1-A_+)+A_+(1-A_-))^8$ per label. For a given term with $l_+$ plus differences at one label, keep those in the plus estimate at a singleton and expand all other shifts there. Group tied labels in one slab after expanding their differences. Coefficient costs are bounded by a constant per label. All translated supports fit an integer width $w_0=O(8h+d)$ in diagonal transfer units. Anchors have even projection.
2. The positive diagonal step advances two levels. The private Gaussian split and half-transfer factorization in [NT39 §1](tensor39.md) and [DT40 §2](diagonal40.md) give an unmarked positive semidefinite transfer with nonnegative kernel, dominating each bounded slab insertion by its unmarked power. Retain the unitary tangential closing shift. The plain diagonal trace is bounded by $\lambda^n Z_{n/2}^2$, where $\lambda$ is the original Perron top. Indeed its skew periods are $n(e_0\mp e_j),(n/2)(e_0\pm e_j)$. Read along time, drop the unitary in the positive trace, then bound the double period $2n$ along $j$ by the square of the single-period partition. Divide by the actual ordinary $\lambda^n Z_n$.
3. Vary each singleton by a complex displacement of radius $c p d_{j,l}$ in transfer units, through the two adjacent empty powers only. Each neighboring gap retains at least half its initial center spacing less $w_0$, so with large pitch one may reserve $n/(2s)-w_0<w_0$ in the following gap for $s$ the largest dyadic at most $n/(2w_0)$. The padded norms of GA30.3 and Schatten Hölder cost the plain trace once. Real lengths telescope, imaginary powers are contractions and the seam stays in an empty gap. Cauchy on half discs and integration along up to eight real shifts of length $h/2$ give $C(1+d_{j,l})^{-l_+}$ per label. Ties require only domination. With no singleton the elementary bound works because $Z_{n/2}^2\ge Z_n$.
4. The minus estimate on the **same term** has exponent $8-l_+$. Geometric mean before summing terms gives exponent four. For the same original product use all three axis estimates and their geometric mean. This leaves exponent $4/3$ in each coordinate per label, with a single partition ratio.

Once the absolute bound is taken, label coordinates in all three lists are independent uniform draws. For $2q=4b$ labels in a pool the expectation of the product of the nearest weights of exponent $4/3$ is at most $(Cq/r)^q$. For $q>r$ use one. Otherwise order cyclically from the first label with at most $r(2q-1)!$ starts and orders. Replace each nearest weight by the sum of the two adjacent gap weights. In each of $2^{2q}$ terms at least $q$ distinct gaps occur since a gap can serve two labels. Keep $q$ and sum their weights freely at constant cost per gap, using $4/3>1$. The remaining nonnegative gaps have at most $\binom{r+q-1}{q-1}$ choices. Divide by $r^{2q}$ and use $(2q-1)!/(q-1)!\le(2q)^q$. Multiplication gives (3).

Apply the half-time square of TR42 to $\prod |Y_r(i)|^2$ **for this list**. Its time support $d+8h$ fits. The result is
$$
 P\prod_{i\text{ in list}} |Y_r(i)|^2
 \le Z_{n/2}(C/r)^{3v}\prod_{j,u} b_{j,u}^{b_{j,u}},              \tag{4}
$$
with $0^0=1$. This is where the order of the square and list averaging matters.

Average (4) over independent uniform triples. The three occupancies are independent multinomial lists. In one axis the price is exactly
$$
 \frac{v!}{M^v}\sum_{b_1+\cdots+b_M=v}\prod_u\frac{b_u^{b_u}}{b_u!}
 \le e^v\frac{v!}{M^v}\binom{M+v-1}{v}
 \le [e(1+(v-1)/M)]^v .
$$
Use $b!\ge(b/e)^b$. This proves (2). Taking the square comparison **after** the list average and using just (3) for repeated slots could leave $\prod b_u^{2b_u}$ inside a sum. At $v=M$ the event that all labels occupy one coordinate already contributes $M^{M+1}$ to this latter one-axis moment. A mere exponential price would fail.

Take $v=\lceil D\rceil$ in (2). Jensen and translation invariance imply
$$
 P|Y_r|^2=P W_r\lesssim (1/r+1/S)^3 .                            \tag{5}
$$
There is also a collective tail. For $u\ge C_1/r$ with $C_1$ large, take $v=\lfloor c_1 Lu\rfloor$ with $c_1$ small. By Markov, $P(W_r>u^3)\le \exp(D-c_2 Lu)$, with a trivial bound if necessary. Thus for fixed $0<\tau,\gamma<1$ and sufficiently large fixed $r$ the event that a fraction at least $\gamma$ have $|Y_r(i)|>\tau$ has probability at most $e^{-c_{\gamma,\tau} L}$ eventually. Use $u^3=\gamma\tau^2$ and $D=o(L)$.

## 3. First energy power, momentum exception and limits

Reflect in time about $d/2$ including link reversal. Apply (5) separately to the even and odd parts, each bounded by one. For their spatial averages $G_\pm$ let $g_\pm=V(G_\pm)$ and $z=e^{-ahx}$, $\eta=d/h$. In the stationary law, for $j\ge1$,
$$
 P[G_\pm U_0^{jh}G_\pm]=\pm\int z^{j-\eta}\,d\nu_{g_\pm},
 \qquad PG_\pm^2\ge\|g_\pm\|^2 .
$$
Indeed the reflected insertion is the adjoint, the gap has $jh-d$ steps and contact dominates the conditional prediction by Jensen. The squared raw difference times $2^{16}$ has coefficients $c_0=\binom{16}8$, $2(-1)^j c_j$ at lag $j>0$, $c_j=\binom{16}{8+j}$. The odd off-contact sum is nonnegative by alternation. For the even polynomial at $\eta=0$ the Poisson kernel average of $|1-e^{i\theta}|^{16}$ is at least $c_0(1-z)/(1+z)$. The endpoint $z=1$ follows by continuity. Since $z^{1/2}|\log z|\le1-z$ for $0<z\le1$, changing to $z^{j-\eta}$ loses at most $(2^{16}-c_0)\eta(1-z)$ in total for $\eta\le1/2$. Take $\eta\le1/64$. Therefore (5) controls the entire odd contact, the even contact excess and $\int(1-z)d\nu_{g_+}$. By the squared triangle inequality,
$$
 \int\min(1,x)\,d\nu_{V(F_r)}\lesssim (1/r+1/S)^3,\qquad
 P|F_r-U_0^{jh} F_r|^2\lesssim j(1/r+1/S)^3 \quad (j\ge1).       \tag{6}
$$
For the second estimate use $1-z^{j-\eta}\le j(1-z)$ and stationarity for the odd term. A difference taken only after prediction would give a higher power of $x$.

For the unsmoothed mark use the actual commuting translations and [CE43 (8)–(9)](cone43.md) with even pitch $p$, so $ap$ stays bounded above and away from zero. On $x\le c_3/r$ the mass where $|\prod_i r^{-1}\sum_{j=0}^{r-1}\omega_i^{pj}|<1/2$ is at most
$$
 3 Z_{n/2}^2 e^{-c_4 L/r}.                                       \tag{7}
$$
To check the loss, the Hilbert–Schmidt comparison in CE43 (2) places the two time-reflected marks at temporal separation $2\lfloor n/10\rfloor+d$. Both diagonal projections with each spatial axis have separation at least $n/6$ before moving. An order $l=\lfloor\epsilon L/r\rfloor$ spatial difference with stride $jp$ moves by at most $l r p$, safely inside the discs for small $\epsilon$. Decompose the spatial displacement into the two diagonals, retain at least $l/2$ differences in one direction and expand the second mark. This costs $(Cl r/L)^{l/2}$ in squared norm in addition to $Z_{n/2}^2$, including the factorial in Cauchy. The inverse heat on the band costs at most $e^{2c_3L/r}$. Choose $\epsilon$ first small enough to absorb $12^{2l}$, then $c_3$ small. A bad multiplier requires one axis with average distance to one greater than $1/6$, since $(5/6)^3>1/2$. Jensen over $j$ gives (7) without a factor $r$. No momentum limit is used.

Choose $r_*$ the largest dyadic at most $c_5 L/(D+t)$ with $c_5$ small. The allowed $t$ ensure $r_*\to\infty$ uniformly. The sum of (7) over $r=r_*, r_*/2,\ldots,1$ is $O(e^{-t})$, by the geometric growth of $L/r$ and $\log Z_{n/2}\le D$. On the good part of $[0,c_3/r_*]$ invert the averaging multiplier in (6) and use $1-e^{-Bx}\le Bx$. Its cost is $O(B((D+t)/L)^3)$. On each good annulus $(c_3/(2r),c_3/r]$ above that interval, (6) bounds the mass by $C/r^2$ since $r\le S$. Summing over those meeting $[0,E]$ costs $O(E^2)$ for small $E$. This proves (1).

For the claimed delay first fix $t$ and $E$ and use $D\ge1$ to send $B/S^3$ to zero. Equivalently one may take $t=1+\log_+(S^3/\max(1,B))$ for a finite bound. The choices for $B\to\infty$, $B=o(S^3)$ give $e^{-t}=o(1)$ and $(B/S^3)(1+t/D)^3=o(1)$. At $w=0$ the error replacing the return by $\nu_g([0,E])$ is at most (1) plus $e^{-BE}$. Positive-time Gram matching passes compact continuous tests including zero by uniform polynomial approximation in $e^{-x}$ with zero constant at infinity and bounded cutoff norms. Thus take continuity points $E\downarrow0$ after the cutoff limit. This argument needs no Gram approximation at divergent times.

If also $A=1+\log Z_{2u}=o(L)$, $2au\sim C_*\log L$, $T=L/A\le S$, one can take any fixed $0<e<1/C_*$. Put $E=(\log^2(2T)/T)^{1/3}$. The direct interpolation of [SC43 §4](tscheck43.md) with $J=1/E$, $p'=\lceil\log T\rceil$ and displacement $\lceil C_1 J/a\rceil$ gives
$$
 \nu_g([E,e])\lesssim J(p')^2/T+4^{-p'}
      +e^{aue}\sqrt{A J (p')^2\log^2 L/L^3}
 \lesssim E^2 .
$$
Indeed the longitudinal width is $O(J(p')^2)=o(T)$ in physical units and the transverse counts are unchanged. The ratio of the last term to the first is at most $L^{C_*e/2-1+o(1)}\sqrt{T/J}$, vanishing since $T\le L$. Hence (1) on $[0,e]$ holds with $E^2$ replaced by $(\log^2(2T)/T)^{2/3}$. For $B=T$ take $t=1+2\log T$, giving a total bound of this order. The fixed positive bands of [TR42 §4](tensor42.md) persist with their separate hypotheses.

## 4. Hidden sectors and the scalar comparison

**Inverse test, retaining small overlaps.** For any $0<x_0\le E<c$ define $m=\int_{[x_0,E]}e^{-wx}\,d\nu_g(x)$. Uniformly in $w\ge0$, whenever $m\ge C_0(E^2+S^{-3})$ with $C_0$ sufficiently large,
$$
             D+\log(C_0/m)\ \gtrsim\ L(m x_0)^{1/3}.               \tag{8}
$$
Indeed in (1) put $B=1/x_0$ and $t=1+\log(C_0/m)$, increasing $C_0$ to absorb both error terms. This $t$ is admissible by the displayed lower threshold. The integrand on the tested band is at least $1-e^{-1}$ times the waited weight. Outside that threshold (1) still holds in absolute units. In particular a fixed positive weight in $[x_0,E]$ with $E\downarrow0$ forces $D\gtrsim Lx_0^{1/3}$, with constant depending on that weight. This is a pressure cost on the original spatial side.

* If $D=o(L^{1/3})$, a level $x=L^{-2}$ with persistent squared overlap on a bounded local prediction is impossible. Use (1) with $B=L^2$ and send $E\downarrow0$. The statement includes a spatially unsynchronized record. More generally for each fixed $c>0$ and $B\to\infty$, $B=o(S^3)$, the limsup mass in $[c/B,E]$ tends to zero as $E\downarrow0$. For bounded $D$ a single level $x=L^{-2}$ has overlap squared $O(\log^3(2L)/L)$ by taking $E=L^{-2}$ and $t=1+\log L$.
* A neutral independent tensor bit invisible to all original readings is untouched. Its $L^{-2}$ energy adds less than $\log2$ to each log heat. An abstract visible level of energy $S^{-3}$ is compatible with (1) by $1-e^{-Bx}\le B/S^3$, without asserting a Wilson realization. A static bit violates cutoff Perron simplicity but illustrates a limiting kernel. A squared weight $L^{-8}$ at $L^{-2}$ can satisfy the bound and dominate unit weight at energy one by time $16\log L$. No relative estimate on such waited cutoff vectors follows.
* In ZR46 §6 choose $r_*$ as in §3, $t\to\infty$ slowly. Equation (6) replaces $j\epsilon_S$ by $Cj((D+t)/L)^3$ in the scalar comparison and (7) replaces $O(S^{-4})$ there by $O(e^{-t})$. In particular any $0<\lambda<1$ with $j/(\lambda S^3)\to0$ permits such slowly growing $t$ for which the error divided by $\lambda$ vanishes. The remaining condition on $\alpha_\lambda$ concerns those very means at that radius. The $O(e^{-t})$ error from (7) occurs outside the division by $\lambda$. One may use $B=S^2$ in the test, since $r_*\le S$ and $B=o(S^3)$. No lower bound on the joint reading law at this price has been shown.

## 5. Adversarial reading of the 128-line ZR46 draft

Read [zero46.md](zero46.md) at SHA-256 `def9be49f05a3b71c13ff6cbee977d249b32f12a3b5b08cdfbf9c83540d482e3`. I also replayed its finite runner against the supplied output.

* Lines 1–26. Correct with the stated support and bounded norm. The stationary-first law and the periodic trace differ. The bound $Z\le8Z^0$ uses positivity of each ordinary twisted integral in the projector average. The limit of the return uses compact tests through zero and a continuity point at the **upper** endpoint.
* Lines 28–37. Correct. In the two-axis specialization of (3) each pool has just one visit and $2q$ interior draws. The exponent becomes $8/4=2$. The signs are combined before summing and the two axes only after returning to the same original product. A single occupied level or several tied labels need no displacement. The private Gaussian step, plain skew partition, two-level spacing and unitary closure are accounted for in §2.
* Lines 39–53. Correct. The list is chosen before seeing the field. The union has $3\cdot4^M$ tests. For each fixed matching the torus probability price is $e^{-4qv}Z_{n/2}^2/Z_n$ and the square comparison halves the exponent before subset selection. For $v\ge b$, $N/v=O(m^5)$ absorbs the count. The two endpoint sets on each axis can be different. Their union has second moment $O(b^2)$ in cardinality, so pairwise rectangle discrepancy and Cauchy suffice.
* Lines 55–73. Correct. For the tail sum the increments are bounded by $3t_r$ and $\sum_{i\ge0}2^{-i}(\log(2s/r)+i\log2)=O(\log(2s/r))$. Each subsequent integral costs $O(\log^2(2s/r)/s^2)$ and the dyadic sum gives the third logarithm. The parity proof with contact retained appears in §3.
* Lines 75–94. Correct. The multiplier argument in (7) allows aliases. The stated $r_*$ gives the advertised exceptional price with sufficiently small constant. The narrower upper band follows from SC43 (6), since $|1-e^{-axr}\omega^r|\ge 1-e^{-axr}$ and $ar\ge1/E$. The edge needs the short test, matched totality and the additional vacuum criterion in the surviving sectors.
* Lines 96–115. Correct. $2\operatorname{Var}G=U|x-y|^2$ and the positive part of $U-J/\lambda$ costs at most $4\alpha_\lambda$ on this integrand. On two independent copies the local swap involution with weight $e^{-\Delta\mathrm{action}}$ pushes the first pair to product law. Conditioning gives the displayed positive part. At fixed cutoff $W$ is bounded, and a finite-set Gibbs change of variables or the stationary cylinder limit suffices. Only straddling plaquettes cost action. The resulting worst-case price is insufficient.
* Lines 117–128. Correct within the stated model distinctions. A stationary fair two-state chain has independent flip indicators at equal spacings, hence one-flip probability of order $L^{-2}$. Every flip produces the partial alternating binomial sum at **all** prescribed sites for a synchronized bit. This violates the exponential upper. An invisible factor is different, as detailed above. The shell count at time $L/2$ is summable by $O(j^2)e^{-\pi j}$, and the short Bose comparison omits the zero oscillator. Neither the finite controls nor the searches establish a Wilson heat premise.

Read the [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round46.md), [prior handoff](sources45.md), [SX45](six45.md), CE43, GA30, TR42, NT39, DT40, J9, SC43 and MC35 at the relevant proof passages. Additional main and open PR searches for “Wilson multiplicity entropy” and “projected occupancy heat” found no hits. Literature screening for Wilson reflection positivity, chessboard moments and occupancy tensorization gave no needed external input. The factorial bound and all occupancy estimates are proved above. No published result is imported by that search. [Rational checks](zcritic46.py) and [output](ZCRITIC46.txt) exercise the unrestricted tuple calculation, an adverse ordering, cyclic ties, an exact even contact polynomial and hidden-level controls. No simulation or empirical inference. The positive stationary crossing is kept fixed, with no auxiliary tuning. Nontrivial matching, totality, long and short heat upper bounds there and exclusion of extra invariants remain open.

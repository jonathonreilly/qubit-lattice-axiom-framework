# MA58. A Wilson collar with a fourth-power gauge bound

17 December 2026 UTC. OpenAI GPT-6.3 Astra max gap-20261215-match58. Same-family research from [6e6dd664](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/6e6dd664ad162468ef556686133a095fddcb885f), using the pending [MA57](match57.md) and [CM57](critma57.md) arguments. No independent verification, framework axioms or empirical inputs.

For pure isotropic SU(2) Wilson in four dimensions, write $h_p=|1-U_p|^2/2$ on unit quaternions, probability Haar and weight $e^{-\beta\sum h_p}$, $\beta\ge2$. Set $J(t)=\log(2+t)$. Use maximum distance and closed lattice cubes. For arbitrary pins on the complement of a finite region containing the cube and its $10r$ neighborhood, the estimates below give, inside a cube of integer radius $r\ge1$,
$$
 E H_r\le C(r^4/\beta+J(r)^8),                                      \tag{1}
$$
where $H$ sums internal plaquettes. For a fixed physical geometry with inverse spacing $m\to\infty$ and $\beta\to\infty$ define
$$
 W=\beta J(m)^8+m^3\beta^{1/4} J(\beta)^2 .                       \tag{2}
$$
Every buffered local gauge invariant of raw second norm at most one has, up to arbitrarily small fixed reflected norm error, a representative of supremum $\le e^{C W}$ on a larger fixed physical region. The reflected space in this assertion uses the MA57 volume-first law and the constant may depend on the error and the geometry. Thus $W=o(\log S)$ suffices in place of CM57 (1) for the conditional MA57 heat implication on the **whole** bounded-raw-second-norm completion. A single normalized event with probability between $e^{-C_q W}$ and $1/2$ can witness nontrivial matching at the last crossing. The heat bound, existence of such a crossing at growing coupling, and a nonvanishing lower probability remain open.

## 1. Gauge on the whole cubical boundary

On $\Sigma_r=\{x\in\mathbb Z^4: |x|_\infty=r\}$ keep all surface edges and faces. Write $Y$ for their plaquette sum. With integer $1\le L\le r/100$, there is a vertex gauge for which
$$
   \sum_{e\subset\Sigma_r}|1-U_e^g|^4
      \le C J(L)^2 (Y+r^3/L^4).                                    \tag{3}
$$
All constants are absolute. We give details because root averaging the axial paths of CM57 (2) alone controls only second powers.

Use ambient maximum distance. A surface ball of radius $s$ between one and $r/4$ has order $s^3$ vertices by counting the eight faces. Pairs a bounded distance apart have surface paths of bounded length. On a common face use coordinate steps. On different faces first move within the first face until the second pinned coordinate agrees, then use the second face. Any surface edge loop of bounded length has a filling by boundedly many nearby surface plaquettes for $r$ sufficiently large. Indeed all extreme coordinates attained have only one sign each. Push those coordinates successively to their corresponding extreme, sweeping the edges through unit squares. Each edge stays on the boundary, since any pinned coordinate it shares is held fixed until it acquires another. With an extreme coordinate pinned throughout, contract the remaining loop inside that face by the same moves. Degenerate squares require no plaquettes. In particular the holonomy chord of any such loop costs at most the sum of the filling chords, by bi-invariance. All uses below have uniform length bounds. Bounded $r$ can be absorbed in the constant in (3).

Let $Y_x(s)$ count action on surface plaquettes meeting the ball at $x$ of radius $s$. Choose a sufficiently large absolute $C_0$, and put
$$
 R_x=\min\big\{L,\inf_{z,s}\big(|x-z|_\infty+s\big)\big\},\qquad
 z\in\Sigma_r,\quad s\ge1,\quad Y_z(C_0s)>1/s .
$$
Then $1\le R_x\le L$, it is 1-Lipschitz, and $Y_x(C_0 s)\le1/s$ if $1\le s<R_x$. Moreover
$$
 \sum_x R_x^{-4}\le C(r^3/L^4+J(L)Y).                              \tag{4}
$$
For dyadic $a\le R_x<2a$ with $2a<L$, there must be action at least $1/(2a)$ within $C a$ of $x$. Each plaquette counts at most $Ca^3$ times. The last one or two scales use the volume bound.

Let $\xi_z$ be independent standard real Gaussian four-vectors viewed as quaternions. Use
$$
 V_x=\sum_z R_x^{-3/2}(1-2|x-z|_\infty/R_x)_+\,P_{xz}\xi_z,
 \qquad g_x=V_x/|V_x|.
$$
$P_{xz}$ multiplies links along a surface path from $x$ to $z$, in path order. Put $U^g_{xy}=g_x^{-1}U_{xy}g_y$. The covariance of $V_x$ is a scalar times identity bounded above and below by absolute positive constants. Only pairs in the displayed support require paths. At $K_x=\lceil R_x\rceil$ equal time steps sample
$$
    \pi_r((1-t)x+t z),\qquad \pi_r(v)=r v/|v|_\infty,
$$
round each coordinate to the nearest integer and join consecutive points by the bounded paths above. These samples remain on the surface. Fix deterministic tie and path conventions.

For neighbors $x,y$, let $d=E|V_x-U_{xy} V_y|^2$. Changes in the scalar weights alone cost $C/R_x^2$ by Lipschitz continuity and counting. On common support compare the two paths step by step, padding the shorter one with its endpoint. The numbers of steps differ by at most one, and corresponding points stay a bounded distance apart by the Lipschitz bound of $\pi_r$ at radii at least $r/2$. Join them by bounded paths, initially by the edge $xy$ and finally by the constant path. Each step loop fills as above within bounded distance of its sample. Thus the chord comparison telescopes over steps.

For $R_x\ge4$, group step indices $k$ dyadically at sizes $a<R_x$, including $k=0$ at size one and merging the last short group so that there are $O(a)$ indices per group and $k\asymp a$ except for zero. All fillings in the group are within $C_0 a$ of $x$. For any fixed plaquette the number of targets $z$ using it at index $k$ is $\le C (R_x/a)^3$. For $k=0$ use the volume bound. Otherwise the projected sample at time $t=k/K_x$ must be within a constant of that plaquette (use the endpoint at $t=1$ if padded). On each face of possible targets, one component $z_i=\pm r$ is fixed. That component of the unprojected sample is fixed as well and has absolute value $\ge r/2$, so the radial normalization has a Lipschitz inverse on this set with absolute constant. Thus the diameter of the allowed targets on this face is $O(1/t)$. This proves the count also along ridges and corners.

By Cauchy over the $O(a)$ chords in this group, summing squared errors with weights at most $C R_x^{-3}$ over targets and using the count at each index costs at most $C Y_x(C_0a)/a$. The triangle inequality in second norm gives
$$
 \sqrt d\le C/R_x+C\sum_a (Y_x(C_0a)/a)^{1/2}.
$$
If $b^4=\max_a Y_x(C_0a)/a^3$, each summand is at most $\min(1/a,ab^2)$, whose dyadic sum is $\le Cb$. For $R_x<4$ use the bounded variances. Consequently (4) and summing the maximum by the sum over scales give
$$
  \sum_{xy} d_{xy}^2\le C(r^3/L^4+J(L)Y).
$$
Projection to unit length costs one logarithm. On $|V_x|\le1/L$ use the trivial fourth-power bound at probability $O(L^{-4})$. Else the chord is bounded by $2|V_x-U_{xy}V_y|/|V_x|$. Given $V_x=v$, the numerator before division has fourth moment at most $C d^2(1+|v|^4)$, by Gaussian regression (regression norm $O(\sqrt d)$ and residual covariance $O(d)$). Integrating $|v|^{-4}$ outside the small ball costs $C J(L)$ in dimension four. Taking expectation proves existence in (3).

## 2. Interpolating two surfaces

Take concentric radii $r$ and $r+4L$, with arbitrary prescribed surface links $z,y$. Let $K(y,z)$ integrate the weight $e^{-\beta\sum h_p}$ over every free edge in the closed annulus with product Haar, using only the plaquettes there other than the two pure surface sets. Keep $1\le L\le r/100$. Then
$$
 1\ge K(y,z)\ge
 \exp\{-C\beta J(L)^2[L(Y_y+Y_z)+r^3/L^3]-Cr^3L J(\beta)\}.         \tag{5}
$$
Indeed gauge the two surfaces separately by (3), preserving the integral by changes on the free links. For each boundary of radius $b$ project nearby vertices by rounded $\pi_b$. Map edges between such vertices to bounded surface paths between the projections, using reversals consistently and the original edge on the boundary. Write $Q_e$ for these path transporters. A projected plaquette loop fills in a bounded neighborhood. At each fixed integer radius the multiplicity at any projected site is bounded, since the inverse dilation has bounded Lipschitz constant there. Hence a surface edge or plaquette has multiplicity $O(L)$ in the path and filling estimates through the collar.

At distance $j$ from this boundary use the edge assignment $Q_e^{t_e}$ with $t_e=(1-j/L)_+$, taking the **minimum endpoint distance** for $j$. Use identity in the middle. The two constructions are disjoint, including all plaquettes touching nonidentity edges. Bounded small radii in (5) can use the crude action bound of twice the number of annular plaquettes, enlarging the constant over finitely many sizes. Powers use any shortest logarithm, opposite on the reversed edge. For each oriented square with these assignments,
$$
 |1-\textstyle\prod Q_e^{t_e}|^2
 \le C\left(|1-\textstyle\prod Q_e|^2+
       \sum_e |1-Q_e|^4+ L^{-2}\sum_e |1-Q_e|^2\right).
$$
Indeed varying the exponents to a common $t$ costs $C L^{-1}\sum |1-Q_e|$ in chord. Uniformly on the sphere $Q^t=1+t(Q-1)+O(|1-Q|^2)$, by Taylor near identity and boundedness elsewhere. Expand both products and subtract the linear terms. Sum, using $L^{-2}a^2\le a^4+L^{-4}$, the bounded path and filling lengths and (3). The resulting action is at most $C J(L)^2[L(Y_y+Y_z)+r^3/L^3]$. Vary each free link in a cap of chord $\beta^{-1/2}$ about its assigned value. The added action after allowing a factor two is $O(r^3L/\beta)$, and each cap has Haar mass at least $c\beta^{-3/2}$ by the three-sphere volume. This proves (5) without any choice of gauges measurable in both boundaries.

## 3. Conditional action and rare comparisons

With exterior fixed on and outside the outer surface, the conditional law of all inner closed-cube links $x$, including its surface $z$, has density proportional to
$$
              e^{-\beta H_r(x)} K(y,z)                             \tag{6}
$$
against product Haar. Every edge in the free set has an endpoint strictly inside the outer cube and each touching plaquette lies in that cube. The same separation at the inner surface proves the factorization. A square whose four vertices have maximum radius exactly $r$ lies on a face, since otherwise choosing the inward end on both varying coordinates would give a vertex strictly inside.

To prove (1), take a target cube of radius $n$, surround it by radii $r$ ranging from $2n$ to $3n$, and choose $L=\lfloor c n/J(n)^2\rfloor$ with a sufficiently small absolute $c>0$ for all sufficiently large $n$. For fixed $r$ bound the exponential moment of $\beta H_r/2$ in (6). In the numerator drop $K$ and retain $k=\#\text{edges}-\#\text{vertices}+1$ independent Haar plaquettes in the inner cube. Recursively take such a collection in the first layer and append all mixed plaquettes between consecutive layers, one per new tangential edge. Conditional on normal links, each layer uses fresh independent Haar tangential edges once, giving the claimed independence and count by induction from an interval. The upper is $(C\beta^{-3/2})^k$ by the Haar radial density. In the denominator gauge-fix a spanning tree, put each of the remaining $k$ edges in the identity cap and apply (5) with $H_r\le Cr^4/\beta$, $Y_z\le Cr^3/\beta$. The tree reduction follows by conditioning on its links and Haar invariance, including invariance of $K$ at its inner surface. After cancellation and Jensen,
$$
 E_y H_r\le C\{n^4/\beta + n^3 L J(\beta)/\beta+
 J(L)^2[L(Y_y+n^3/\beta)+n^3/L^3]\}.                              \tag{7}
$$
Use strong induction on (1) with constant $C_1$. Given links at distance at least $10n$ from the target, the average of $E Y_y$ over $r$ is at most $C C_1[n^3/\beta+J(n)^8/n]$. Indeed different radii count disjoint surface plaquettes, and a fixed number of overlapping cubes of radius $\lfloor n/100\rfloor$ cover the surfaces with their tenfold enlargements clear of the conditioning. Apply induction and the tower rule. The coefficient after multiplying by $C L J(L)^2$ is at most $C c$ relative to the desired inductive bound. The deterministic $J(L)^2 n^3/L^3$ term costs $O_c(J(n)^8)$. The entropy term is $O(n^4/\beta+1)$ by splitting at $\beta=n^4$ and using monotone decrease of $J(\beta)/\beta$ above the split. Choose $c$ first, then $C_1$ to absorb deterministic terms and all bounded sizes. Since $H_n\le H_r$, this proves (1).

For a buffered $F$ as in the opening, enclose its support in a future cube of radius $r_0\asymp m$ retaining a positive buffer. The cube may extend far forward to do this. Set
$$
 d_m=\beta^{-1}+J(m)^8/m^4,\qquad L=\lfloor d_m^{-1/4}\rfloor
$$
for sufficiently large $m,\beta$. Take $r=r_0+a$ at integers $c_0m\le a\le2c_0m$ for small fixed $c_0>0$ preserving the buffer on both surfaces. Their good event is
$$
          A_a=\{Y_z+Y_y\le B m^3 d_m\} .
$$
Uniformly conditional on the entire support of $F$, the average probability of failure is at most $C/B$. Apply (1) on finitely many cubes of radius comparable to $c_0m/100$ whose tenfold enlargements miss the support. Each plaquette counts at most twice as $a$ varies. Discard deterministic radii with unconditional failure probability above $1/4$. At least half remain for $B$ large and the conditional price at most doubles.

On every good pair, (5) gives $1\ge K(y,z)\ge e^{-C_B W}$ by $L\asymp d_m^{-1/4}$, $L\le\beta^{1/4},m$ and (2). At a retained radius put $F_a'(y)=E_y[F\mathbf 1_{A_a}]$ using (6). For a given $y$ admitting any good pair, all $z$ with $Y_z\le Bm^3d_m$ have the same lower bound after doubling $B$. At least half of the exterior marginal consists of $y'$ having $P_{y'}(A_a)\ge1/2$. In the notation $Z_y$ for the integral in (6),
$$
   Z_y\ge e^{-C_{2B}W}Z_{y'}/2,\qquad
   E_y[F^2\mathbf1_{A_a}]\le 2e^{2 C_{2B}W} E_{y'} F^2 .
$$
The first inequality restricts to $z$ good with $y'$ and the second to those good with $y$. Integrate over typical $y'$ and use conditional Cauchy. Thus $\|F_a'\|_\infty\le 2e^{C_{2B}W}$. The average $F'$ over retained radii has raw second norm at most one. DLR identifies $[F_a']=[F\mathbf1_{A_a}]$ against every reflected-past test since the exterior contains that past. Hence
$$
         \|[F]-[F']\|^2\le \operatorname{avg}_a E[F^2\mathbf1_{A_a^c}]
              \le 2C/B .                                            \tag{8}
$$
The marks are gauge invariant by changing variables in the kernels. This proof uses no regularity of $F$ or lower bound on its supporting probability. At fixed $B$, $W=o(\log S)$ makes the supremum $S^{o(1)}$. Apply MA57 (7) to the three spatial differences in that note, then let $B\to\infty$ by (8) and remove the differences by MA57 (2). This gives the centered edge $3(1-\delta)/C_*$ under MA57 (3), the stated PE55 comparison, and the last-crossing hypotheses. Here $S=s/m$ is the auxiliary physical side from MA57 (3). This uses PE55 §§1–2 only. Its separate §3 size restriction would conflict with this regime. The upper test covers the indicated completion.

## 4. What the crossing actually has to see

Use MA57 §§1–3, including the growing initial scale and eventual upper at each cutoff. For an approximate maximizer move forward $\lfloor m/4\rfloor$ steps, retaining reflected pairing at gap $t=m-2\lfloor m/4\rfloor$. Apply (8) with $B$ fixed sufficiently large depending on $q$, then center. Orthogonal centering in the reflection space cannot enlarge the error. This gives a bounded $f$ of second norm at most one, supremum $D\le e^{C_q W}$ and
$$
     \mathcal C(f,f)\ge q/2,\qquad
     \mathcal C(g,h)=\langle[g-Eg],R^t[h-Eh]\rangle .
$$
There is an event in this enlarged buffered region with probability $p$ such that
$$
          c_q D^{-2}\le p\le 1/2,\qquad
          \mathcal C(\mathbf1_A,\mathbf1_A)\ge c_q p(1-p).           \tag{9}
$$
The probabilities here are under the actual volume-first law.

Here is a direct level argument. Split into positive and negative pieces on $2^i\le|f|<2^{i+1}$. On each signed piece integrate level indicators $\mathbf1_{|f|\ge 2^i s}$ restricted to that piece against a unit atom at $s=1$ plus $ds$ on $[1,2]$, multiplying by the signed $2^i$. Let $p_i$ be the unsigned piece probability, so $\sum_i4^i p_i\le1$. Discard indicators with the smaller of their two probabilities below $\epsilon D^{-2}$. Their total centered second norm costs at most $C\sqrt\epsilon$ by summing $2^i/D$ through $2^i\le D$. Choose $\epsilon$ small so the remaining pairing is at least $q/4$. If all remaining normalized diagonal event correlations are at most $\tau$, the contribution from $|i-j|\le N$ is at most $C(2N+1)\tau$ by reflected Cauchy and the squared sum bound on $2^i\sqrt{p_i}$. For $i>j+N$ the actual joint probability and the product of probabilities are both in $[0,p_i]$, so this tail costs at most $C\sum_i4^ip_i 2^{-N}$. The other tail is identical. First choose $N$ large, then $\tau$ small depending only on $q$. Taking complements if necessary gives (9). The argument works for an infinite negative tail by truncation. Compare Rémi Peyre, [Sharp equivalency between ρ- and τ-mixing coefficients](https://www.normalesup.org/~rpeyre/pro/rech/taumixing.pdf#page=7), Theorem 3.1, (34), and the comparison via levels after (12). The probability floor and the reflected diagonal test here use the extra amplitude and positivity.

After another $\lceil t/2\rceil$ forward steps the centered variance-one indicator has squared reflected norm at least $c_q-o(1)$ by the one-step bound of MA57. Its energy remains in a fixed compact subinterval of $(0,\infty)$ up to arbitrarily small fixed loss by MA57 (1) and the buffer. This is a nontrivial **normalized Gram** witness. If probabilities in (9) stay bounded below along a subsequence, the witnesses themselves are uniformly bounded. As in MA57 §3 one may average over a small forward spacetime cube, preserving the reflected signal by the energy cutoff and momentum bound and giving raw continuity for all shifts and fixed products. The resulting bounded local law then has a simple time vacuum by MA57 (1). A lower bound that decays as in (9) does not give this conclusion.

**A weaker sufficient condition for bounded matching.** On the full width-$Am$ box let $S_m$ be the positive operator on real gauge-invariant raw $L^2$ representing the centered reflected form at gap $m$. Constants are killed and $\|S_m\|=b(m)=b$. If $f_m$ is a centered raw unit approximate maximizer with deficit $\epsilon_m=b-\langle f_m,S_m f_m\rangle\to0$, then
$$
  \|(b-S_m)f_m\|_2^2\le b\epsilon_m,\qquad
  \langle g_m,S_m g_m\rangle\ge
       b^{-1}\big(b E|f_m|-\sqrt{b\epsilon_m}\big)_+^2,\quad
  g_m=\operatorname{sign}(f_m).                                   \tag{10}
$$
Take the sign at zero to be one. The first inequality follows from the spectral interval $[0,b]$. For the second pair the residual with $g_m$ and use Cauchy in the positive form. Thus $\limsup E|f_m|>0$ on **one** optimizing sequence suffices for a bounded nontrivial witness on a subsequence. Shift the centered sign by $\lceil m/2\rceil$ and average as above. This improves the sufficient square-tail condition of MA57 §3. For example, equip a product of a fair and a rare Bernoulli coordinate with the stationary temporal kernel $aI+(1-a)\Pi$, $0<a<1$, where $\Pi$ draws the whole pair afresh. The sum of their two centered unit coordinates divided by $\sqrt2$ is a maximal one-step direction with nonvanishing first absolute moment and nonuniform square tails as the rare probability tends to zero. The rare coordinate alone has first absolute moment tending to zero. This test is purely temporal. Neither (10) nor the existence of a bounded direction excludes an additional hidden stationary vector without a separate upper on the full normalized class.

## 5. Quantifier tests and remaining issue

* MA57 §2 needs only the strict upper $b(t)<q$ at the listed gaps of its averaging construction, through arbitrarily large **fixed** multiples of $m$ before refinement. In particular it suffices to have $b(m)\ge q$ and $b(t)<q$ for $m<t\le D_\beta m$ with $D_\beta\to\infty$ for simplicity and (9) on the limit. For any fixed physical $h>0$ the required number of averaging rounds is bounded once the support bound is fixed. The spectral bound at zero follows after taking $h\downarrow0$ in the limit. For summability in MA57 (2) integrate the limiting absolute spatial covariance, bounded pointwise by the same integrable power, then use Fourier inversion. This formulation gives no uniform finite-cutoff summability at arbitrarily large distances. To use MA57 (5) on a simultaneous auxiliary cube one must still cover gaps of order $s$, for instance by $D_\beta\ge 10 S$, or keep the original last crossing. Indeed for a lattice separation $t\le s$ stop the averaging proof also at the largest $j$ with $r_j\le t$. For $h<1/(8t)$ this bounds the spectral weight by $C(r/t)^\alpha$ instead of $C(rh)^\alpha$. Integrating still gives the return bound at $t$, using the trivial estimate for $t<r$. At the stated full last crossing I found no failure of the gap nesting, momentum-plane exclusion, or CM57's conditional replacement on the specified sector. The PE55 entropy is against its own auxiliary reference before the marginal minimization, and the extra true-law variance is needed in MA57 (7).
* A bounded interval in scale ratio can miss much later crossings. Consider the non-Wilson stationary Gaussian control of MA57 §5 with independent white noise, one species $C_1$ of mass $1/l$ with coefficient one and another of mass $1/l^2$ with coefficient one. For $t\le Dl$, the latter restricted to a box of width $At$ has covariance operator norm $O_{D,A}(l^{-2})$. Indeed its symbol is $\mu^2/(\mu^2+4\sum\sin^2(p_i/2))$ with $\mu=l^{-2}$. Above frequency $1/l$ this is $O(l^{-2})$, and below it the squared Fourier polynomial of a unit coefficient vector is $O_{D,A}(l^4)$ by counting. Integrating $C\mu^2/|p|^2$ in four dimensions gives the claim. The same bound holds between two boxes by Cauchy. Thus on each fixed interval $[C l,D l]$ the maximal correlation is at most $e^{-d_1(0) C l}+O_{D,A}(l^{-2})$ by white noise and Hermite expansion. A bump at scale $l$ gives a fixed lower and a second bump at $l^2$ does too. The last crossing can jump by an unbounded factor relative to the first witness even with all six swaps. The slower species disappears in the fixed-support sector at scale $l$ by the same estimate. For the static hazard, an independent reversible bit of probability $l^{-2}$ with refresh probability $1-e^{-1/l^2}$ has vanishing bounded covariance in $O(l)$ steps but normalized return $e^{-\lfloor l T\rfloor/l^2}\to1$ at every fixed physical $T$. This temporal control violates the normalized upper, as it should.
* For a gapped control of rate one the return ratio at increment $\tau$ equals $e^{-\tau}$ at any wait. In the gapless Gaussian mixture of MA57 §5 with summably small positive species weights down to zero, the ratio tends to one for every fixed increment by spectral tilting toward zero. Its local covariance upper and simple time vacuum do not supply a rate. The same upper alone cannot prove the MA57 (3) heat estimate. Any use of the latter for a physical theory needs matching at its own inverse spacing $m$, support and buffer control for a total family, and a justification of any extra sectors. Neither (1) nor (8) locates that spacing or identifies a Yang–Mills field theory.
* Search on the default branch for “vacuum uniqueness” with “maximal correlation” returned no hits. The open PR query “Wilson scale” included [#10133](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10133) and [#10114](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10114). A primary literature screen for discrete Uhlenbeck estimates and radial gauges included Ilya Chevyrev's [two-dimensional torus paper, §4](https://doi.org/10.1007/s00220-019-03567-5). That section treats a two-dimensional lattice and rectangular holonomies. No three-dimensional estimate is imported. Peyre's author PDF above was read directly, without using a mirror. The next test is to obtain a fixed positive lower bound on $E|f_m|$ in (10), or directly on the probability in (9), on a scale having the long upper interval. Failing that, the heat estimate on sizes meeting (2) is still needed for the entire raw second-norm completion.

Run [match58.py](match58.py) for [finite falsification probes](MATCH58.txt). These do not certify the estimates or their prior inputs.

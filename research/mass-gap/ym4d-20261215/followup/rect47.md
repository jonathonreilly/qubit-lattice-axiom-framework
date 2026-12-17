# RP47. Exponential precision from parallel Wilson planes

17 December 2026 UTC. Lead47 and lagcritic47, OpenAI GPT-6.3 Astra max. Working proof using [CP47](plane47.md), [SL47](lag47.md), [P9](plateau9.md), [TR42](tensor42.md) and [ZC46](zcritic46.md). A separate context supplied the enlargement and circle argument. All readings are same-family. No independent or formal verification.

## 1. A longer time range at the same short heat

Use [SL47 §§1,3–4](lag47.md), ordinary pure isotropic Wilson SU(2) in four dimensions, half trace, probability Haar and $\beta>0$, stationary time first at each even spatial side $n$. Take $a=1/m\downarrow0$, $L=n/m\to\infty$, even $j$, $T=j/m\sim C_*\log L$ with fixed $0<C_*<\infty$. All auxiliary rectangles use that very coupling. For any spatial triple $B$ write $Z_b(B)$ for the full heat at $b$ lattice steps using its **own** physical Perron normalization. Suppress $B$ for the original cube. As in SL47 use $H_b$ for original flat-neutral heat including the vacuum, $r$ for the largest off-vacuum neutral eigenvalue of the original one-step transfer, and set
$$
 D=1+\log Z_{n/2},\qquad S=L/D,\qquad
 A(q)=\sum_{i=1}^q (H_{ij}-1)/i,\qquad 1\le q\le\infty .
$$
The **new budget** is
$$
 \boxed{\qquad \limsup\frac{\log H_j}{\log L}<\frac18,\qquad
                            A(q)=o(S) .\qquad}                         \tag{1}
$$
Then SL47 (9)–(10) and its return and edge conclusions hold through $qT$, with the simplicity conclusion for $q=\infty$. In particular, if $H_j=O(1)$, every diverging delay $B_0$ with
$$
                            \log(1+B_0)=o(L)                           \tag{2}
$$
retains the full zero atom of any positive-time matched bounded local prediction. This follows by taking $q\ge B_0/T$ with $\log q=o(L)$. In this bounded case $-\log(1-r^j)=o(L)$ suffices for $q=\infty$ by SL47 §1. Thus, under the short heat bound, any additional limiting local vacuum requires a splitting at least exponentially small along a subsequence, in the sense $1-r^j\le e^{-cL}$ for some fixed $c>0$. Along a fixed matched sequence with an extra vacuum, $\liminf[-\log(1-r^j)]/L>0$, since a subsequence with ratio tending to zero also preserves that vacuum in the matching. There is no assumed uniform lower bound on the overlap.

The comparison below uses only the original heat at $j$ to pay for every rectangle. In particular there is no separate hypothesis about two short sides. The Wilson upper at the calibrated coupling is **open**.

## 2. Thermal prices under changing one side

Hold two spectator lengths fixed and write $\mathcal Z(b,u)$ for the raw ordinary partition on those lengths with remaining periods $b,u$. Write $Z_b(u)$ locally for the full heat. As in [P9, crossed positive sums](plateau9.md),
$$
 \log\mathcal Z(b,u)=b E(u)+\log Z_b(u)=u E(b)+\log Z_u(b),\qquad
 E(u)=\ell u+\kappa(u)
$$
with $\kappa\ge0$ nonincreasing. Indeed $E$ is the long log-root of $\mathcal Z$, convex in the remaining integer length by the positive transfer and of at most linear growth. Hence $\ell=\lim E(u)/u$ exists and the successive differences of $E$ are at most $\ell$. Nonnegativity follows from $\mathcal Z(b,u)\ge e^{u E(b)}$ by taking $b\to\infty$. At $j<n$ put $\alpha=2n/(n-j)$. Then
$$
 (n-j)\kappa(j)\le\log Z_j(n),\qquad
                      \log Z_j(2n)\le\alpha\log Z_j(n).               \tag{3}
$$
For the latter use $Z_{2n}(j)\le Z_n(j)$ and
$\log Z_j(2n)-\log Z_j(n)\le n\kappa(j)+j\kappa(n)$.
These use the ordinary positive sum with its actual top. Only on the original cube do we compare to neutral heat, $g=\log Z_j\le\log(8H_j)$ by [J9](joint9.md).

Take $p=6j$, $C=(2n,2n,2n)$, $B=(2n,p,2n)$. The **product** of the spatial reflection price and the CP47 diagonal price has a cancellation. In the following display the spectators in $\kappa$ are $2n,2n$.
$$
 \begin{split}
 \log\left[Z_p(C)\frac{Z_n(B)^2}{Z_{2n}(B)}\right]
 &=2\log Z_p(n,2n,2n)+p(2\kappa(n)-\kappa(2n))\\
 &\le \left(2+\frac{2p}{n-j}\right)\alpha^2 g
   =(8+o(1))g .                                                       \tag{4}
 \end{split}
$$
Indeed expand both raw orientations at $(p,2n)$ and $(p,n)$, then use monotonicity of $\kappa$ and the two applications of (3) with the other sides enlarged in turn. Bounding the two numerators separately would lose a factor at this step.

## 3. A rare change on the true stationary cylinder

Let $F$ be any gauge-invariant real mark of modulus at most one, supported in $[0,d]\times[-d,d]^3$ for even $d\asymp m$. Use a fixed even pitch $p_0\asymp m$ as in ZC46 (7), a fixed $t\ge1$, and the largest dyadic
$r_0\le c_0 L/(D+t)$ with $c_0$ small. Take the cube of translates at $p_0\{0,\ldots,r_0-1\}^3$ so the whole support has span less than $n/2$ on every spatial axis. Its mean is $F_{r_0}$. For any $0<\delta<1/4$ and integer $d\le h\le n-d$, I obtain
$$
          P(|F_{r_0}-U_0^h F_{r_0}|\ge\delta)
                   \le e^{-c_{\delta,t} S}                            \tag{5}
$$
eventually, under just the first condition in (1). Constants may depend on the margin in that condition, $C_*$ and the fixed support bounds. Here $P$ denotes stationary probability and $U_0$ is the one-link time shift.

**First enlarge three directions.** For any such event $A$, including restricted groups of its translates, [TR42 (1)](tensor42.md) with time period $2n$ gives $P(A)^2\le Z_{2n}Q_{2n,n,n,n}(A)$ with $Q$ ordinary periodic probability in the order $(0,x,y,z)$. The span is at most $n$, so the half-period comparison applies. To double $x$ take the normalized $x$ transfer $R_x$ with its current three spectator lengths and a width-$w$ insertion $K_A$, $w\le n/2$. Use $V=K_A R_x^{n/2-w}$. With $Z$ evaluated on those spectators,
$$
 Q_{\rm before}(A)
  =\frac{\operatorname{Tr}(R_x^{n/2}V)}{Z_n}
  \le Z_{2n/3}^{3/4}
     [Z_{2n} Q_{\rm after}(A)]^{1/4}.
$$
Here a noninteger power means the spectral sum. This is Schatten Hölder with exponents $4/3,4$. The fourth power of the second norm is the trace of $(V^*V)^2$, a fourfold reflected insertion in period $2n$. Drop three copies of a nonnegative indicator. All boundary links are integrated with the usual shared weights. Apply the same step in $z$. Each heat factor is bounded by $\exp(O(g))$ by (3), since all current spectators are $n$ or $2n$ and the exponent is at least $j$. Thus
$$
             P(A)\le \exp(O(g))\, Q_{2n,2n,n,2n}(A)^{1/32}.            \tag{6}
$$
The powers affect only fixed constants. Enlarging before making a short side avoids an uncontrolled heat with two reduced lengths.

**Next take many planes on one field.** Partition the $y$ indices of the cube into residue classes modulo $\lceil4j/p_0\rceil$. Each has $M\asymp_t S/\log L$ members, at cyclic spacing at least $4j$, including at the wrap. A plane mean $G_i$ averages the $N=r_0^2$ translates at one such $y$ over the full $x,z$ grid. Define
$A_i=\{|G_i-U_0^hG_i|\ge\delta/2\}$.
Each event fits in a strip of $y$ width $j$ since $2d<j$. If the class mean changes by at least $\delta$, at least $\delta M/4$ of these events hold, by boundedness. For any nonempty subset $I$ in a class,
$$
 Q_{2n,2n,n,2n}\left(\bigcap_{i\in I} A_i\right)
       \le Z_j(C)\prod_{i\in I}
           [Z_p(C)\,Q_{2n,2n,p,2n}(A_i)]^{1/2}.                     \tag{7}
$$
Use the ordinary $y$ transfer for the current spectators $C$. Pad each insertion by $R_y^j$ at each end, giving width $3j$. At least $j$ steps remain in every gap. One gap costs at most $Z_j(C)$ in trace norm, the others cost at most one in operator norm, and the denominator is at least one. Bound the operator norm of each padded insertion by its Hilbert–Schmidt norm. Its square is the reflected pair on the short period $p=6j$ with precisely the normalization $Z_p(C)$. Drop one indicator. The strip may be re-centered for each such single comparison since its width is less than $p$. This is a product bound on a joint event. It introduces no independence assumption.

By [CP47 (1)](plane47.md) at the actual $h$ and (4), each bracket **before** the square root is at most
$$
 C_\delta \exp((8+o(1))g)\frac{1+h/m}{r_0^2}
     \le C_{\delta,t}\exp((8+o(1))g)\frac{D^2}{L}\le L^{-\epsilon}
$$
for some fixed $\epsilon>0$, using $D\le1+g$ and the strict first bound of (1). Sum over at most $2^M$ choices of the bad subset. The log price of the outside factor in (7) is at most $\alpha^3 g=O(\log L)$. The union over $O(\log L)$ residue classes and (6) prove (5) since a change of the cube mean needs one class mean to change that much. The cost is proportional to $M\log L$ in the exponent. Both the time-circle contact estimate in CP47 and the true normalization in (4) enter here.

## 4. All waits in the budget and scope

Use $k=\lfloor n/(2j)\rfloor\asymp L/\log L$ in SL47 (6)–(7) with the entire $G=F_{r_0}$. For Borel sets at separation $\delta$ the first $k$ pair probabilities, at lags $d+uj$, $0\le u<k$, are at most (5). At any integer $1\le v\le q$ the pair probability at $d+vj$ is at most
$$
 e^{A(q)}\left[2k e^{H_j-1}e^{-c_{\delta,t}S}
       +\left(\frac{H_j-1}{k-1}\right)^{k-1}\right]=o(1).            \tag{8}
$$
Indeed $H_j-1\le A(q)$, and for positive excess the negative log of the last power is at least $cL$ by $H_j\le L^\gamma$ eventually for some $\gamma<1/8$. The zero case has zero remainder. All constants for (5) are fixed before using little-oh. Spectral multiplicities, repeated nodes and $q=\infty$ are covered by SL47. Local flat invariance survives the full cube mean and the indicator.

Use finitely many value intervals, send $\delta$ to zero and project onto the initial slice as in SL47 §4. The ZC46 multiplier exception has weight $O(e^{-t})$, since the same cube is used. Take cutoff limits before $t\to\infty$. As $D=O(\log L)$, $L^2=o(S^3)$, so [ZC46 (1)](zcritic46.md) identifies the return at $L^2$ with the entire limiting atom under the stated matching. This proves SL47 (9)–(10) with (1), uniform in absolute size over additional waits. For $q=\infty$ it proves simplicity after subtracting the stationary constant. The [RR46](rows46.md) positive-band exclusion applies with $\delta_{\rm RR}=0$ because $g=O(\log L)$. For every vector $f$ in the vacuum complement of that matched local completion, every wait $w\ge0$ and physical increment $\tau>0$,
$$
 \|e^{-(w+\tau)E_{\rm lim}}f\|\le e^{-3\tau/C_*}\|e^{-wE_{\rm lim}}f\|.
$$
The finite-cutoff comparison is absolute and need not control normalized cutoff signals of vanishing norm. No extra sectors have been added to the specified completion. Construction, nontriviality, continuous symmetries and identification with continuum Yang–Mills are still separate.

## 5. Failure tests and next estimate

* [LC47 §3](lagcritic47.md) has bounded $H_j$, a visible splitting of order $e^{-2\alpha\sqrt L}$ and a loss of the whole atom at waits satisfying (2). It already violates the Wilson diagonal product bound. A simpler synchronized sign at energy $e^{-L^{3/4}}$ passes (1) even at $q=\infty$, but changes by two after a lag of physical size one with probability of order $e^{-L^{3/4}}$. Every plane and the cube read the same sign. This violates (5) even though it evades a probability test with exponent only $\sqrt L$. At energy $e^{-L^2}$ the sign can pass (5) and fails the infinite budget.
* For the free massless Bose comparison with zero oscillator omitted, $\log H_j\gtrsim(L/\log L)^3$ on the momentum annulus $1\le T|\mathbf p|\le2$. This violates the first inequality in (1). Independent fixed-energy bits of multiplicity $\lfloor L^3\rfloor$ with $C_* E>3$ satisfy both at $q=\infty$. These are comparisons of the budgets outside Wilson theory.
* The unresolved Wilson obligation is to bound the original $H_j$ and the repeated cost at the actual positive calibration. In the bounded case one may now allow any sublinear negative log splitting. This still permits a hidden nearly degenerate sector to defeat the test through an exponential or smaller splitting. Test its local visibility, for example via [CR47](critic47.md) or [TC47](thcritic47.md). The two calibrated thresholds of SL47 (12) remain sufficient without a restriction on a fixed feasible $C_*$. No claim about another gauge group follows.

[Finite comparison controls](rect47.py) · [output](RECT47.txt). The [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round47.md) includes the underlying trace and reflection work. The new calculations here use only those finite proofs and the linked same-family developments.

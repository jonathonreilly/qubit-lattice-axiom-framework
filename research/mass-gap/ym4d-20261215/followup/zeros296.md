# ZE296. A vacuum dichotomy for the zeros of one Wilson count polynomial

30 December 2026 UTC. Same-family working argument on [HM273 §§1–2](match273.md) and [AP233 §1](pins233.md). The auxiliary finite boxes in §3 use [PM295 (1)](pins295.md). [Finite checks](zeros296.py). No independent verification or empirical input.

## 1. An amplified list on the actual stationary law

Take the same unselected, isotropic pure SU(2) Wilson laws and depth subsequence as HM273, inverse spacing $m$, probability Haar, action $\beta_m(1-\operatorname{Tr}U_p/2)$ per positive face, $\beta_m\asymp\log m$. Take stationary time at each spatial side with integrated time links, both spatial halves and the true Perron divisor. Take the spatial limit first at each depth. All assertions of equivalence refer to the HM273 buffered space, including its history and reconstruction premises.

Use the countable real continuous gauge-invariant cylinder tests of [GP274 §1](match274.md), rescaled to $[0,1]$. Include the following countably many tests on the same HM273 experiments. Take finitely many integer physical translates of any test on separate histories, average their outputs and apply a continuous piecewise linear threshold with rational breakpoints. A translated copy uses the entire word, including all its internal shared variables. Use fresh histories across copies on the **same** field. These are continuous tests on finite lists already provided by HM273. Their supports fit fixed physical cubes, word by word. Write $F_{i,m}$ for conditional means given the Wilson field, $h_{i,m}=\Pi_m F_{i,m}$ for their projections onto translation invariants, and $H_i$ for the joint limits of these bounded random variables $h_{i,m}$.

If the vacuum is simple every $H_i$ is constant by HM273 §2. Otherwise some $H_i$ is nonconstant, since the centered vectors of the original list span densely off constants and their static squared norms are $\operatorname{Var}H_i$. In this case, for every $0<\eta<1/4$ there is a **fixed** $j$ with
$$
 \Pr(H_j<\eta)>0,\qquad \Pr(H_j>1-\eta)>0 .                         \tag{1}
$$
Indeed choose a rational linear ramp $q$ with zero and one plateaus both of positive $H_i$ mass. Use $b^3$ translates on a spatial grid of fixed even integer physical pitch greater than eight times a support radius with slack. The output average differs from $h_{i,m}$ in raw second norm by at most $C_i/b$, uniformly at sufficiently large depth. For distinct copies the covariance after projection is bounded by $C_i(1+|z-z'|_\infty)^{-2}$ in grid units by AP233 and conditional independence of the auxiliary draws. There are $O(d^2)$ offsets at distance $d$ and the diagonal costs $O(b^{-3})$ in variance. Applying $q$ then conditioning gives
$$
 \|h_{j,m}-q(h_{i,m})\|_2\le C_i\operatorname{Lip}(q)/b.
$$
Choose $b$ sufficiently large for the squared bound divided by $\eta^2$ to be less than either plateau probability. Pass to the joint limit for this fixed word and use Chebyshev. This proves (1) without requiring a uniform approximation as the word changes.

At each $m$ retain $i\le\lfloor\log m\rfloor$ fitting the centered radius $a=\lceil m\log m\rceil$ cube (a common translation of a whole word is allowed). Draw a single index with weight $w_i=2^{-i}$ and assign unused probability to a constant. Average $F_{i,m}$ over $l^3$ spatial translates of pitch $8a$ on each of two independent fields. Set
$$
 Y=\tfrac12+\tfrac12(\bar F^+_{i,m}-\bar F^-_{i,m}),\qquad
 P(z)=E(1-Y+Yz)^k,\qquad c=P(0)=E Y^k.                              \tag{2}
$$
The index is shared across both fields and all $k$ draws. Conditional on the fields and index a bit can be drawn by choosing field plus or minus fairly and a uniform location with replacement, using a fresh history and bit of the specified mean, complementing on minus. Thus $P$ generates the number of successes. Symmetry gives $c\ge 2^{-k}$ and a palindromic polynomial of exact degree $k$.

## 2. Two possible zero distributions

Use $k=\lfloor\sqrt{\log l}\rfloor$ for large $l$. Take depth first and then $l\to\infty$. Conclusions about limits include both inner upper and lower limits. Count roots with multiplicity.

* With a simple vacuum **all** roots approach $-1$.
* With an additional vacuum the empirical root measures converge to **uniform probability on the unit circle**. For example the fraction with $|\log|z||<1/4$ and $\pi/3<\arg z<2\pi/3$ tends to $1/6$.

For simplicity compare $Y$ to the same expression with $\bar F^\pm$ replaced by $h_{i,m}^\pm$. Their raw second norm difference is at most $C/l$ by the preceding grid estimate, now with support radius $a$ and uniform constant. The replacement tends to $1/2$ in second norm by the fixed-index limits and summable weights. On $|z+1|=\epsilon$ with $0<\epsilon<1$, the depth upper limit of $|P(z)-((1+z)/2)^k|$, uniformly there, is at most $3k\,2^{k-1} C/l$ by factoring the difference of powers. This is eventually below $(\epsilon/2)^k$. Interpolating linearly between the polynomials avoids boundary zeros and preserves the count inside by the argument principle. This proves the first assertion.

For an extra vacuum, (1) and joint invariance give $c\ge w_j c_j(1-\eta)^k$ at every sufficiently large depth, $c_j>0$ independent of $l$. Indeed conditional on the two invariant records the two grid averages have respective means $h^\pm_{j,m}$. Apply Jensen and retain the pair of open events in (1), with the high event on plus. Thus $(-\log c)/k\to0$ by taking $\eta\downarrow0$ last.

Here is the needed polynomial argument. Emanuel Carneiro and Micah B. Milinovich, [The sharper Erdős–Turán inequality, §§1, 2.2–2.3, (2.4)–(2.6)](https://arxiv.org/abs/2612.39733), give in Theorem 1 the sharp Shu–Wang bound $\sup_I|\# I-k|I||<\sqrt{2k\log H}$ for a monic degree-$k$ polynomial $Q$ with $Q(0)\ne0$, arcs in turns and $H=\max_{|z|=1}|Q(z)|/\sqrt{|Q(0)|}$. Theorem 2 replaces the factor $\sqrt{2\log H}$ multiplying $\sqrt k$ by $\sqrt{4\pi h/(3\sqrt3\, L(2,\chi_3))}$ with non-strict inequality and $h$ the circle average of $\log^+(|Q|/\sqrt{|Q(0)|})$. Here $Q=P/c$, $Q(0)=1$, $H=1/c$ by nonnegative coefficients. Only qualitative equidistribution is used. We reproduce the needed source steps.

Write the roots as $\rho_j e^{i\theta_j}$. Moving each radius to one gives a monic $Q_0$ with $|Q_0|\le |Q|$ on the circle, since $\rho+\rho^{-1}\ge2$ and $\prod\rho_j=1$. The Fourier series of $\log|1-r e^{ix}|$ for $r<1$ is $-\sum_{n\ge1}r^n\cos(nx)/n$. It converges in second norm to the $r=1$ boundary function by square summability and pointwise convergence off zero. Factoring out radii greater than one now gives
$$
 \tfrac12\sum_j|\log\rho_j|=\int\log|Q|\le-\log c,\qquad
 \int\log|Q_0|=0,\qquad \int|\log|Q_0||\le-2\log c
$$
with normalized circle integrals. The $n$th Fourier coefficient of the latter log before taking absolute values gives $|\sum_j e^{in\theta_j}|\le4n(-\log c)$ for $n\ge1$. Divide by $k$ and approximate continuous functions by trigonometric polynomials. This proves the second assertion, including radial concentration. The sharp constants are unnecessary.

## 3. A finite pressure test that can ignore the highest moments

Replace the two fields by independent copies of the **finite** pin mixture of PM295 (1), and the grid by PM295 §4's four-dimensional grid, $r=\lceil m^{7/2}\rceil$, same $a$ as in §1. The reference $\rho$ here has its own normalized Wilson filling at each pin. Put $d=\log D=O(m^{168/17}\log m)$. For any two stationary Gibbs laws at the same coupling with means separated by $\delta$ on a retained word $i$, order them high then low. Pointwise domination on each field, Jensen and swapping the two laws give
$$
 c\ge w_i e^{-2d}[(1+\delta)/2]^k,\qquad
 \log E e^{tY}+\log E e^{-tY}\ge t\delta-4d+2\log w_i \quad(t>0).      \tag{3}
$$
An additional HM273 vacuum supplies $\delta\ge1-2\eta$ for one fixed index for all sufficiently large depths. Condition the original law on each of the two invariant events of (1) at finite depth. They have positive probability eventually and invariant conditioning preserves the DLR specification by translating local event approximations outside each fixed box. Thus for **any** $d=o(k)$ with $k\to\infty$ the uniform-circle conclusion of §2 is necessary. A fixed nonvanishing discrepancy in the normalized arc fraction along any such degree schedule suffices for simplicity on this matched space. A converse for these auxiliary pins is unavailable.

There is also a test on just the roots near $+1$, sensitive to a range of smaller tilts within the same polynomial. For each root $\alpha$ put $w=k(\sqrt\alpha-1/\sqrt\alpha)$, $R=|w|$ (either sign). For $1\le A<k$, $L=\log(k/A)$, $0<\epsilon\le1$, set
$$
 S=\frac{\pi}{L}\sum_{A\le R\le k,\ |\Re w|\le\epsilon R}\frac1R.
$$
For every law in (2),
$$
 \left|S-\frac1L\int_A^k
 \frac{\log(E e^{tY} E e^{-tY})}{t^2}\,dt\right|
 \le\frac{85+\pi/(2\epsilon)}L.                                       \tag{4}
$$
Take $A=m^{168/17}\log(2m)$, $k=\lceil m^{169/17}\rceil$, $\epsilon=L^{-1/2}$ eventually. Then $d=O(A)$ and $L\to\infty$. The integrand numerator is at most $t$. By (3), extra vacuum implies $S\to1$, since the integrated price is at most $(4d-2\log w_i)/(AL)$ for fixed $i$. Thus **any strict limiting deficit** suffices. The same implication holds on the all-family completion of [VP232 (4)](vacuum232.md) with its ultralimit if one takes the supremum over single gauge-invariant $[0,1]$ tests in $B_a$, weight one. Indeed $B_a$ eventually contains $B_{2\lceil Km\rceil}$ for every fixed $K$. The stationary diameter tends to one in that order if there is an extra vacuum. Gauge averaging preserves the two expectations.

In these limits one may further restrict the sum to $R\le k/L$. This only uses roots with $|\alpha-1|\le2/L$. The omitted weight is at most $6\pi(1+\log L)/L$ by partial summation using the counting bound below. Thus a vanishing fraction of the polynomial's roots can suffice even when its global empirical distribution looks uniform.

### Proof of (4)

Set $v=2k\operatorname{arsinh}(t/(2k))$. Then $0\le t-v\le t^3/(24k^2)$. Conditional on $Y$, the log moment of the count divided by $k$ at $\pm v$ differs from $\pm vY$ by at most $v^2/(8k)$ by twice integrating the tilted bit variance bound $1/4$. Therefore replacing the numerator by $\log[P(e^{v/k})P(e^{-v/k})]$ costs at most $1/3$ in the integral before division by $L$. Factoring at $P(1)=1$ gives this replacement exactly as $\sum_w\log|1-t^2/w^2|$.

Two root estimates suffice.

* $\#\{R\le s\}\le6s$. For $s\le k$, $R\le s$ implies $\sqrt{|\alpha|}\le2$ and $k|\alpha-1|\le2s$. Apply the circle mean log formula above to $P(1+z/k)$ on radius $4s$. Its log maximum is at most $4s$ and its value at zero one, so each inner root contributes at least $\log2$. For $s>k$ use the degree.
* $\sum|\Re w|/R^2\le1/2$. Divide $P$ by the factors $(z-\alpha)/(1-\bar\alpha z)$ for all roots inside the unit disk. The quotient has modulus at most one there by the boundary bound, and modulus one at $1$. The radial log derivative at $1$ is nonnegative, giving $\sum_{|\alpha|<1}(1-|\alpha|^2)/|1-\alpha|^2\le P'(1)$. Apply the same to $z^kP(1/z)$ for the outer roots. Add and use $|\Re w|/R^2\le |1-|\alpha|^2|/(2k|1-\alpha|^2)$.

Each ideal term $\log(1+t^2/R^2)$ dominates the true term and integrates with weight $t^{-2}$ over $(0,\infty)$ to $\pi/R$ by parts. The integrated difference is $\pi(1-\sqrt{1-u^2})/R\le\pi u/R$, $u=|\Re w|/R$. Indeed after $x=t/R$ the difference is $-\tfrac12\log(1-4u^2 x^2/(1+x^2)^2)$. Differentiate its weighted integral in $u<1$. The result before the factor $1/R$ is $4u\int_0^\infty dx/[(1+x^2)^2-4u^2x^2]=\pi u/\sqrt{1-u^2}$ by averaging with $x\mapsto1/x$ and substituting $x-1/x$. Positive real polynomial roots are absent. Hence the total replacement cost is at most $\pi/2$. Dropping angular exceptions from the full ideal weights costs at most $\pi/(2\epsilon)$.

At a cutoff $s$, the sum for $R\ge s$ of ideal integrals below $s$ is at most $\sum s/R^2\le12$ by the counting bound. The sum for $R\le s$ above $s$ is at most $\sum(\log2+2\log(s/R)+2)/s\le6(\log2+4)<29$ by that same bound. Charge both endpoints. This proves (4).

## 4. Failure tests and decision

* The runner checks (2) on a finite Wilson conditional law in four dimensions. Pin all links but one to the identity with six distinct incident faces. At $\beta=0.8$ the unpinned quaternion has class angle $\theta$ of density proportional to $\sin^2\theta\,e^{6\beta\cos\theta}$ by Haar and the six faces. Take $F=(1+\cos\theta)/2$ on one such face and $k=4$. Two quadratures agree on all coefficients. Keeping only one staple or using $v$ in place of $t$ in the root product fails the controls. This conditional exercise says nothing about the required thermodynamic limit.
* The PM295 §5 stationary Gaussian with covariance $e^{-h|x|_1}(1+|x|_1)^{-2}$, $h=0$ or $h>0$, and mark $(1+\tanh G)/2$ has simple invariant law. On the spatial grid the two-copy difference has second norm $O(l^{-1})$ even at $h=0$, by Gaussian interpolation (differentiate the two-point expectation in the covariance, giving the product of the bounded first derivatives in expectation) and shell summation. Thus all roots tend to $-1$ in §2 even for the massless case. In contrast the **large** finite tilts of §3 still see the massless coherent fluctuations of PM295. Use one Gaussian site per grid point. At $h>0$ the Gaussian concentration estimate of PM295 gives log moment sum $O_h(t^2/N)$ on the four-dimensional grid of $N\asymp m^{10}/\log^4 m$ sites, hence $S\to0$ since $k=o(N)$. At $h=0$, mean displacements of fixed size on that grid cost $O(N^{1/2})=o(A)$, so the same two opposite tilts force $S\to1$ on this control by taking the displacement arbitrarily large.
* A finite scalar comparison shows what (4) gains at the **same** top degree. Let either field's average be a bit of prior $p=e^{-\sqrt{Ak}}$. Then the PM295 opposing moment $[p(1-p)]^{1/k}\to1$, and its matched test (6) with signed reading twice that bit minus one and $c=0$ has lower limit at least $9/16$ for a fixed positive index weight and polynomial grid cost. Also (2) has $c^{1/k}\to1$. But $\log(E e^{tY}E e^{-tY})=(t-2\sqrt{Ak})_++O(1)$ uniformly in $t>0$ by the three possible values of $Y$. Hence $S\to1/2$. This is a finite reference artifact. A stationary alternative forcing the rare value would contradict the assumed domination with $d=O(A)$. Retuning the earlier moment order could also avoid the artifact.
* Keep the shared index. Drawing independent indices on the two fields can simulate an extra vacuum using only the constant tests zero and one.

**Decision.** Test a single fixed arc on the actual law, or a uniform deficit in (4) on the finite pin mixture. Main and open PR searches for Wilson vacuum Blaschke, Wilson Lee Yang zeros and Wilson pin mixture pressure returned no matches. [FZ271 (4)–(5)](match271.md) uses signed action zeros for a different affinity. The Wilson discrepancy or deficit, nontrivial total interacting match, vacuum simplicity and physical gap remain open.

# CC250. Rare Wilson action readings at arbitrary future times

28 December 2026 UTC. Use [CC249a](crit249a.md) with its inputs. The time width restriction disappears in its support-count case. A weighted coloring also permits much larger supports with small coefficient sums. The argument gives a complementary range for the large sets of couplings there. Charge the entropy of a **prediction** to many translates of the same squared measurement. No entropy assumption on the reading or on arbitrary slow eigenvectors.

## 1. Statement

Use pure isotropic Wilson SU(2) in four dimensions with probability Haar, $H_p=\beta(1-\operatorname{Tr}U_p/2)$ once per elementary face. Take stationary time first on periodic spatial side $s$ divisible by eight, both spatial half weights, integrated temporal links and actual Perron normalization. Use the stationary path $\mu$, conjugated positive Markov transfer $P$, initial spatial row $X_0$ and prediction $Vg=E[g\mid X_0]$. Take $\beta\asymp\log m$, $s/m\to\infty$.

Let $F_x$ sum the actions on the 24 faces of cell $x$, divided by four. Use $k$ real rows $zz^t=I_k$ on $N$ distinct cells in total, within an embedded spatial box of side at most $s/2$ and at **arbitrary finite future times**. The initial time of every cell is nonnegative. Use zero-extension differences in four directions and assume
$$
  \|\nabla z_i\|_2^2\le C\beta^{-d},\qquad k\le\beta^\gamma,
       \qquad 0<\gamma<3d/7.
$$
Use either of the following.

* At every tuning assume $N\le m^{1-\epsilon}$ for fixed $0<\epsilon<1$, $\max_i\|z_i\|_1^2\le\beta^{2a-\delta}$, $0<\delta<2a$, $0<d\le\min(1/10,\delta/4)$. Here $a=5/8$ or $21/20$ on the respective periodic mean inputs of [CC248 §7](crit248.md).
* At the good couplings with the exact pressure centering in [CC249a §4](crit249a.md), take $0<d<1/10$ and $ND\le m^{1-\epsilon}$ for fixed $0<\epsilon<1$, where
$$
       D=\max_i\sup_{\theta}\sum_{x\text{ spatial}}
                  \left|\sum_t z_{i,x,t}e^{it\theta}\right|^2 .
$$

Here $1\le D\le N$ by Parseval and Cauchy. Arbitrary positions therefore work in the second case for $N\le m^{(1-\epsilon)/2}$. If each spatial site is used at most $b$ times, $D\le b$, including interlaced placements. The good sets retain the fixed-side or separate spatial-first quantifiers there. They need not contain a tuned sequence.

For centered raw second-norm units $g=g(zF)$, uniformly over these arrays and arbitrary measurable processing, for every fixed $q>0$,
$$
      \sup_g\|1_{[e^{-q/m},1]}(P) Vg\|^2=o(1).                      \tag{1}
$$
This implies vanishing after any fixed positive physical wait, including the static part. The support restrictions in the second case are unnecessary for the thin slabs of CC249a. Joint readings at very remote times can interact arbitrarily.

## 2. One entropy payment

Fix $w=\lceil m\rceil$ and a real $g$ as above. Write $h=P^{2w} Vg$. Then $E h=0$, $\|h\|_2\le1$, $\langle h,(1-P)h\rangle\le C/m$ by the spectral theorem, and
$$
                          \|h\|_\infty\le e^{C\beta N}.           \tag{2}
$$
Indeed, [RA242 §2](rare242.md) applies to the $O(N)$ links of the measurements. Conditional on all other links the density on them relative to product Haar lies between $e^{\pm C\beta N}$ by bounded incidence, and so does the marginal. Apply this to $P Vg$ with the preceding row outside the measured links. Conditional Cauchy bounds this prediction, then use Markov contraction.

In fact in the two size tests $N\le m^{1-\epsilon}$ and $ND\le m^{1-\epsilon}$ one can replace $N$ by a smaller boundary count $B_0$ if available. Enclose all measured links in any finite set of future links and count faces using both that set and its complement. Conditional on the exterior, the law inside, relative to the normalized law with just its internal faces, is between $e^{\pm 2\beta B_0}$. Integrate for the same comparison to the marginal. The preceding row remains exterior. This gives (2) with $B_0$ in place of $N$, up to absolute constants. In the spatial-first case take such sets fixed before the spatial limit. Only the entropy upper uses this replacement, and $D$ still uses the actual rows.

For $f=1,(1+h)/\|1+h\|_2,(1-h)/\|1-h\|_2$, use $d\rho=f(X_0)^2d\mu$. Its relative entropy is $H\le C\beta N$ by (2), with the same possible replacement by $B_0$, and $d_f=\langle f,(1-P)f\rangle\le C/m$. Set $J=\lfloor m^{1-\epsilon/2}\rfloor$, using the exponent of the applicable case. Average the shifted densities at times $-j$ for $j=\lceil\beta\rceil,\ldots,\lceil\beta\rceil+J-1$, giving the probability $\bar\rho$. Its total variation distance from $\rho$ is $O(\sqrt{(J+\beta)d_f})=o(1)$ by Cauchy and the spectral theorem. For a local mark $A$ with translates $A_j$,
$$
      E_{\bar\rho} A=J^{-1} E_\rho\sum_j A_j,\qquad
      E_\rho B\le H+\log E_\mu e^B .                               \tag{3}
$$
The second inequality follows by Jensen with the density divided out.

All active Gibbs conditionals of [CC247 §§2–3](critic247.md) and [CC249 §§2–5](crit249.md) are unchanged under $\bar\rho$, since the tilts are outside their finite sets, also for supports starting at zero. In their neighborhoods the exponential tails needed up to $x=C_1\log\beta$ hold uniformly for every fixed $C_1$. Indeed for a face $p$ there take $B=(x/4)\sum_j 1_{H_{p+j}>x}$. The product expansion and [ST227 (2)](tilt227.md) give
$$
       \bar\rho(H_p>x)\le (4/x)(C e^{-x/4}+H/J),\qquad x\ge1.
$$
Apply ST227 on a sufficiently long ordinary time circle and take stationary time at fixed array. Since $0\le H_p\le2\beta$ and $H/J$ is exponentially small in $\beta$, this also gives all fixed moments. The displacements in CC249's rank argument need tails only at $C\log(2/t)$ for $t\ge\beta^{-1/4}$.

## 3. Every tuning

For a row write $U=\sum_x z_{ix}(F_x-c_\beta)$ with the indicated mean approximation of CC249a §2. Take $t=\beta^{-d}$. For $L=\|z_i\|_1$, the signed labeled reflection bound of [OR247 (2)](orbit247.md) and CC249a (3) with stationary ends gives the following per-cell log costs at labels $y$ after centering,
$$
 (9/4+C/\beta+C|y|) y^2 + C\log^C(2\beta)\beta^{-a}|y|\quad (|y|\le1/4),
 \qquad C\beta |y|\quad (|y|>1/4).
$$
The second uses only the bounded action. Apply reflections on a circle large enough for every label then take the stationary limit. Cells can share boundary faces, counting each share.

On the $J$ translates use edge weights $w_{jk}=\sum_x |z_{i,x-j}z_{i,x-k}|$ for distinct shifts. The weighted degree is at most $L^2$ by summing shifts at fixed spatial position. Among colorings in $K=\lceil\beta^{10}\rceil$ colors minimize total weight of monochromatic edges. Each vertex then has same-color degree at most $L^2/K$, by testing a single recoloring against the average.

For any subset $I$ in a color and any signs put $a_j=\pm t z_{i,x-j}$ at cell $x$, $y=\sum_{j\in I}a_j$, $S=\sum |a_j|$ and $R=S^2-\sum a_j^2$. Its log cost is at most
$$
 (9/4+C/\beta+Ct)\sum a_j^2+C\log^C(2\beta)\beta^{-a} S+C\beta R .
$$
Indeed if $S\le1/4$, use $S^3\le\sum |a_j|^3+3SR$ by expanding triples and $|a_j|\le t$. If $S>1/4$ then $R\ge S(S-t)\ge S^2/2$ for large $\beta$, absorbing the whole cost. Since $\sum_x R\le t^2|I|L^2/K$, this proves
$$
 E_\mu\exp(\sum_{j\in I}\pm t U_j)\le e^{|I| A},\qquad
 A=(9/4+C/\beta+Ct)t^2+C\log^C(2\beta)\beta^{-a}tL .
$$

Put $\eta=\beta^{-10}$. For a whole color $I$ use (3) with
$$
      B=\sum_{j\in I}\log\big(1+\eta(\cosh(t U_j)-1)\big).
$$
Expanding by subsets with independent fair signs gives $\log E_\mu e^B\le |I|\eta(e^A-1)$. Pointwise $B\ge (1-O(\beta^{-4}))\eta t^2\sum_{j\in I} U_j^2/2$ by $\cosh u\ge1+u^2/2$, $\log(1+y)\ge y-y^2/2$ for $y\ge0$ and $|U_j|\le C\beta L$. Apply the log inequality to $y=\eta t^2 U_j^2/2$. A direct lower quadratic bound for $\log\cosh$ would fail in the tails. Summing colors costs $O(KH/(J\eta t^2))$ after division, exponentially small. Since $\delta/2\ge2d$ this yields
$$
        E_{\bar\rho} U^2\le 9/2+C\log^C(2\beta)\beta^{-d}.          \tag{4}
$$

## 4. Good couplings with overlapping cells

Take $c_\beta=-\beta p'(\beta)$ and $\phi(y)=p((1-y)\beta)-p(\beta)-c_\beta y$ for $|y|\le1/4$ with the per-site pressure of CC249a §4. At its good couplings
$$
   \phi(y)\le (9/4+C\beta^{-d}+C|y|)y^2\quad(|y|\le1/4),\qquad
   \phi(y)\le C\beta y^2\quad(\text{all }y).
$$
For $|y|>1/4$ simply define $\phi(y)=C\beta |y|$ as an upper bound in the labeled reflection argument by $|F_x-c_\beta|\le C\beta$. This avoids any pressure extension. Only the original positive-coupling law is reflected.

Use independent standard normals $G_j$, $u=1/(\beta\sqrt D)$ and set $b_x=(z_{i,x-j})_j$ with $x$ now a spacetime cell and $j$ a temporal shift. Omit zero rows, put $r_x=|b_x|^2\le1$ and $v_x=b_x/\sqrt{r_x}$. Then $\sum r_x=J$ and $\sum b_x b_x^t\le DI$ by temporal Parseval for convolution. Gaussian linearization and labeled cell reflection give
$$
  E_\mu e^{(u^2/2)\sum_j U_j^2}
   \le E_G e^{\sum_x\phi(u b_x\cdot G)}
   \le \prod_x\left(E_g e^{(D/r_x)\phi(u\sqrt{r_x}g)}\right)^{r_x/D}, \tag{5}
$$
where $g$ in this display is a standard normal. The last step is Gaussian Brascamp–Lieb. Indeed for positive bounded smooth factors $L_x$ bounded below with bounded derivatives, replace each in $E\prod L_x(v_x\cdot G)^{a_x}$ by its one-dimensional Ornstein–Uhlenbeck average at time $t$, $a_x=r_x/D$. Differentiating and integrating by parts gives the expectation of that product times
$\sum a_x l_x^2-|\sum a_x l_x v_x|^2\ge0$, with $l_x$ the scalar log derivatives of the averaged factors. This follows from $\sum a_x v_xv_x^t\le I$. Let $t\to\infty$, then approximate truncated positive factors and remove truncation.

Uniformly in $r_x$, the log of each parenthesis in (5) is at most
$$
                    \beta^{-2}(9/4+C\beta^{-d}).
$$
On $|g|\le\beta/4$ use the small-label bound. The exponent is at most $\beta^{-2}(9/4+C\beta^{-d}+C|g|/\beta)g^2$ and its exponential remainder beyond first order integrates to $O(\beta^{-4})$. On the complement use $C g^2/\beta$ in the exponent, giving an exponentially small tail. Apply (3) to the logarithm of the left integrand in (5). This proves (4) with extra cost $2\beta^2 D H/J=O(\beta^3 m^{-\epsilon/2})$. The spatial-first version takes that limit at fixed arrays and cutoff before using the good pressure bound. In (5) first pass the labeled inequalities for fixed Gaussian values and then integrate. The crude linear bound $C\beta\sum_x|u b_x\cdot G|$ in the exponent gives integrable domination at each fixed cutoff.

## 5. Rare units

For the full vector $U$, (4) gives exactly the trace residual of CC249a (4). Indeed the infinite Gaussian comparison has centered scalar cell density $9/2+O(|p|^2)$ by CC247 §5 and the squared gradient controls the error row by row. The effective face rows have Gram between $(6-C k\beta^{-d})I$ and $6I$ by CC249a §3. Under $\bar\rho$, (3) and the one-face tails above give all the local inputs of that section. The shift in time of the tilt leaves every compact-curl integration and rank patch in the unchanged Gibbs region. Hence [CC248 (4)–(5)](crit248.md) and [CC249 (1), (8), §6](crit249.md) give total variation $o(1)$ between the law of $U$ and the common centered Gaussian-curl quadratic reference. Specifically, with smoothing width $\tau=\beta^{-b}$ the smooth comparison costs at most
$$
 C\log^C(2\beta)(\tau^{-1}\sqrt k\beta^{-d/2}+\tau^{-2} k\beta^{-1/10}).
$$
Choose $2\gamma/3<b<(d-\gamma)/2$, and singular cutoff exponent just above $\gamma/3$ in CC249 (8). This applies separately to each of the three $f$. Transfer to $\rho$ by the time motion bound in §2.

Write $v=E[h(X_0)\mid U]$, $r=E[h(X_0)^2\mid U]$ in $\mu$. The two nonconstant tilts have densities $(1\pm 2v+r)/(1+\|h\|^2)$ relative to the original $U$ law. Thus $E|v|+E|r-\|h\|^2|=o(1)$. Where $r\le4$, $v^2\le2|v|$, and elsewhere $v^2\le r\le2|r-\|h\|^2|$. Consequently
$$
        \|P^w Vg\|^2=E[h(X_0)g]=E[vg]=o(1).
$$
The real proof applies to complex readings by splitting. The squared band norm is at most $e^{2qw/m}$ times this return, proving (1). Conversely a wait $\lfloor bm\rfloor$, $b>0$, costs at most $e^{-2q\lfloor bm\rfloor/m}$ in squared norm above the band. Take $q\to\infty$ last. In the spatial-first case pass returns by local convergence on continuous readings at each fixed cutoff, then by raw density and contraction as in CC249a §4. Spectral endpoints need never be exchanged with a limit.

## 6. Scope and checks

For (5) compare Wei-Kuo Chen, Nikos Dafnis and Grigoris Paouris, [Improved Hölder and reverse Hölder inequalities for correlated Gaussian random vectors](https://arxiv.org/pdf/1306.2410#page=12), Theorem 3(i) and (3.3). The condition is the operator inequality above, including linearly dependent directions. The entropy step is the elementary Gibbs variational bound as in [RA242](rare242.md). Main and open-PR searches for “Wilson entropy rare spacetime” and “Wilson scalar tilted action” returned no matching material. [Finite checks](crit250.py) include overlap, entropy, rare tails and a hidden factor. Same-family working proof, no independent or formal verification.

The entropy cost in (5) cannot simply omit $D$. For a flat temporal sum of length $l$ in independent standard white noise, translates have covariance $(1-|j|/l)_+$. A block of $J\le l/2$ shifts has top covariance eigenvalue at least $J/2$ and its squared Gaussian exponential moment diverges for $u^2\ge 2/J$. A single temporal average over the physical slab can therefore defeat this step. The extra time width in (1) concerns sparse support or controlled translation overlap. For a flat temporal row the overlap $D=l$ remains unchanged even after the boundary improvement. Unrestricted extensive arrays at exceptional tunings, arbitrary normalization after a wait, an interacting match, simple unselected vacuum and a positive physical edge remain open. As in CC249 §6 an independent sign with eigenvalue $e^{-r/m}$ is invisible to every observed law here. Taking $r=1$, $r=0$, or countably many independent $r_j=1/j$ permits respectively a gapped factor, another invariant or a simple-vacuum gapless factor by the finite-sign product basis. These are controls on inference outside Wilson theory.

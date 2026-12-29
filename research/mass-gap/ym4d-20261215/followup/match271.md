# FZ271. A sparse conditional pressure and the nearby complex zeros of the Wilson integral

29 December 2026 UTC. Same-family working argument starting at 45d85b38. Uses [FS270 §§1,4](probe270.md)'s normalization, tiling and [UT34H (10)](tensor34-high.md)'s even-period mean estimate on its inputs as in [SD244 §§4–5](scalar244.md). [Exact finite controls](match271.py). No independent verification, phase selection or empirical input.

## 1. The two tests

Use four-dimensional isotropic pure Wilson SU(2), probability Haar, $H_p=\beta(1-\operatorname{Tr}U_p/2)$ once per positive face. Take $m\to\infty$, $\beta\asymp\log m$, in particular the [UV235 §1](outside235.md) sequence itself. Put
$$
 n=\lfloor m\rfloor,\quad s=8\lceil n^5/8\rceil,\quad V=s^4,\quad
 u=n^{-2},\quad k=\lfloor\beta^{1/200}\rfloor,\quad R=1/\beta,\quad c=9/2.
$$
In this note $V$ counts **four-dimensional** sites. On the ordinary periodic side $s$ let $A=\sum_p H_p$ and use expectation under the original normalized law at $\beta$. The generating function $E e^{zA}$ is the raw partition at $\beta(1-z)$ divided by the original one. No separate Perron factor is removed. The unselected infinite law for consequences of FS270 is still stationary time with both spatial halves, integrated temporal links and each cylinder's own Perron divisor, then a spatial limit through sides divisible by eight at each cutoff.

There is a **deterministic** record $\mathcal B$ of at most $C V/k$ grid and leftover links. Write $B=E[A\mid\mathcal B]$. For all real $|x|\le 2R$,
$$
 \log E e^{x A}=\log E e^{x B}+(c/2+O(k^{-1}))V x^2 .               \tag{1}
$$
For $|x|,|y|\le 2R$ the same Wilson integral satisfies
$$
       |E e^{(x+iy)A}|\le E e^{x A}\exp[-(c/2-O(k^{-1}))V y^2].    \tag{2}
$$
These two estimates need no pressure expansion. In particular the physical test [FS270 (1)](probe270.md) has the form
$$
 C_n(1)-c=\frac{\log(Ee^{u B}Ee^{-u B})}{V u^2}+O(k^{-1}).         \tag{3}
$$
The leading term on the right is nonnegative. This separates the extensive pressure cost itself, including rare readings not priced by a total variation approximation. Equivalently (9) below tests the two outer ordinary Wilson laws on the same deterministic grid.

Use the mean estimate for the following additional conclusion. For either $D=A$ or $D=B$, let $\mathcal Z_D$ count the complex zeros with multiplicity of $E e^{zD}$. In the first case they are the Fisher zeros of the actual partition in the relative coupling coordinate. Uniformly in $0<t\le R$,
$$
 \#\{\zeta\in\mathcal Z_D:|\zeta|\le t\}
      \le C V(t^2/k+\epsilon t),\qquad
 \epsilon=C\log^C(2\beta)\beta^{-21/20}.
                                                                         \tag{4}
$$
Choose any $r\in[R/2,R]$ avoiding the moduli of the zeros. Then
$$
 \boxed{\displaystyle C_n(1)-c=
    \frac{1}{Vu^2}\sum_{\zeta\in\mathcal Z_D,\ |\zeta|<r}
                  \log|1-u^2/\zeta^2| + O(k^{-1}) .}                   \tag{5}
$$
In particular no exclusion of individual zeros is required. A sufficient test for the FS270 upper is $o(Vu^2)$ for the sum of just the positive terms, for **either** integral. The sign matters for necessity. A zero contributes positively exactly when $2\operatorname{Re}(\zeta^2)<u^2$.

## 2. Conditioning and a uniform cell calculation

Fit $\lfloor(s-1)/k\rfloor^4$ closed cells of side $k$ in lattice spacings, starting at zero. Retain all links outside and all links tangent to cell boundaries. An active link in a cell has its three transverse coordinates strictly interior. Every face incident to one of these links lies in that cell, with all its active links there. Remaining faces are fixed by the record. Call a boundary good if it admits **some** filling with $H_p\le k^6$ on every closed-cell face, including tangential faces. This condition is closed by compactness and gauge invariant. Given $\mathcal B$, all cell interiors are independent, including the bad ones, with the ordinary conditional law for the sum $H$ of their incident faces, counted once. The count of $4k(k-1)^3$ active links per cell and $k/s=O(k^{-1})$ give the stated record size.

Let $N_b$ be the number of bad cells and $P_x$ the ordinary Wilson law tilted by $e^{xA}$ for $|x|\le 2/\beta$. Uniformly in that interval,
$$
 E_x N_b\le V e^{-b_0 k^6},\qquad
 \log E_x e^{vN_b}\le V(e^v-1)e^{-b_0 k^6}\quad(v\ge0)
$$
for some $b_0>0$. Here is a direct version of the reflection argument of [ST227 §1](tilt227.md). Mark a unit four-cube if some closed face on it costs more than $k^6$. Every bad cell contains at least one marked unit cube and their sets of unit cubes are disjoint. The event that all $V$ cubes are marked forces $A\ge k^6 V/4$ because a face belongs to four unit cubes. Its probability is at most $e^{-b_0 k^6 V}$, since the raw normalizer at $\beta(1-x)$ is at least $e^{-C V\log\beta}$ by restricting every link to angle $\le\beta^{-1/2}$, with Haar mass $\ge c_1\beta^{-3/2}$ per link.

For any set of unit cubes the probability of marking them all is at most $e^{-b_0 k^6}$ to the size of the set. Indeed maximize this probability times $e^{b_0 k^6}$ to that size, minimizing nearest-neighbor disagreements among maximizers. Cut between a disagreeing pair and on the opposite plane. Given the links in the planes, the two open halves are independent mirror laws. Marks use only links in their closed half. Reflected Cauchy bounds the score by the geometric mean for the two reflected doubles, since the sizes average to the original size. Both doubles must maximize, and their mean number of disagreements decreases because those on the cuts are lost. Thus a constant pattern maximizes, with score at most one. Expand the product of factors $1+(e^v-1)\mathbf1_{\rm marked}$ and apply the set bound to obtain the assertions.

For a good cell use any $\lambda\in[1-2/\beta,1+2/\beta]$ in the weight $e^{-\lambda H}$. We claim, uniformly in the good boundary,
$$
 \operatorname{Var}_\lambda H=\frac{d_k}{2\lambda^2}+O(k^{-30}),
 \qquad E_\lambda |H-E_\lambda H|^3\le C k^{48},
 \qquad d_k=3(3k+1)(k-1)^3.                                         \tag{6}
$$
Here $H$ always uses the original $\beta$. We give the details since a weak convergence for a fixed cell without boundary control would not justify (1) or (2).

Use the bi-invariant angle distance on the unit quaternions. A plaquette of cost at most $h$ has angle at most $C\sqrt{h/\beta}$ by the cosine inequality. Use an admissible filling only to choose a frame. The tree of paths from the lower corner following coordinates in order puts every link within $C k^5/\sqrt\beta$ of identity. Indeed appending one step to a path and commuting it to its assigned place takes at most $4k$ unit squares, with the looser bound $Ck^2$ sufficient. Each exchange costs at most the plaquette angle by invariance of the metric. Keep the resulting frames on the boundary. No measurable choice is needed for this pointwise estimate.

In the actual integral set all vertical links from heights $0,\ldots,k-2$ on strictly interior spatial columns to identity, fixing the gauge at each interior vertex in upward order. The boundary stays fixed. For fixed values of those tree links, the required vertex transformations left and right translate each other free link, preserving product Haar. The tree links therefore integrate out with mass one. There remain $4k(k-1)^3-(k-1)^4=(3k+1)(k-1)^3$ independent link variables before weighting. In exponential coordinates write each as $\exp(a/\sqrt\beta)$ with $a\in\mathbb R^3$ in unit quaternion convention. Use the same coordinates for the fixed boundary links, of size $\le C k^5$, and zero for the tree links. The quadratic action is
$$
             Q(a)=\tfrac12\sum_{p\ {\rm incident}} |(da)_p|^2 ,
$$
where $d$ is the oriented linear curl, including the fixed links.

If $H\le k^{16}$, every free coordinate has size $\le C k^{10}$. To see this, compare a horizontal link at successive heights up to $k-1$ using the vertical square. The two intervening vertical links are tree links or fixed boundary links. The accumulated angle multiplied by $\sqrt\beta$ is bounded by $C k^5+Ck(k^8+k^5)\le C k^9$. A horizontal link already fixed on the boundary needs no comparison. For a last vertical link between heights $k-1$ and $k$, walk at most $k$ spatial steps to the side. The vertical squares there compare successive vertical links at scaled cost $C(k^8+k^9+k^5)$ each, ending at a fixed link. This proves the bound. The identical additive argument gives it for $Q\le k^{16}$. With homogeneous fixed data and zero curl the same comparisons give identically zero coordinates, proving full column rank.

On the common region $\max |a|\le k^{11}$, Taylor expansion of a four-link quaternion product gives
$$
 |H-Q|\le C k^{4+33}/\sqrt\beta\le C k^{-63}.
$$
Indeed the real part has quadratic decrease $\tfrac12|\sum \pm a|^2/\beta$, with third derivatives bounded in the fixed chart. The log Haar density after removal of its constant factor is bounded in absolute value by $Ck^{4+22}/\beta$, using $(\sin t/t)^2$. There is no accumulated error depending on the full torus volume in this one-cell comparison.

For the actual normalized integral the complement has negligible moments of $H$ through order three. The normalizer is at least $\exp[-C(k^{14}+k^4\log\beta)]$ by restricting all free scaled angles to size one. On the complement one has $H>k^{16}$, which pays the remaining cost even with the moment. For the normalized Gaussian integral, $Q$ has the law of its minimum plus $\chi^2_{d_k}/(2\lambda)$ by orthogonal projection onto the curl columns. The minimum is at most $C k^{14}$ by evaluation at zero, so the same moment tails follow by an exponential moment of the chi-square variable. On the common region $Q,H\le C k^{26}$, but their first three Gaussian moments are only $O(k^{14j})$ at order $j$. Comparing normalized restrictions with the preceding uniform log density error and $|H-Q|$ gives errors $O(k^{14j-63})$ in moments $j=1,2,3$ after restoring tails. Squaring the first mean incurs $O(k^{28-63})$. This proves (6).

## 3. Multiplication before pressure subtraction

Write $D_x=\log E[e^{xA}\mid\mathcal B]-xB$. In each good cell integrate the variance in (6) twice from zero in the tilt. The centered conditional log transform is
$x^2\{d_k/4+O(k^{-30}+k^4/\beta)\}$. On any bad cell it lies between zero and $C x^2\beta^2 k^8$ by the same integration, using only $0\le H\le C\beta k^4$. Summing and using $\lfloor(s-1)/k\rfloor^4 d_k/(2V)=c+O(1/k)$ gives
$$
 x^2[(c/2-C/k)V-C k^4 N_b]\le D_x\le
 x^2[(c/2+C/k)V+C\beta^2 k^8 N_b].
$$
To evaluate the upper error under the original family of Wilson laws, invert the exponential ratio and use
$$
                 \frac{E e^{xB}}{E e^{xA}}=E_x e^{-D_x}.
$$
The log on the right is at least $-E_x D_x\ge -(c/2+C'/k)Vx^2$ by the first moment of $N_b$ under this **actual Wilson tilt**. For its upper use the exponential estimate on $N_b$ at $v=Cx^2 k^4=o(1)$. This gives (1) even for arbitrarily small $x$, since every error carries $x^2$.

For (2) take the $A$ tilt by $x$, then condition. For one good cell, with $H'$ an independent copy at $\lambda=1-x$,
$$
 |E_\lambda e^{iyH}|^2=E_\lambda\cos(y(H-H'))
 \le 1-y^2\operatorname{Var}_\lambda H+C|y|^3 k^{48}.
$$
Use the upper bound one in every bad cell. Since $|y|\le 2/\beta$, the product of the absolute values is at most
$\exp[-(c/2-O(k^{-1}))Vy^2+C y^2 k^4 N_b]$. Average in $P_x$ with the same exponential estimate at $v=C y^2 k^4$ to obtain (2). Finally [FS270 §4](probe270.md) bounds the error of replacing the infinite symmetric difference at $u$ by the raw periodic one by $96\beta/(s u^2)=O(\beta/n)=o(k^{-1})$. Apply (1) with both signs to obtain (3).

## 4. The zeros and the analytic remainder

Write $d$ for the common mean coefficient of UT34H (10). Under the real tilt $x$ the expected $A/V$ equals
$$
 \frac{c}{1-x}+\frac{d/\beta}{(1-x)^2}+O(\epsilon)
 \qquad (|x|\le2R)
$$
by that estimate at $\beta(1-x)$, since $s$ satisfies its period margins throughout. Integration gives
$$
 V^{-1}\log E e^{x(A-EA)}=c x^2/2+O(x^2/\beta+\epsilon |x|).
$$
For $D=A$ let $f_D(z)=E e^{z(A-EA)}e^{-cVz^2/2}$, and for $D=B$ let $f_D(z)=E e^{z(B-EB)}$. Both are entire, equal one at zero, and have the announced zeros. Write $z=x+iy$. In the first case use (2) to cancel the entire leading real part $cV(x^2-y^2)/2$. In the second use (1), $EB=EA$, and the triangle inequality. In both cases
$$
 \log |f_D(z)|\le C V (|z|^2/k+\epsilon |z|),\qquad |z|\le 2R.       \tag{7}
$$

For clarity, remove each zero $\zeta$ inside a circle of radius $a$ by dividing $f_D$ by
$$
              b_\zeta(z)=\frac{a(z-\zeta)}{a^2-\bar\zeta z}.
$$
Its boundary modulus is one. The logarithm of the resulting modulus is harmonic on the disk with central value $\sum_{|\zeta|<a}\log(a/|\zeta|)$. By the mean value property this is bounded by the right side of (7) at $a$. Taking $a\in[3t/2,2t]$ avoiding zero moduli proves (4).

Now take $a=r$ as in (5) and denote the harmonic function by $h$. On this circle the bound is $M=C V r^2/k$ since $\epsilon\le C R/k$. Its average $h(0)$ is nonnegative, so its mean absolute value is at most $2M$. Expanding the Poisson kernel $1+2\sum_{j\ge1}(u/r)^j\cos(j\theta)$ at the two opposite real arguments cancels the odd terms. Hence
$$
 |h(u)+h(-u)-2h(0)|\le C M u^2/r^2 .
$$
The second difference of each removed log factor is
$$
 \log|1-u^2/\zeta^2|-\log|1-u^2\bar\zeta^2/r^4|.
$$
The latter log is bounded in absolute value by $C u^2/r^2$, and (4) pays the count. Division by $V u^2$ and the finite-volume comparison of §3 give (5) for both choices. There are no real zeros since the weight is positive. The sign criterion follows by squaring the modulus.

For an unsigned test write $N_+(t)$ for the count within radius $t$ satisfying the sign criterion, including multiplicity. By $\log|1-u^2/\zeta^2|\le\log(1+u^2/|\zeta|^2)$ and integration by parts, the upper in (5) is at most
$$
 O(k^{-1})+\frac{2}{V}\int_0^r
                    \frac{N_+(t)}{t(t^2+u^2)}\,dt .                 \tag{8}
$$
The endpoint at $r$ costs $O(k^{-1})$ by (4). Integrating (4) from $t_0=\beta^{-1-1/40}$ to $r$ costs $O(\log\beta/k+\epsilon/t_0)=o(1)$. Thus a positive pressure excess requires a positive integrated count strictly **inside** this smaller window. Below it the unconditional term $\epsilon t$ in (4) would cost order $\epsilon/u$ if integrated all the way down. That is the first missing upper.

## 5. The two outer laws on just the grid

Let $P_\pm^\mathcal B$ be the restrictions of $P_{\pm u}$ to the retained links. For two probabilities use $\operatorname{Aff}(P,Q)=\int\sqrt{dP\,dQ}$ with any common dominating measure. Then (3) takes the equivalent form
$$
  C_n(1)-c=\frac{-2\log\operatorname{Aff}(P_+^\mathcal B,P_-^\mathcal B)}
                      {V u^2}+O(k^{-1}).                             \tag{9}
$$
Indeed relative to the original grid law their densities are $\exp(\pm u B+D_{\pm u})/E e^{\pm u A}$. Thus the quotient of the grid affinity by the full affinity is $E\exp((D_u+D_{-u})/2)$. Its log is $(c/2+O(k^{-1}))Vu^2$ by §3's lower with Jensen, and its upper with the count estimate at $v=C u^2\beta^2 k^8=o(1)$. This last exponential count is taken under the original law $P_0$ at the physical value of $u$. Here and above $k^{200}\le\beta<(k+1)^{200}$, so polynomial losses are absorbed by $e^{-b_0k^6}$ without any assumption that $V e^{-b_0k^6}$ tends to zero. Applying FS270 §4 gives (9). Even an affinity tending to zero may pass if its negative log is $o(Vu^2)$.

## 6. A test against dilution over many scales

Here is an adverse comparison of genuine finite Laplace transforms outside Wilson theory. Even $N(t)=o(Vt^2)$ uniformly in the entire window and absence of zeros in every fixed multiple of $u$ do not imply the desired upper. Let $J=\lfloor\log_2 n\rfloor$, $j_0=\lceil J/4\rceil$, $j_1=\lfloor J/2\rfloor$, $q=j_1-j_0+1$, $a_j=2^j$, $M_j=\lfloor V/(q a_j^2)\rfloor$. Let $Y$ take values $3,15/2$ with probabilities $2/3,1/3$. Use mutually independent copies $Y_i$ and independent fair signs $\xi_{jl}$. Put
$$
 A_*=\sum_{i=1}^V(Y_i+d/\beta)+\sum_{j=j_0}^{j_1}a_j
                                      \sum_{l=1}^{M_j}\xi_{jl}.
$$
The sign record has $\le C V/(q 2^{2j_0})$ entries. It determines the conditional mean $B_*$ up to the deterministic first mean. This is a bounded positive total for large $\beta$ since the absolute sign contribution per site is $\le C/(q 2^{j_0})$. The first law has mean and variance $c$. Its analytic local log transform gives (1)–(2) with $O(1/\beta)$ in place of $O(k^{-1})$ on the stated window. For (2), expand the real part in $y$ at each real $x$, using variance $c+O(1/\beta)$ and the bounded third derivative, and use the triangle inequality for the signs. The tilted mean per site in §4 holds on that entire window with $O(\beta^{-2}+1/(q2^{j_0}))$ error by Taylor expansion. These claims concern this local tilt family only.

The $Y$ factor has no zeros near zero. The others are $\cosh(a_j z)^{M_j}$, with zeros $i\pi(l+1/2)/a_j$ for integers $l$. Thus the first zero is at distance $\gg u$. For fixed $t$ only $a_j t\ge\pi/2$ contribute and each such factor has at most $C M_j a_j t$ zeros in the disk. Summing the geometric series gives $N(t)\le C V t^2/q$ uniformly, also for the conditional mean. Yet
$$
 \frac{2}{V u^2}\sum_j M_j\log\cosh(a_j u)
     =\frac{1}{V}\sum_j M_j a_j^2+o(1)\ \longrightarrow\ 1 .
$$
Indeed the rounding loss is at most $\sum_j a_j^2/V=o(1)$ and $\max_j(a_j u)^2=o(1)$. The accumulated excess survives even though each fixed-ratio annulus is dilute. This comparison challenges the inference from these estimates. It supplies no local gauge realization.

**Source and scope.** Main file and open PR searches for Wilson pressure Fisher zeros, Wilson pressure affine increment, Wilson rare observables hypercontractivity and Wilson entropy susceptibility cutoff returned no matches. Targeted literature searches covered Wilson weak-coupling specific heat and Fisher zeros, and quantitative normal approximation from generating function zeros. Marcus Michelen and Julian Sahasrabudhe, [Central limit theorems and the geometry of polynomials, §12, (75)–(77), Theorem 12.2 and proof, pp. 37–38](https://arxiv.org/pdf/1908.09020#page=37), study a real variable with a generating function finite at every positive real point, a zero-free sector and endpoint growth control of its log modulus. Their proof shrinks the sector, removes the ends by (77), and uses angular monotonicity and Corollary 9.3 for a standardized distribution bound. No such sector or variance upper is supplied here. We work directly in the additive tilt coordinate, retaining the zeros and bounding the harmonic remainder by (7). No external limit theorem is used.

**Decision.** Test the integrated positive count in (8) below $t_0$ on the actual Wilson coupling, or the affinity of the ordinary Wilson grid marginals in (9) before taking a thermodynamic limit. A vanishing signed sum in (5) suffices even if (8) fails. On the additional FS270 and [RS269 §§1–3](rare269.md) inputs, success gives their uniform static loss for all centered raw second-norm units of fixed-rank physical-box readings, including rare indicators, on the unselected law and the stated reweightings. For bounded centered readings it also removes the reflected return after a fixed positive physical buffer. These conclusions do not cover division by an arbitrarily small surviving norm, growing rank or all slow directions. For instance adjoining an independent stationary fair sign with one-step ratio $1$ leaves the measured laws fixed and gives an extra vacuum. With ratios $e^{-1/(jm)}$, $j=1,2,\ldots$, independent signs have a simple vacuum on the finite-product completion and positive energies $1/j$ accumulating at zero, while one sign alone at $j=1$ gives edge one. These are controls on the observable implication only. The actual upper in FS270 (1), total interacting matching, simple vacuum on that full space and a positive physical edge remain open.

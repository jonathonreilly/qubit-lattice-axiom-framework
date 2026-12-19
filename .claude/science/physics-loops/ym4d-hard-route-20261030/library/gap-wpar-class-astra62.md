# Repo search

FINISH row 1959. Research note at `5ceb02b57`, 2026-11-30. Author's hand proofs, pending independent review. This note grants no status.

**CITED.** The lead searched main and PRs 10114, 10133, 10134 and 10141. I checked the closest sources in the November 8 digest. PR 10141's `research/ym4d/library/fp1.md` lines 142–165 compare flat fibre energies. PR 10114's `LFPRICE.md` lines 202–237 charge bare plaquettes and leave a normalized integral open. The target-specific prior note is absent. The open registry has no W-par entry. [Lead's search record](prior/repo-search-2026-11-08.md)

I searched the YM sources on the same five refs (`8b11ae2bb95e`, `f76f6c649cff`, `89faef229ff6`, `1e70c7211a2c`, `a2f6a430e251` respectively) for W-par, classical block actions, range growth and alias poles. PR 10114's `PROOF.md` lines 7934–7947 and `REVIEW_S22.md` lines 345–354 propose bounded polymers of unrestricted length. The same files occur on PR 10133. Row 1479 credits P. Hasenfratz and F. Niedermayer for the full classical centre. Row 1906 locates poles of a constrained nine-block inverse. Neither source gives the lower range or variable count below. [Classical block proposal](gap-k2-signed-readout-fable.md) · [Nine-block inverse](gap-weak-ladder-su2-astra62.md)

Rows 1751 and 1924 specify the return. Row 1953 gives the exact side-three block and its *one-plaquette* obstruction. Its check, row 1958, was in parallel and is absent at this pin. Rows 1949 and 1954 concern Gaussian domination. Row 1955 owns the polar-block moment. [Weak return](gap-cont-ct4-fable.md) · [K1 tests](gap-middle-arch-fable.md) · [One-plaquette obstruction](gap-wpar-astra62.md) · [Gaussian-domination check](gap-wpar-fable-check-astra62.md)

## Result for four-dimensional Wilson SU(2)

**PROVED.** For the Wilson-entry version of K1, no class with a fixed temporal range for its leading action and an $o(y)$ per-link remainder can return under the block maps specified in (10). One block suffices. All spatial interactions within that time range are allowed. Equation (5) gives an explicit finite-coupling counterexample. Equation (13) bounds the number of variables in a local Gaussian realization of the tangent. Equation (14) constructs a representation of the full nonlinear marginal with extra links.

The test uses two time layers of an untwisted periodic Wilson box. A mixed difference of the negative log density cancels every interaction that misses either layer. A transverse Fourier mode determines its sign and size. Throughout, $y$ is the coefficient of $1-\operatorname{tr}(U_p)/2$ in the input action.

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, give the fine curl symbol at outline lines 1733–1760. Theorem 2.11 requires the next weight to lie in the tube (19435–19443). Their first-passage argument starts with “Assume the coupling recursion and uniform increment bounds below” (19813–19841). CA-I lines 49495–49511 specify a background inclusion, and 54986–54998 assume Bałaban's stage theorem. Tadeusz Bałaban's papers supply the UV method behind these inputs. The flat curl identity enters the proofs below. [Sussman–Alpoge outline at the source revision](https://raw.githubusercontent.com/ethanwsussman/Yang--Mills-LLM-experiment/31a47c543775/YM4_sketch_500.tex) · [Complete account I](https://raw.githubusercontent.com/ethanwsussman/Yang--Mills-LLM-experiment/31a47c543775/theorem_0_complete_account_raw_I.tex)

## A finite-range leading action

Use the exact side-three block of row 1953, with its pin strength equal to the bare coupling.
Let $D_y(W)$ be its coarse density on an even periodic cube of side $n\ge4$.
Write $N=n^4$. A candidate representation of $-\log D_y$ has a constant,
a sum $H_y$ of arbitrary functions of coarse links, and a remainder $\sum_X R_{X,y}$.
Each $R_{X,y}$ depends only on links in $X$.
Every summand of $H_y$ has temporal diameter at most $R$ in coarse units.
More precisely, the cyclic distance between the base times of any two links in its support is at most $R$.
There is no restriction on its spatial support, its sign, its size or its variation with $y$.
The remainder norm used here is

$$
 r_y=\sup_e\sum_{X\ni e}\|R_{X,y}\|_\infty .
 \tag{1}
$$

This permits large order-$y$ terms of any shape within range $R$. It includes all loops of bounded diameter and their products within one support. A vacuum scalar is free.

### The quadratic interaction between two time layers

**CITED input.** In row 1953, (16) and its verification for the side-three block give, at fixed $n$,

$$
 I(W)=\min_U(S(U)+E(U,W)),\qquad
 \lim_{\epsilon\to0}\frac{2I(\exp(\epsilon T B))}{\epsilon^2}
 =q(B)=\min_a\{\|da\|^2+\|B-Qa\|^2\}.
 \tag{2}
$$

Here $S$ is the sum of the fine Wilson deficits. $T$ is a unit imaginary quaternion.
The map $Q$ sums the tangent links on the straight three-link path with weight $3/4$,
and on each of its six one-link transverse detours with weight $1/24$.
$E$ pins each coarse link to the normalized quaternion mean of these paths by half its squared chord distance.
The normalized soft pin integrates to one against Haar measure. The marginal integrates every fine link.
We use the coarse link reflection of row 1953. [Exact kernel and tangent argument](gap-wpar-astra62.md)

**PROVED.** On coarse direction-2 links take $B_2(j)=(-1)^{j_1}b(j_4)$, with all other components zero.
On this subspace the quadratic form has precision $K(u)=1/C(u)$, where $u=\cos\tau$ and $\tau$ is the time momentum. In counting norm,

$$
 C(u)=\frac{25}{32}+
       \frac{8/3}{9-u}+\frac{175/6}{99-u}+\frac{80/3}{351-u}.
 \tag{3}
$$

Translation symmetry separates the coarse frequencies $(\pi,0,0,\tau)$.
Reflection of coordinate 2 fixes this momentum and changes the sign of component 2 alone. The base-point shift of a reversed 2-link has phase one there.
The fine curl and the block commute with this reflection. Hence the component is a separate scalar summand, and its dual quadratic form is its reciprocal.

For a unit coarse wave the fine aliases are $k=((\pi,0,0,\tau)+2\pi m)/3$, $m\in\{0,1,2\}^4$.
In row 2 of $Q$ the outward and return bonds of each detour cancel because $e^{3ik_2}=1$.
The longitudinal sum $1+e^{ik_2}+e^{2ik_2}$ removes the aliases with $k_2\ne0$ modulo $2\pi$.
At the other aliases the surviving row entry equals

$$
 3\left(\frac34+\frac{\cos k_1+\cos k_3+\cos k_4}{12}\right)
 =3(1-D/24),\qquad D=2(3-\cos k_1-\cos k_3-\cos k_4).
$$

These sources are transverse since $k_2=0$. The fine curl squared on them is $D$.
Maximizing $2\langle J,B\rangle-q(B)$ first over $B-Qa$ gives the unit pin variance.
Maximizing over each fine wave gives its squared source divided by $D$.
The coarse-to-fine unit-wave normalization is $3^{-2}$. Thus

$$
 C=1+\frac19\sum_{m_1,m_3,m_4}\left(\frac1D-\frac1{12}+\frac D{576}\right).
$$

The mean of $D$ over the 27 terms is six, by the sum of the three cube roots of unity.
Put $c=3-\cos k_1-\cos k_3$ and $P(c)=4c^3-3c$.
The values of $c$ are $3/2,3,9/2$ with multiplicities $2,5,2$.
Indeed the first cosine is $1/2,-1,1/2$ and the third is $1,-1/2,-1/2$.
The three fourth-direction cosines are the roots, with multiplicity, of $P(v)-u$.
Logarithmic differentiation of that polynomial gives
$\sum_{m_4}1/D=P'(c)/(2(P(c)-u))$. This gives (3), including the constant term.

Let $K^{(n)}_t=n^{-1}\sum_{j=0}^{n-1}K(\cos(2\pi j/n))e^{2\pi ijt/n}$.
For $1\le t\le n/2$ one has

$$
                         -K^{(n)}_t>\frac{30^{-t}}{60}.
 \tag{4}
$$

In fact $C'(u)>0$ between its poles. There is one zero in each of $(9,99),(99,351),(351,\infty)$ by the one-sided limits and $C(\infty)=25/32$.
The numerator of $C$ has degree three, so these are all its zeros.
At the first zero $r$ one has $10<r<15$. To see the signs in (3), at 10 the constant is below one and the last two fractions are each below $1/2$, while the first fraction is $-8/3$.
At 15 the constant exceeds $1/2$ and the first fraction is $-4/9$.
For $10<r<15$, $C'(r)<8/3+1/2+1/2<4$, using $99-r>84$ and $351-r>336$.
Partial fractions give $K(u)=32/25-\sum_i [C'(r_i)(r_i-u)]^{-1}$ over the three zeros.
For $v>1$ set $h=v-\sqrt{v^2-1}=1/(v+\sqrt{v^2-1})$.
Summing the two geometric series in positive and negative powers gives

$$
 \frac1{v-\cos\tau}=\frac1{\sqrt{v^2-1}}
               \sum_{j\in\mathbb Z}h^{|j|}e^{ij\tau}.
$$

Sampling at the $n$ frequencies sums the coefficients in each residue class modulo $n$.
For $t\ne0$ all contributions to $K^{(n)}_t$ have the same negative sign.
Keep just the term at distance $t$ from the first zero. Its residue exceeds $1/4$,
$\sqrt{r^2-1}<15$ and $h>1/30$. This proves (4).

### A bound for the nonlinear marginal at finite coupling

**PROVED.** Fix integers $1\le t\le n/2$ and $R<t$. For the side-three Wilson marginal, every representation above satisfies

$$
 \boxed{\quad
 r_y\ \ge\ 2^{-149-15t}n^{-14}y
 \quad\text{if}\quad y\ge 2^{326+30t}n^{30}.
 \quad} \tag{5}
$$

The leading action can depend on the box, the coupling and the position.
Its summands need not have derivatives. The estimate applies also to a sum of remainders whose norm in (1) is finite.

Let $B^h_2(j)=(-1)^{j_1}{\bf1}_{j_4=h}$. Set its other components to zero.
Use the four fields $B=0,B^0,B^t,B^0+B^t$ and write $W_B=\exp(\epsilon T B)$ link by link.
Write $\Delta F=F(W_{B^0+B^t})-F(W_{B^0})-F(W_{B^t})+F(I)$.
Every term in $H_y$ misses one of the two layers. Thus $\Delta H_y=0$ exactly at every amplitude.
Only terms of the remainder touching both sets of changed links can contribute. A single layer has $n^3$ such links, so

$$
 |\Delta(-\log D_y)|\le4n^3 r_y. \tag{6}
$$

This also holds with $r_y$ replaced by the maximum over links of the first layer of the sum in (1) **restricted to terms touching the other layer**.

Here are bounds for using (2) at a specified amplitude on a growing box.
Use the tree gauge of row 1953, fixing only gauges inside each cell and fixing its centre frame.
Write $U^0(W)$ for its reference field, equal to $I$ on internal bonds and to the prescribed coarse link on crossing bonds.
The geometric inequality there is

$$
 \sum_{\ell\ \mathrm{off\ tree}}\tfrac12|U_\ell-U^0_\ell(W)|^2
 \le 2^{22}(S+E)(U,W). \tag{7}
$$

It uses paths of length at most nine within one or two adjacent cells. Sorting a path takes at most 36 plaquette interchanges. At most $8\cdot81$ bonds charge the same fine face, and at most 27 crossing bonds charge the same pin. These are volume-independent bounds. [Row 1953, proof following (13)](gap-wpar-astra62.md)

The identity trial costs at most $n^3\epsilon^2$ for each of the four fields. At a nonlinear minimizer, (7) puts each bond within chord distance $2^{11}\sqrt{2n^3}\epsilon$ of its reference. Each reference is within $\epsilon$ of $I$. An angle on the unit sphere is at most twice its chord, by concavity of sine. Thus the logarithms at this minimizer have norm at most $d_1=2^{14}n^2\epsilon$. Use a nonnegative $\epsilon$ with $d_1<1$.

A minimizer of the quadratic least-squares problem exists in finite dimension. Add a gradient whose site potential vanishes at every coarse centre. Choose its other values successively along the tree to set all tree links to zero. This preserves $da$ and $Qa$, since each block path telescopes between centres. Apply (7) to $\exp(vTa)$ and $\exp(vTB)$ in this gauge, divide by $v^2/2$, then let $v$ tend to zero. This gives

$$
 \sum_\ell |a_\ell-a^0_\ell(B)|^2
 \le 2^{22}\big(\|da\|^2+\|B-Qa\|^2\big).
$$

Here $a^0$ is the linear reference. The quadratic minimum is at most $\|B\|^2\le2n^3$.
Consequently $\epsilon a$ has the same bound $d_1$. Exponentiating this trial gives an upper bound for the nonlinear minimum. Its lower bound uses the logarithms of the nonlinear minimizer, now in all three colours. The quadratic minimum for a one-colour $B$ is unchanged on allowing three colours, since the other two give separate nonnegative squares.

For completeness, a product of $m\le5$ exponentials of link logarithms of norm at most $d_1$ differs from one plus their signed sum by at most $m^2d_1^2/2$. Differentiate the product twice on the interval from zero to one. Unitarity bounds its second derivative by $m^2d_1^2$. Both first-order chord lengths on a fine face are at most $4d_1$, so their squared lengths differ by at most $64d_1^3$. For the path mean $A$, $|A-1-Qa|\le25d_1^2/2$, with $a$ now the logarithms at their actual amplitude. Since $Qa$ is imaginary and $|A|\le1$, one has $1-|A|\le1-\operatorname{Re}A\le25d_1^2/2$. Radial normalization therefore gives $|M-1-Qa|\le25d_1^2$. For a pin, its chord and its linear length are bounded by $11d_1$ and $6d_1$. Indeed $|M-1|\le2|A-1|\le10d_1$ and $|\epsilon B|\le d_1$. Their difference as vectors is at most $26d_1^2$ after expanding $W_B$. The squared lengths differ by at most $512d_1^3$. There are $486n^4$ fine faces and $4n^4$ pins. Therefore, on the two trials just described,

$$
 |2I(W_B)-\epsilon^2q(B)|
 \le 2^{16}n^4d_1^3\le 2^{60}n^{10}\epsilon^3. \tag{8}
$$

In the mixed difference the quadratic cross term in $I$ is $n^3\epsilon^2 K^{(n)}_t$. This follows by convolution of the two time deltas in (3), with spatial norm squared $n^3$. Put

$$
 b_t=2^{-5t-6},\qquad \epsilon=2^{-64}n^{-7}b_t .
$$

Then $d_1<1$ and (4) gives $-K^{(n)}_t>b_t$. The error in $\Delta I$ from (8) is at most $2^{61}n^{10}\epsilon^3\le n^3\epsilon^2b_t/8$. The term at $I$ has zero cost.

**CITED finite-volume estimate.** Write $Z(W)=\int e^{-y(S+E)(U,W)}\,dU$ with Haar probability.
For $y\ge1$, row 1953 bounds $-\log Z(W)-yI(W)$ between zero and $2^{12}n^4(1+\log y)$, at every field. The lower bound takes the maximum integrand. The upper bound uses balls of angle $1/y$ about the minimizing off-tree links. The pin normalization cancels in $\Delta$. [Row 1953, argument before (20)](gap-wpar-astra62.md)

There are only two positive coefficients in $\Delta$. The upper error on $\Delta(-\log D_y)$ is at most $2^{13}n^4(1+\log y)$. It is at most $yn^3\epsilon^2b_t/8$ when $y/(1+\log y)\ge2^{16}n/(\epsilon^2 b_t)$. For $y\ge1$, $1+\log y\le2\sqrt y$ by differentiation. Squaring the sufficient bound on $\sqrt y$ gives exactly the threshold in (5). We obtain $-\Delta(-\log D_y)\ge yn^3\epsilon^2 b_t/2$. Equation (6) gives (5).

For example take $t=64$, $n=128$. At $y=2^{2456}$, every leading action of range at most 63 leaves $r_y\ge2^{1249}$. This coupling is below $2^{2800}$. It is an exclusion threshold for this block.

**PROVED consequences.** Suppose the range is $R(y)$ and the remainder budget on all boxes is $O(y^\gamma)$, $0\le\gamma<1$. Then

$$
                   \liminf_{y\to\infty}\frac{R(y)}{\log_2 y}
                   \ \ge\ \frac{1-\gamma}{15}. \tag{9}
$$

To prove this use the unsquared threshold from the proof of (5),
$y/(1+\log y)\ge 2^{162+15t}n^{15}$. Fix $0<a<(1-\gamma)/15$.
Put $t=\lfloor a\log_2 y\rfloor$, $n=2(t+1)$. The threshold holds eventually, since $15a<1$.
If $R(y)<t$, (5)'s lower bound divided by $y^\gamma$ is at least
$2^{-149}y^{1-\gamma-15a}n^{-14}$. This tends to infinity. Let $a$ increase to $(1-\gamma)/15$.

The same proof excludes some actions with infinite range. Suppose their full interaction has a per-link tail, summed over terms of time diameter at least $t$, at most $Ay e^{-\mu t}+o(y)$ uniformly in the box, with fixed $A$ and $\mu>15\log 2$. One may allow the $o(y)$ bound to depend on fixed $t$. Take $n=2(t+1)$, let $y$ grow at fixed $t$, and apply (6) to the two-layer tail. It would give $2^{-149-15t}n^{-14}\le A e^{-\mu t}$ for every $t$. This fails at large $t$. These constants are sufficient for exclusion. Equation (3) gives a sharper decay rate for the quadratic form itself.

**PROVED, sharp range on this polarization.** Let $r_1$ be the first zero of (3), $h_i=r_i-\sqrt{r_i^2-1}$ and $A_i=1/(C'(r_i)\sqrt{r_i^2-1})$. The Fourier coefficient at time $j\ne0$ of $K$ is $-\sum_i A_i h_i^{|j|}$. If $E_R$ is its best uniform error over all time Laurent polynomials of range $R$, then

$$
 A_1 h_1^{R+1}\ \le\ E_R\ \le\
 \frac{2\sum_i A_i}{1-h_1}\,h_1^{R+1}.
$$

The missing Fourier coefficient at $R+1$ bounds the uniform error from below. Truncating the series gives the upper bound since $h_i\le h_1$. Thus the least range for approximating $yK$ within one unit is
$\log y/\log(r_1+\sqrt{r_1^2-1})+O(1)$. This supplies a truncation at the quadratic level. The nonlinear bound (5) allowed arbitrary undifferentiated summands.

## Other block maps and local auxiliary fields

The next test applies to a family of maps. Its hypothesis concerns the tangent of the **actual marginal**. Local gauge covariance by itself does not give that hypothesis.

**PROVED, with specified premises.** Start from the bare Wilson law on periodic cubes. Fix a block side $L\ge2$. At fixed box suppose $-y^{-1}\log[D_y(W)/D_y(I)]$ tends to a rate $I(W)$ near the identity, so $I(I)=0$. Assume that $2I(\exp(\epsilon T B))/\epsilon^2$ tends to

$$
 q(B)=\inf_a\big\{\|da\|^2+s\|B-Qa\|^2\big\},\qquad 0<s<\infty . \tag{10}
$$

$Q$ has real, finite, volume-independent stencils and samples at stride $L$.
It sends gradients to gradients and sends a constant vector of link values to $L$ times that vector.
It intertwines reflections in coordinate 2 and in time, with the usual signs and base shifts of oriented links.
For time reflection a fine mirror at a half-integer is allowed. Thus in a spatial-to-spatial row based at coarse time zero, the fine input times reflect as $h\mapsto d-h$ with one fixed integer $d$.
These hypotheses hold for the side-three map by (2) and the symmetry of the seven paths.

The same conclusion holds for an exact hard block whose tangent is $\inf_{Qa=B}\|da\|^2$, finite on all the tested fields. This is a condition on the nonlinear marginal for a hard block as well.

For **each** fixed integer $R$ there is a fixed compatible even cube on which the optimal range-$R$ remainder in (1) satisfies $\liminf_{y\to\infty}r_y/y>0$.
There is no fixed temporal range that captures the leading term on all boxes, even for one step. Spatial range is unrestricted.

**Proof.** On a direction-2 source use coarse momentum $(p,0,0,\tau)$ with $0<p<\pi$.
As in (3), reflection in coordinate 2 separates this scalar polarization.
Write $q_i$ for the symbol of row 2 of $Q$ in input direction $i$.
For $k=((p,0,0,\tau)+2\pi m)/L$, $m\in\{0,\ldots,L-1\}^4$, the dual value is

$$
 C_L(p,\tau)=s^{-1}+
 \frac1{L^4}\sum_m
 \frac{\sum_i q_i(e^{ik})q_i(e^{-ik})}
      {2\sum_{h=1}^4(1-\cos k_h)} . \tag{11}
$$

The coarse source has $p_2=0$ and vanishes on coarse gradients. Hence its pullback vanishes on fine gradients. The fine symbol is $D\,{\rm Id}-vv^*$ with $v_h=e^{ik_h}-1$. Maximizing in its transverse space gives (11), as in row 1953, (18). For real $\tau$ the dual value is at least $s^{-1}$. The precision on the same scalar mode is $1/C_L$.

For the hard tangent set $B=Qa$ in the dual supremum. This deletes the term $s^{-1}$ from (11). On the real test grids the remaining sum is positive. If it were zero, $Q^*J$ would vanish for that source since every fine denominator is positive. The scalar wave $J$ could then never be attained by $Qa$, contrary to the finiteness hypothesis. The pole argument below uses the same two nonzero residues in both cases.

Continue $\tau$ to $i v$, $v>0$. At fixed spatial alias $(k_1,k_2,k_3)$ put

$$
 c=1+\sum_{h=1}^3(1-\cos k_h)>1,\qquad v_c=L\,\operatorname{arcosh} c .
$$

On the positive $v$ axis, a denominator can vanish only at $v_c$, and only for time alias $m_4=0$.
Indeed $\cos((2\pi m_4+i v)/L)$ has nonzero imaginary part unless the real angle is zero or $\pi$ modulo $2\pi$. The latter choice gives $-\cosh(v/L)$. At $m_4=0$ the denominator is $2(c-\cosh(v/L))$, positive just before $v_c$ and negative just after it.

The two smallest $c$ come from $k_2=k_3=0$, with first momenta $p/L$ and $(p-2\pi)/L$. They are unique. These first momenta have the smallest and second smallest distances to $2\pi\mathbb Z$ among the first-direction aliases. Any nonzero transverse alias alone costs at least $1-\cos(2\pi/L)>1-\cos((2\pi-p)/L)$.

On $k_2=k_3=0$ only $q_2$ survives. Indeed the input components other than 2 are even under the coordinate-2 reflection and this output is odd. Denote the surviving Laurent polynomial by $f(z,w)$ where $z=e^{ik_1}$, $w=e^{ik_4}$. It has real coefficients and $f(1,1)=L$ by the constant-field condition. Time reflection gives $f(z,w)=w^d f(z,w^{-1})$. At a pole on this branch, $w=e^{-v_c/L}>0$. The numerator is $w^{-d}|f(z,w)|^2$ for $|z|=1$.

One can choose $p/(2\pi)$ rational so both numerators are positive. For $0<\theta<2\pi$ define

$$
 F(\theta)=f\!\left(e^{i\theta},
        e^{-2\operatorname{arsinh}(\sin(\theta/2))}\right).
$$

Here $\cosh(2\operatorname{arsinh}(\sin(\theta/2)))=2-\cos\theta$. Thus this expression follows the pole for a zero transverse alias. It is real analytic in $\theta$ and tends to $L$ at zero. Any accumulation of zeros in $(0,2\pi)$ would force the power series there to vanish and hence, by continuation, force the function to vanish throughout $(0,2\pi)$.
Apply this to $\theta=p/L$ and $\theta=2\pi+(p-2\pi)/L$. There is an open interval of admissible $p$ avoiding both zero sets.

The continued covariance is real between these poles. Equation (11) is rational in $b=e^{i\tau/L}$ and invariant under $b\mapsto b e^{2\pi i/L}$ by alias permutation. Take the product of the rotated denominators as a common denominator. Invariance leaves only powers divisible by $L$ in both Laurent polynomials, so $C_L$ is rational in $Y=b^L$. Time reflection gives invariance under $Y\mapsto1/Y$. It is real on the unit circle, so the rational functions $C_L(Y)$ and $\overline{C_L(\overline Y)}$ agree there, by inversion symmetry. They agree wherever both are defined. There are no other poles on the intervening positive $v$ interval. As $v$ approaches the first pole from the right, $C_L$ tends to $-\infty$. At the second from the left it tends to $+\infty$. It has a zero between them. Consequently $1/C_L$ has a pole at a finite nonzero $Y$.

To see this on physical tori, put $p$ on the spatial grid. If a sequence with $r_y/y\to0$ existed on a given cube, two source profiles on time layers separated by more than $R$ would have zero mixed difference in the rate. This follows from (6), taking $y\to\infty$ **before** sending the two amplitudes to zero. More explicitly, scale both layer profiles by $\epsilon$ and apply (10) to their sum and to each one. Polarization then gives zero for the quadratic cross term. Real cosine and sine profiles give the same conclusion for complex spatial waves. Hence at this $p$ the discrete time precision on that cube is a Laurent polynomial of degrees $-R,\ldots,R$ on its time grid.

Suppose such sequences existed on every compatible even cube. Fix $2R+1$ distinct roots of unity as time frequencies. Choose cubes divisible by their common period and by the period of $p$. Values at those fixed frequencies determine one Laurent polynomial by ordinary interpolation after multiplication by $Y^R$. Any other root of unity can be put on a common larger cube with the same frequencies. Thus this polynomial agrees with $1/C_L$ at every root of unity. Clearing denominators forces a rational identity, since a nonzero polynomial has only finitely many roots. This contradicts the finite nonzero pole. Applying the argument to the infimum over all decompositions proves the asserted positive liminf on some fixed cube.

### How many local auxiliary variables can represent the tangent?

**PROVED.** Consider $k$ exact blocks. Write $L=\prod_{j=1}^k L_j$ for their total side.
Suppose their fixed-depth classical tangent, in one colour, is

$$
 \inf_{a_0,\ldots,a_{k-1}}
 \left\{\|da_0\|^2+\sum_{j=1}^k s_j\|a_j-Q_j a_{j-1}\|^2\right\},
 \qquad a_k=B,\quad s_j>0 . \tag{12}
$$

Each $Q_j$ satisfies the finite-stencil, gradient and constant-field conditions in (10).
For a generic spatial momentum of the coarse lattice, the two spatial curl readings $12$ and $13$ have a $2\times2$ covariance matrix with a full-rank residue at **each of $2L^3$ distinct time poles**. Here covariance means the dual of (12), with the unit normalization of (11). It concerns the tangent at the identity.

Consequently any translation-invariant local Gaussian representation with $m$ scalar coordinates per coarse site and temporal range $R$ must satisfy

$$
                                mR\ge 2L^3 . \tag{13}
$$

We count all retained and auxiliary coordinates in the invertible precision matrix. The assertion allows finite-range linear readings and finite-range contact terms. It also holds for volume-dependent coefficients if all these ranges and $m$ are uniform on compatible tori. A redundant singular gauge presentation is covered when it admits such an invertible local realization. For three independent colour copies, a joint realization obeys $mR\ge 6L^3$.

**Proof of the poles.** Put $e_j=a_j-Q_j a_{j-1}$. Then $B=Q_*a_0+\sum_j Q_k\cdots Q_{j+1}e_j$ with $Q_*=Q_k\cdots Q_1$. In the dual problem the independent $e_j$ have variances $s_j^{-1}$. Their contribution to the covariance is a matrix of Laurent polynomials in the coarse time variable $Y=e^{i\tau}$ at fixed spatial momentum. Indeed each output reads only finitely many of these noise variables, and separated finite sets give zero covariance. The term from $a_0$ has the fine denominators of (11), with total side $L$ and stencil $Q_*$. This is the fixed-depth dual decomposition of row 1953.

Let $z_h=e^{i\theta_h}$, $h=1,2,3$, denote a fine spatial alias and put

$$
 c(\theta)=1+\sum_{h=1}^3(1-\cos\theta_h),\qquad
 w_\pm(\theta)=\exp(\pm\operatorname{arcosh}c(\theta)).
$$

The associated nonzero time poles can only be $Y=w_\pm^L$. There are $L^3$ spatial aliases. For an open dense set of coarse spatial momenta $p$ in $(0,\pi)^3$ all $c$ values are distinct. In the formula $\theta=(p+2\pi m)/L$, two distinct $m$ differ in some direction $h$. The difference of the two cosines in that direction is a nonconstant sinusoid in $p_h$, and the other coordinates are independent of $p_h$. Each coincidence set is closed with empty interior.

Write $Q_{hi}(z,w)$ for the entries of the total stencil. The two rows that read the fine field are

$$
 A_{bi}(z,w)=(z_1^L-1)Q_{bi}(z,w)-(z_b^L-1)Q_{1i}(z,w),
 \qquad b=2,3.
$$

They are the $1b$ rows of $d_c Q_*$. They annihilate fine gradients since $d_c$ annihilates coarse gradients. In (11) the scalar numerator becomes the matrix $A(z,w)A(z^{-1},w^{-1})^{\mathsf T}$ with $z$ inverted componentwise. Its determinant at $w=w_\pm(\theta)$ is real analytic as a complex-valued function on $(0,2\pi)^3$. Both determinants are nonzero somewhere in that cube. To see this, first take $\theta=(u,0,0)$ and let $u$ decrease to zero. Divide the matrix by $|e^{iLu}-1|^2$. It tends to $L^2{\rm Id}_2$ for either sign since $Q_*(1)=L{\rm Id}_4$. Fix a sufficiently small positive $u$ and move the other coordinates into the cube by continuity.

If a real analytic function vanished on a ball, restriction to lines from that ball would extend the zero throughout this convex cube. Thus for each sign and each alias the determinant is nonzero on an open dense set of $p$. Intersect these finitely many open dense sets, along with those for distinct $c$. The intersection contains a rational grid momentum (all $p_h/(2\pi)$ rational). At either pole only the one spatial alias and one local temporal branch have a zero denominator. This zero is simple since $w_\pm\ne 1$ and $w_\pm>0$. The derivative of $w\mapsto w^L$ there is nonzero. The noise polynomial cannot change the pole residue. This proves the matrix assertion. The colour product has three separate copies of that residue.

**Proof of (13).** At this fixed spatial momentum let $H(Y)$ be the local $m\times m$ precision. Each entry has Laurent exponents in $[-R,R]$. Write the covariance of the readings as $G(Y)+A_0(Y)H(Y)^{-1}B_0(Y)$ with local Laurent matrices. Use block elimination in

$$
 \det\begin{pmatrix}H&B_0\\-A_0&G\end{pmatrix}
       =\det H\ \det(G+A_0H^{-1}B_0).
$$

The left side is regular away from zero and infinity. At each of the $2L^3$ points the second determinant on the right has a pole of order two, by the full-rank residue. Hence $\det H$ has a zero of order at least two there. But $Y^{mR}\det H$ is a nonzero polynomial of degree at most $2mR$. Counting multiplicities gives (13). The six-reading determinant for three colours gives order six at each point by the same argument.

For volume-dependent coefficients, fix the rational spatial momentum above and take cubes divisible by its period. At fixed $k$ the true covariance entries are rational functions of $Y$. Clear their denominators and $\det H$ in the proposed equality on each time grid. The degrees after clearing are bounded independently of the cube, by the fixed ranges of $H$, the readings and the contact terms. For sufficiently many time-grid points the equality is therefore a rational identity on that cube. This proves the same bound.

**PROVED application to an actual chain.** Repeating the side-three kernel of row 1953 has tangent (12) at each fixed depth on each fixed compatible cube, with $L=3^k$ and $s_j=1$. This holds also when its scalar pin couplings are $y+O_k(1)$, as they would be along a bounded-decrement chain with pin strength the input coupling.

Indeed the joint rate before minimization is $S(U_0)+\sum_j E(U_{j-1},U_j)$ with $U_k$ fixed. All normalization factors of the pins are field independent. After division by $y$ the exponents converge uniformly at fixed depth and volume to this cost. Integration on a neighbourhood of a minimizer and the maximum-integrand bound give its minimum as the rate, after subtracting the identity value. For $U_k=\exp(\epsilon T B)$ the all-identity interior trial costs $O_{k,n,B}(\epsilon^2)$. At a minimizer every pin and $S(U_0)$ are thus $O(\epsilon^2)$. The geometric estimate $S(U_j)\le119(S(U_{j-1})+E_j)$ of row 1953, (13), puts every $S(U_j)$ at that order for fixed $k$.

Now fix the trees from the last step back to the first. A gauge transformation on level $j$ extends to level $j-1$ by taking its specified centre values and any extension on the other sites. Propagate it to all finer levels. Endpoint covariance preserves every pin. The next internal tree fixing holds the centres fixed, so it leaves the already fixed coarser fields alone. Applying (7) successively puts each fine link within $O_{k,n,B}(|\epsilon|)$ of the identity. The scaled logarithms lie in a bounded finite-dimensional set. Taylor expansion and compactness give the lower bound by (12). Exponentiating any fixed sequence of tangent trial fields gives the reverse bound. The three colours separate in these squares. For other nonlinear maps (12) is a hypothesis.

In particular no fixed $m,R$ can represent the tangents of this Wilson orbit at all weak depths through such local auxiliary fields. Bounded drift would allow every fixed $k$ by taking the bare $y$ sufficiently large before the tangent limit. The argument uses that order of limits throughout.

**PROVED, even for nonlocal reference shapes.** The transverse covariances of any finite set of distinct total sides on such an orbit are linearly independent on some common even coarse cube. The stencils can change with the step. Thus a fixed finite-dimensional linear space of covariance templates cannot describe all depths. A fixed finite list of leading actions also fails, even if its members have infinite range.

Use the single spatial momentum $(p,0,0)$ and polarization 2. For each total side $L$ the low alias has a genuine pole at

$$
                 v_L(p)=2L\,\operatorname{arsinh}(\sin(p/(2L))) .
$$

Its numerator tends to $L^2$ as $p\downarrow0$, by the constant-field condition. The bare case $L=1$ uses just the fine curl. Every other spatial alias, when present, has its possible positive pole bounded away from zero as $p\downarrow0$ at that fixed depth. Finite-stencil noise terms have no pole at finite nonzero $Y$. The displayed $v_L(p)$ are distinct. In fact $x\mapsto\operatorname{arsinh}(\sin x)$ is strictly concave on $(0,\pi/2)$ and vanishes at zero, since sine is strictly concave there and $\operatorname{arsinh}$ is increasing and concave for positive arguments. Its quotient by $x$ strictly decreases, so $v_L(p)$ strictly increases with $L$.

For the finite list take $p/(2\pi)$ rational, positive and sufficiently small. Each covariance then has a pole at which all the others are regular. Taking residues kills every coefficient in a vanishing linear combination. The evaluation vectors at time frequencies that are roots of unity span the full space for this list. Otherwise some nonzero combination would vanish on all such frequencies and hence as a rational function. A finite subset already spans, so place those frequencies and $p$ on one common even cube. The template space may depend on this cube. Its dimension must still be at least the number of depths tested.

For the assertion about actions, suppose at every scale one could choose one of $M$ fixed functions $H_1,\ldots,H_M$ on that cube, add a vacuum constant, and approximate the action by $y_jH_i$ with per-link remainder $o(y_j)$. For $M+1$ fixed depths, $y_j/y\to1$ under bounded drift. At each depth pass to an unbounded subsequence on which the chosen index is constant. The normalized action difference converges to the rate on the whole fixed neighbourhood, since the error in any field difference is at most $8n^4 o(y_j)$. That $H_i$, after subtraction at the identity, equals the depth's rate there and has its tangent. Two equal leading functions would have equal transverse covariances. The independence just proved precludes this. This proof concerns a finite list of action shapes or a linear space of covariance shapes. A nonlinear family with continuously varying shape need not have a finite linear span.

### A time-local representation with a growing number of variables

**PROVED, at finite coupling.** For the repeated side-three kernel, $L=3^k$, there is an exact representation of the entire nonlinear marginal with temporal range one on an enlarged set of fields. It uses fewer than $13L^3$ additional $SU(2)$ links per final space-time cell. It allows arbitrary spatial range. It works at every positive pin strength and bare coupling.

Use time cuts at final times $bL$ in fine units. Retain the final links $W$.
At each earlier level $j=0,\ldots,k-1$, retain all four positive link directions based on the cut and on its two neighbouring time slices of that level. Assign those three slices to cut $b$. Distinct cuts have disjoint sets, since they are at least three native spacings apart. Put the other variables of each level in the open slab between its adjacent cuts.

At one lattice level Sussman and Alpoge's (GL14), outline lines 2475–2498, conditions on adjacent layers. Their (GL16), lines 2529–2540, integrates a conditional identity with its normalizer. Here all the intermediate block pins remain in the joint law until the cut variables have been selected.

Each factor of the joint integrand can now be assigned to a single slab and its two cuts. A fine plaquette spans at most one fine time interval. A pin in the time direction and its six spatial detours use base times within one coarse-link interval of that step. Every final cut lies on that endpoint grid. For a spatial pin, the detours extend by at most one finer-level time slice on each side. If its base is at a final cut, all its variables belong to that cut. Otherwise the base is at least three finer-level spacings from any cut. Assign a cut-only factor to the slab that follows it. In each case only the two bounding cuts can occur in a slab factor.

Product Haar measure now integrates the unretained variables independently slab by slab at fixed retained values. Call the positive slab integral $F_b$. If $\xi_b$ are the retained earlier links at cut $b$ and $W_b$ the final links based there, then, including pin normalizations in the assigned factors,

$$
 D^{(k)}(W)=\int\prod_b F_b(\xi_b,W_b,\xi_{b+1},W_{b+1})\prod_b d\xi_b .
 \tag{14}
$$

Each term $-\log F_b$ reads only adjacent final times. In one final spatial cell the three retained time slices at level $j$ contain $12(3^{k-j})^3$ positive links. The sum over levels is $12\sum_{d=1}^k27^d<13L^3$, by the geometric series. Integrating the $\xi_b$ can restore interactions at all time distances, as (4) requires for the visible links.

**PROVED, sharp order in (13) for temporal locality.** At generic nonzero spatial momentum the same construction supplies an invertible Gaussian realization of the tangent **curl readings**, with $R=1$ and $m=O(L^3)$. For one colour, use real link coordinates and replace the fine curl precision by the componentwise nearest-neighbour Laplacian $D\,{\rm Id}$. On transverse sources this has exactly the same inverse as the curl precision. Every source coming from a coarse curl is transverse after applying $Q_*^*$, by the gradient property. The independent pin noises are identical in both representations. Thus all curl covariances agree. At fixed nonzero coarse spatial momentum, every fine alias has $D>0$ for real time momentum. The joint form with positive pin squares is then positive definite, since zero cost would successively force all fields to vanish. Its restriction to any set of interior coordinates is positive definite as well.

The fine Laplacian is a sum of squares of nearest-neighbour differences. The linear pins have the same time supports as their paths. Eliminate the interior coordinates in each slab by completing squares. This gives a positive Schur complement and retains time range one. There are fewer than $13L^3+4$ real coordinates per coarse cell in one colour, including the four final links. The final curl is a local reading of these links. Three copies suffice for all colours. This proves upper and lower bounds of the same order in $L$ when only temporal locality is required. Equation (14) supplies no spatial decay estimate for a slab integral.

## Consequences for the weak return

**PROVED for the stated classes.** Take clause (i) with the bare Wilson entry at arbitrarily large $y$, as permitted in row 1924. Suppose clause (ii) requires a bounded-range leading action and a remainder $o(y)$ in (1). Additional constraints on the head, tails or exterior integrals can only restrict this class further. Clause (iii) requires $y-\delta_2\le y'\le y-\delta_1$, so $y'/y\to1$. Its output would therefore have remainder $o(y)$ on every compatible cube. The one-step theorem following (10) contradicts this. With a finite list of full leading shapes, the fixed-depth argument gives the contradiction after finitely many steps, however large the finite list. Both arguments test an actual input and hence apply even if admission is restricted to actions reached from Wilson.

**CITED and ARGUED scope.** The following are the checks for route K1 in rows 1924–1925.

- **TWIN and matching.** The two-layer difference uses the periodic full density on prescribed fields. It does not infer a seed from local probes or free-box laws. The contradiction already holds on bare Wilson input if the proposed class independently excludes all the twins. Row 1953's coexisting actions and row 1479's fundamental-adjoint centres still constrain a positive proposal. Coexistence by itself concerns the strong exit. The signed-slope result concerns the ordered one-loop readout specified in check 1483. [Coexistence](gap-wpar-astra62.md) · [Scope of the drift obstruction](gap-k2-signed-readout-check-astra62.md) · [Scope of the TWIN tests](gap-middle-arch-fable-check-astra62.md)
- **Block map and exterior.** The numerical instance uses the seven-path normalized mean and soft pin of row 1953. Its conditional mean on the single-bond test in that row distinguishes it from the straight-path, whole-face and endpoint-factor maps of rows 1793 and 1796. Equations (5) and (14) integrate the entire fine lattice. Neither estimates a spectral gap at a fixed exterior. The WELL and CHIMNEY-WELL examples therefore impose no premise on these proofs. [Kernel test](gap-wpar-astra62.md) · [SU2 ladder](ladders/SU2.md)
- **Large fields and physical scale.** The two layers can have arbitrarily small amplitude. Failure already occurs in the small-field representation. A power bound on the plaquette head and an exponential moment of the blocked plaquette are different conditions, as check 1954 explains. Equation (14) preserves the full law and its normalizer, but an upper bound on the normalized large-field mass of the slab factors is open. Row 1955 owns the all-depth polar-block moment. No seed follows at a calibrated coupling here. The scalar-exempt strong exit remains a separate problem (rows 1912, 1951, 1956 and 1957). [Gaussian domination](gap-wpar-fable.md) · [Check 1954](gap-wpar-fable-check-astra62.md) · [Band ledger, 30 November](gap-band-ledger-opus.md)

**ARGUED.** A class could follow a different full classical action at each depth and bound its spatial and temporal tails. A tail of order $y$ above (5) is compatible with the test. The pole count permits a growing local representation as well. To use either option for the release, one needs its last-scale action in that class, a large-field estimate that returns, and two bounds of the required sign on its coupling change. The release-only version has no bare Wilson entry assumption. Identification of its last-scale tangent with (10) or (12) would require a separate proof.

**GUESSED.** It may be possible to compress the slab integrals in a norm that charges a controlled error at each depth. Equation (13) counts variables for exact tangent reproduction. Quantitative compression with an error uniform in depth lies outside that count.

## Checks and summary

**PROVED** denotes a written hand proof in this note. **CITED** identifies prior work. **ARGUED** gives a consequence with an open application. **GUESSED** marks a possible next construction. These are research labels.

An exact rational diagnostic solves periodic fine time-difference systems, applies the block stencil, and inverts the resulting coarse covariance. On periods 4, 6 and 8 it agreed entry for entry with (3) and satisfied (4) at every nonzero distance through half the period. Run `python3 -I -B ym4d-wpar-class/check_layers.py` from the lane. The check uses Python integers and fractions, with one process. The hand proofs do not use its output. [Time-domain check](../ym4d-wpar-class/check_layers.py)

The finite arithmetic in (3)–(5) is also written for kernel replay. From `lean/gapchain` the command is `lake env lean ../../ym4d-wpar-class/Arithmetic.lean`. This replay uses Lean's standard library and `decide +kernel` and prints the axiom dependencies. Execution is reserved for the lead. There is no kernel receipt or independent review for this note. The proofs use the displayed algebra, (7) and the finite-volume Laplace bound of row 1953. No computed certificate is a premise. [Arithmetic replay](../ym4d-wpar-class/Arithmetic.lean)

One exact Wilson block forces interactions between arbitrarily distant time layers. A bounded remainder requires range growing at least logarithmically with $y$ for the specified side-three map. At fixed total block side $L$, the tangent curl covariances need order $L^3$ local coordinates when the temporal range is one. Keeping links on the time cuts attains this order. The release floor and the sign of the repeated interacting step remain open issues for this construction.

RESULT: PROVED by hand for the Wilson entry and the block maps in (10). No fixed-range leading action with an $o(y)$ remainder can return in one step. For the side-three block, $y=2^{2456}$ and range 63 force $r_y\ge2^{1249}$. Under the fixed-depth tangent (12), no fixed finite list of full classical shapes suffices. For repeated side-three blocks the number of local Gaussian coordinates at time range one has sharp order $L^3$. General (W-par-LF), release entry and an explicit repeat threshold $y_a$ remain open. No band endpoint moved.

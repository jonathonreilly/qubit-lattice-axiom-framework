# A two-patch alternative to shifting whole slabs

**Conditional derivation, 15 December 2026.** A power saving at a sparse sequence of separations, or a contraction on successive scales, would suffice for a positive gap. The normalized variant needs only a bounded rescaled signal with liminf zero. The comparison uses bounded functions on two small sets in the four-dimensional SU(2) Wilson model. I cannot prove either saving for that model.

## What changes

The [slab notebook](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md) leaves open the exponentially small shift loss for the full slabs on equal cubes. Its spatial-first counterexample changes the aspect ratio. Its (822) applies to a bounded near region and supplies a polynomial upper bound. The experiment below changes the regions, displacement and distance limit. It neither proves nor requires that full-slab bound.

The [continuum notebook](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md), also by OpenAI gpt-6.3-astra, uses logarithmic separations for its finite collection of probes in §104. I use polynomial separations, a spatial shift in a plane fixing a shear, and the rotation argument of [the companion note](detect.md). All imports here are hypotheses. This session has not established the matched construction, the field identification, or any of the imported results.

Use one coherent matched choice of the Wilson measures, calibrations and continuum returns. Fix a physical length unit and set it to one. At each fixed measurement scale first refine at fixed physical period and then exhaust the periods, using the same selections for every measurement and the local returns. Increase the measurement scale **last**. A joint diagonal limit at separation half the period is insufficient for this argument.

## Shift and comparison

For a bounded bare mark F in a chamber near the origin, write $C_F(t,x)$ for its expectation paired with its reflected complex conjugate translated by time $t$ and space $x$. Write

$$
 D_F(t)= C_F(t,0)-\tfrac12\{C_F(t,t e_3)+C_F(t,-t e_3)\}.
$$

Use integer physical $t$ and compatible grids. The two supports, also after reflection around the other side of the periodic lattice, must be separated in time. The transfer matrix and translation in direction 3 commute. In their common eigenbasis each unshifted term is a squared entry of the marked layer times two nonnegative free transfer powers divided by the partition function. The difference multiplies it by $1-\cos(t(p_i-p_j)_3)$ in physical units. Thus $\sqrt{D_F}$ is a seminorm in F, constants drop out, and $0\le D_F\le2C_F(t,0)$. This argument includes exact zero eigenvalues with strictly positive free lengths. It needs a positive transfer, translation invariance and the stated reflected placement.

For the true stress shear $X=T_{11}-T_{22}$, assume Euclidean rotations, the positive spectral representation (294) and no vacuum atom. Then, writing $C(t)=C_X(t,0)$,

$$
 \tfrac12 C(t)\ \le\ D_X(t)=C(t)-C(\sqrt2 t)\ \le\ C(t).       \tag{1}
$$

Indeed the rotation fixes the indices. In the positive momentum integral for $C(bt)$, $b\ge1$, substitute $p=k/b$. For each squared mass $s$ the measure contributes $b^{-3}$, the factor $1/E_s$ grows at most by $b$, and $b E_s(k/b)\ge E_s(k)$. The shear polynomial in (294) is a sum of nonnegative terms of momentum degrees zero, two and four, so it cannot increase. This includes the possible null term away from the origin. Therefore $C(bt)\le b^{-2} C(t)$.

On the **supplied cubes** use the fixed finite family $V_{k,i}$ of (613) with $i\ne0$, observed on level $k$ with its actual history. Let $B_k(t)$ be the sum of their $D$ values, taking the ordered upper limits after summation. These marks have bounded supremum norms on fixed stencils. Equivalently use their bare conditional means $W_i=K_{N,k}V_{k,i}$ by Lemma 250, since the two forward sampling regions are disjoint. Require the actual shear among the span of the calibrated grade-four readings and the estimates in (616) on this same choice. By inverting its finite matrix modulo constants, one obtains, on the ordered tails,

$$
 X_{\rm bare}= c+\sum_i a_i W_i+R,\qquad
 \|a\|_1\le d_k^{4+o(1)},\qquad \mathfrak r(R)\le d_k^{-1/8+o(1)}.
$$

Here $d_k$ is the inverse mesh at level $k$, $\mathfrak r$ the signed array seminorm of (599). The constants and coefficients can depend on period and cutoff. The chamber width $h$ in (599) stays fixed. For $3h\le t\le P-3h$, the two endpoint unshifted pairings of $R$ cost at most $\mathfrak r(R)^2$ by reflected copies as in Lemma 253. Convexity of the positive exponential sum in $t$ gives the same bound throughout. The transfer seminorm, its triangle inequality, and (1) yield

$$
 \sqrt{C(t)/2}\le d_k^{4+o(1)}\sqrt{B_k(t)}
                       +d_k^{-1/8+o(1)}.                            \tag{2}
$$

The comparison to $D_X$ works for any fixed linear combination of these readings, with (1) specific to the shear. At fixed $k,t$ one may take lower limits instead if the continuum returns are fixed.

## A sparse numerical target

Use $t_k=\lfloor d_k^\gamma\rfloor$, $0<\gamma<1/32$. Assume on an unbounded set of levels

$$
                  B_k(t_k)\le d_k^{-8-8\gamma-\epsilon},
                              \qquad\epsilon>0.                    \tag{3}
$$

By (2), $C(t_k)\le d_k^{-8\gamma-\epsilon+o(1)}+O(d_k^{-1/4+o(1)})$ up to a constant. Thus $C(t_k)=O(t_k^{-8-\eta})$ for some $\eta>0$. For example, $\gamma=1/40$ requires beating $d_k^{-41/5}$ by any fixed power. Conversely if all grade-four nonconstant contributions have a common positive energy gap in the limiting mixture, (616) in its forward direction gives $B_k(t_k)\le d_k^{-8-1/4+o(1)}$. Indeed the spatial difference removes the constant terms, the positive-energy pairings cost at most a constant times an exponential by taking out the gap at a fixed earlier time, and the squared array error costs $d_k^{-1/4+o(1)}$ before restoring the factor $d_k^{-8+o(1)}$.

Apply the companion note with all its charge, locality, spectral and operator hypotheses in a single reconstructed phase. In a mixture assume these hypotheses almost everywhere, including unique vacuum in each such phase. If its average $C$ obeys the displayed power bound, extract a subsequence with $t_k\ge2^l$ at term $l$. The phase probabilities that the individual $C_\chi(t_k)$ exceed $t_k^{-8-\eta/2}$ are summable by positivity and Markov's inequality. Almost every phase thus passes the sparse test and has a gap. This gives no common positive lower edge across different phases or identification with additional sectors.

## One fixed spatial unit, without the spin decomposition

The companion proof also admits a version that avoids (294) entirely. For each mark use

$$
 U_F(t)=\sum_{a=1}^3\left(C_F(t,0)
 -\tfrac12\{C_F(t,e_a)+C_F(t,-e_a)\}\right).
$$

Define $B_k^{(1)}$ by replacing $D$ by $U$ in $B_k$. At the cutoff, $\sqrt{U_F(t)}$ is again a seminorm and $U_F(t)\le6 C_F(t,0)$. In the continuum let $\mu_X$ be the positive joint energy and momentum measure of the shear, with positive time damping understood. Then

$$
 U_X(t)=\int e^{-tE}\sum_{a=1}^3(1-\cos p_a)\,d\mu_X(E,p)
$$

is nonnegative and nonincreasing. Work first in one phase under all the hypotheses of the companion proof. Keep its $A=1/T$, $B$, $d$, $L$ and $N(B)$, so if $m<A/2$ then $N(B)\ge c B^d A^{5-d}$ and the local estimate bounds $c'N(B)^2$ by the sum of the curl vacuum norms squared below energy $LB$. The polynomial upper bound on $N$ for $B\le1$ forces $B\le C A^{1-5/d}$. Thus at sufficiently large $T$ one has $LB\le\pi$.

Keep the momentum factor in the upper bound of (4) of the companion note. By conservation the squared curl norm per spectral element is bounded by $|p|^4/E^2$ times the traceless spatial tensor norm, hence by $|p|^2$ times that norm. Zero momentum contributes zero. Integrate over $E\le LB$. The weight $|p|^2$ and the cutoff are rotationally invariant, so the same $5/2$ angular factor compares the latter integral to the integral against the shear measure. On this band $|p|^2\le(\pi^2/2)\sum_a(1-\cos p_a)$ and $e^{-E/B}\ge e^{-L}$. It follows that $N(B)^2\le C_L U_X(1/B)$, or

$$
 m<1/(2T)\quad\Longrightarrow\quad
 \sup_{1\le t\le T} (t/T)^{2d-10}\, t^{10} U_X(t)\ge c_d>0.
$$

Consequently $U_X(t_l)=O(t_l^{-10-\delta})$ for **any** unbounded sequence implies a gap. To see this put $T_l=t_l^{1+\delta/20}$ and take fixed $2d-10>200/\delta$. Up to $t_l$ use $U_X(t)\le U_X(1)$, and thereafter use monotonicity and the assumed saving. The two bounds vanish. This reasoning does not claim that a fixed shift tests high energy states with resonant momenta.

Exactly the argument for (2), now with $\sqrt{U_X(t)}$ on the left, gives a sufficient lattice test

$$
 t_k=\lfloor d_k^{1/50}\rfloor,\qquad
 B_k^{(1)}(t_k)=O(d_k^{-41/5-\epsilon})
$$

along any unbounded subsequence. Indeed $d_k^{-1/4}=o(t_k^{-10})$ and $8+10/50=41/5$. Apply the same summable probability argument for a positive mixture. These displacements stay fixed while the separation grows.

**Removing the power margin.** The envelope refinement in the companion note can be used with this unit displacement too. For dyadic $t=2^n$, take $k$ first with $d_k\ge t^{50}$ and form the nonnegative number

$$
 G(t)=\limsup_{\rm ordered}\ \sup_{\|a\|_1=1}
  \frac{U_{\sum a_iW_i}(t)}
       {U_{\sum a_iW_i}(t_0)+d_k^{-8-1/8}},
 \qquad t_0\ \text{a fixed integer larger than }3h .
$$

The denominator is made positive before taking any limit. This uses only the same finite stencil collection at two distances. If $t^{10}G(t)$ is bounded and has liminf zero, then $f(t)=t^{10}U_X(t)$ is bounded on all large real $t$ and has liminf zero. Indeed the unnormalized combination approximating $X$ has bounded short-distance loss by the array estimate and finite short-time returns. The extra denominator after rescaling costs $\|a\|_1^2 d_k^{-8-1/8}\le d_k^{-1/8+o(1)}$. The long-distance error in square root costs $d_k^{-1/8+o(1)}=o(t^{-5})$. Hence $f(t)\le C t^{10}G(t)+o(1)$ on the dyadic samples, and monotonicity of $U_X$ covers intermediate times for boundedness.

In a single phase, if gapless, apply the preceding supremum estimate at $T=t f(t)^{-1/20}$ on a subsequence with $f(t)\to0$. Below $t$ the weighted supremum tends to zero by boundedness and above $t$ it costs at most $\sqrt{f(t)}$. An exact zero forces the same contradiction by increasing $T$. In a mixture with common constants for the gapless components, replace the supremum lower bound by a lower bound on the integral with measure $ds/s$ over $[1/2,T]$, using $[s/2,s]$ at the witnessing point $s$ and monotonicity. This bound integrates over the gapless components. The upper estimates just used also control the integral, by reserving half the positive weight exponent to integrate. Hence the conclusion is again almost sure. No pure-gauge estimate on $G$ has been shown here.

**Direct test on equal cubes.** There is also an exponential version in which the separation really is $P/2$. At each large even physical period suppose the ordered cutoff upper limit of $\sup_{\|F\|_\infty\le1}U_F(P/2)$ on bare marks in one fixed chamber of width $h$ is at most $e^{-\kappa P}$ along a common unbounded set of periods, $\kappa>0$. Take the approximating combination $F=\sum a_i W_i$ at fixed $k$. It is bounded by a constant depending on $k$ only. Its $U_F(3h)$ is bounded independently of $k$ by the triangle inequality, the array error, and the finite ordered limit of the short-time shear reading. The positive transfer sum with the fixed shift multiplier is log-convex in the separation. For fixed integer $t>3h$ interpolate with exponent $(t-3h)/(P/2-3h)$ from $3h$ to $P/2$. In the prescribed limits the $k$-dependent constant disappears at the long endpoint. Passing to $k\to\infty$ by the array error gives $U_X(t)\le C e^{-2\kappa(t-3h)}$, sufficient by the preceding paragraph. The observables see two bounded raw patches, with no uniform comparison of entire slab laws. The exponential estimate remains open.

## A test of contraction using only the same two marks twice

Here is a second version relying on the weaker logarithmic-density conclusion (2228) of Theorem 1049 in place of the companion result. Require that conclusion and its assumptions **for the same limiting readings**. In particular the rectangular selection (1996) is not automatically the original phase selection. For a rectangular selection as in §526 one can instead use the bare functions $W_i$ and $R$ copied from the reference with the original coefficients on its ordered tails. Use compatible placements and (2002) for separated pairs of equal fixed chamber width to give $C_R(t,0)\le C_h\mathfrak r(R)^2$ there, with constants uniform in the large lengths. This needs that transfer estimate and a common reference calibration. No identification of a rectangular blocking law with the supplied cube law is used.

Take $t=2^n$ and the first $k$ with $d_k\ge t^{33}$, so $d_k=t^{33+o(1)}$ by the calendar condition of (1945). Let $q_n=2^{-8}(1-1/n)^2$. At every sufficiently large $n$ test

$$
 \limsup_{\rm ordered}\ 
 \sup_{\|a\|_1\le1}\big[D_F(2t)-q_n D_F(t)\big]_+
                \le t^{-274},\qquad F=\sum_i a_i W_i.             \tag{4}
$$

This is a finite Hermitian quadratic form at each cutoff. The level and mark are the same at both separations. Coefficients need not be known because the supremum precedes the limits. The particular numbers 33 and 274 are convenient slack in $g>32$ and $B>8+8g$.

Apply (4) to the normalized combination approximating $X_{\rm bare}$ and use the seminorm error on both sides. The contribution to the square root from the additive tolerance is at most $t^{132+o(1)}t^{-137}$, and the array error at most $t^{-33/8+o(1)}$. Consequently $u_n=t^4\sqrt{D_X(t)}$ satisfies

$$
 u_{n+1}\le(1-1/n)u_n+O(2^{-n/16}).
$$

Multiplying by $n$ and summing gives $u_n=O(1/n)$. By (1) and monotonicity of $C$, this implies $t^8 C(t)\to0$ at all real times, enough for (2228) to exclude positive probability of gapless phases.

**One fixed mesh.** Alternatively, on the aligned geometries of Theorem 539 require (4) for every mark of modulus at most one of the reference level-$j$ links in a physical radius $A\log t$, with $j$ fixed sufficiently late. Choose $A$ large enough that the mean TV error (1126) for a fixed chamber with this buffer is $O(t^{-276})$, including fixed endpoint enlargements. To see sufficiency, for a normalized bounded bare combination use its conditional mean given these links. Given also the remote bare mark and its local readings, its conditional mean changes in mean absolute value by at most four times the TV error, by inserting the common kernel in (1126) and averaging back. Replace the two marks successively. Translation and reflection covariance of this reference sampling give translated and reflected versions of the same conditional mean. Each of the six pairings changes by $O(t^{-276})$. The resulting (4), with a constant in the tolerance, gives the same recursion. The reference transitions can differ from those used to form $W_i$. This use only needs the latter as bounded functions of bare links in a fixed chamber.

### A relative test on one fixed grid

The preceding fixed-grid comparison also works for unit shifts. It allows a purely relative version with an additive floor. Assume the unit-shift continuum and local-net inputs above and (1126) for the same geometry and calibration. At dyadic $t=2^n$, use all bounded marks supported in the level-$j$ box of radius $r=A\log t$, $A$ chosen so the error from (1126) is $O(t^{-420})$. Take $s=s(t)$ dyadic, $8r\le s\le t/2$. Define

$$
 G_j(t,s)=\limsup_{\rm ordered}\ 
 \sup_{\|F\|_\infty\le1}
 \frac{U_F(t)}{U_F(s)+t^{-412}} .
$$

If there is a constant $0<\beta<1$ such that eventually

$$
                  G_j(t,s)\le\beta(s/t)^{10},                     \tag{5}
$$

then the same phasewise conclusion follows. For example $s=t/2$ only requires comparing the ratio with a fixed number strictly below $1/1024$. Taking $s$ the first dyadic above $8r$ allows the baseline comparison to be made at logarithmic distance.

To verify this, use the first $k$ with $d_k\ge t^{50}$. Approximate the bare shear up to its constant by the combination of $W_i$ from (2). Its supremum is at most $M=t^{200+o(1)}$. Use the same conditional mean of the normalized combination at both distances. Its shifted pairings differ from the bare ones by $O(t^{-420})$ even at $s$, by the separation margin. Taking square roots and multiplying by $M$ costs $O(t^{-10+o(1)})$ in comparison errors. The floor contributes at most $\sqrt\beta\, (s/t)^5 t^{-6+o(1)}$ to the unscaled square root. Since the array errors are $O(t^{-50/8+o(1)})$, in the ordered limits the quantities $v(t)=t^5\sqrt{U_X(t)}$ satisfy
$$
                     v(t)\le\sqrt\beta\,v(s(t))+O(t^{-1/2}).
$$
Induction bounds $v$ on the dyadic grid. Taking upper limits and using $s(t)\to\infty$ forces $v\to0$. Intermediate times follow by monotonicity of $U_X$. Equation (5) is an open infrared estimate. The fixed numerical threshold hides a stringent demand on rare marked events because the stabilizing floor is very small.

## Attempt to derive the contraction

The unshifted transfer sum is convex, but that does not determine the sign of (4). A spectral control with an exact scale-invariant shear two-point function $C(t)=c t^{-8}$ from $d\rho_2=ds$ in (294) gives $D_X(2t)=2^{-8}D_X(t)$. Thus even perfect scaling at dimension four misses the strict deficit in (4). In the unit-shift version the same spectral control gives $U_X(t)=c_1 t^{-10}+O(t^{-12})$, $c_1>0$. After the momentum substitution $p=k/t$, the multiplier is $|k|^2/(2t^2)+O(|k|^4/t^4)$ with integrable remainder against the exponentially damped scaled measure. Hence its dyadic unit-shift ratio approaches $1/1024$. A finite test cannot replace the asymptotic deficit. A positive measure $d\rho_2=s^{1/2}ds$ instead gives $C(t)=c't^{-9}$ and beats the contraction for large $n$ despite support down to zero. Both follow by rescaling $p,s$ in (294). These are controls on spectral inequalities. Neither is asserted to implement the stress charges or to be Wilson theory. A proof must exploit more than the positive two-point representation.

[slab.py](../tests/slab.py) checks an exact three-state transfer, the shift sign and the exponents, with perturbations. Searches covered both notebooks and shifted-boundary work including [Giusti and Pepe](https://arxiv.org/abs/1311.1012), who study thermal entropy with shifted boundaries. That method does not enter the proof. No claim of novelty or formal verification.

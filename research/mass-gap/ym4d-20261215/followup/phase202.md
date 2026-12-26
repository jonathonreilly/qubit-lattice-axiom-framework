# TP202. Which thermal phases and which nonconstant signals?

26 December 2026 UTC. Working results for ordinary isotropic pure four-dimensional Wilson SU(2), probability Haar, action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$, integrated time links, both spatial half weights and the actual Perron value. Sections 1–2 give conditional phase and matching tests. Section 3 gives an adverse Wilson estimate on shrinking windows of couplings without assuming the heat saving.

## 1. Taking volume first

For each fixed inverse spacing $m$ and fixed $0<\beta<\infty$, use an unbounded sequence of even spatial sides $s=mL$. Suppose, at this fixed cutoff,
$$
 T\sim C\log L,\qquad \tau/T\to B>1,\qquad
 J=G(T)-G(\tau)+(\tau-T)G'(\tau)\le L^{\delta+o(1)},\quad 0\le\delta<3 .
$$
Here $C>0$, the times are physical and $G$ uses [GC202](cut202.md) conventions. Constants and the sufficiently large sizes can depend on the cutoff. Use one even mesh period $u$ minimizing the step-one curvature in $[T+2,T+3]$ (for $h>1/4$ instead use $[T+2+2h,T+3+6h]$, so the tents stay above $T+1$ and a center exists) and any ordinary local weak limit along these sizes. The following uses the row Markov and invariant-algebra inputs of [PH70 §1](phase70.md) and [CU52 §§1–3](continuum52.md) at each fixed coupling, including on the joint ergodic components.

On almost every such component the vacuum is simple and in physical units
$$
                     H|_{\Omega^\perp}\ge (3-\delta)/C.             \tag{1}
$$
The extra hypothesis here is the unbounded list at **each fixed cutoff**. This differs from requiring a bound on just one diagonal of simultaneous cutoff and volume growth. [SK170i](skew170i.md) and [TE181i](ends181i.md) already provide fixed-coupling positive-band detectors. The following checks directly what the one-sided test and Gaussian cut give, including selection.

**Proof.** Hold each local real invariant row polynomial fixed. The tent comparison and [GC202 (1)](cut202.md) still give GC202 (5) with constants allowed to depend on $h=1/m$. Thus the upward energy differences have vanishing weight on every closed interval strictly inside the claimed excluded open band. To identify them, map the upward differences to $x=e^{-h(f-d)}\in[0,1]$. Put all equal and downward contributions at $x=1$, using their original thermal input weights. For each fixed integer $l\ge0$ the resulting moment differs from the ordinary return at $lh$ by $o(1)$. Indeed in the downward sector its error against the exchanged upward weights is bounded by
$$
           \sup_{0\le x\le1} x^{u/h-l}(1-x^l)\longrightarrow0 .
$$
These returns converge by the selected local limit. Polynomials determine measures on $[0,1]$, so the limiting spectral measure has the open exclusion.

Disintegrate the ordinary local moments over jointly translation-ergodic components. Uniqueness identifies the spectral measure for this reading with the average of the component measures, including any zero energy. Positivity transfers the open exclusion to a common full-measure set for a countable uniformly dense collection of local invariant row polynomials (average ordinary polynomials over vertex gauges). Row cylinder density and PH70's conditional independence identify their closed span with the whole local reflected space on each selected phase. For a row vector fixed by the row contraction, its raw value is unchanged across a time step, by the squared difference identity and stationarity. CU52 identifies this invariant algebra with the joint translation invariants. Ergodicity gives simplicity. In a mixture a static sector can survive throughout.

If the right sides in (1) have a positive lower limit $g$ as $m\to\infty$, take phases as above and any common limit of one-point functions and reflected Gram functions at fixed physical separations with a total matched family. Then the centered norm inequality passes to finite linear combinations at fixed times by the Gram limit and hence to the completion. One can use the centered return at twice a delay, rounding by the actual mesh. Thus for $v>0$, $t\ge0$,
$$
 \|e^{-(t+v)H_{\rm lim}}\psi\|\le e^{-gv}\|e^{-tH_{\rm lim}}\psi\|,
                    \qquad\psi\perp\Omega .
$$
The later wait is taken after the limit. There is no small-overlap exception. This does not select an interacting match, prove nontriviality or extend the claim outside that completion. With the stronger doubled pressure of [FZ202 (3)](zeros202.md) one can instead use [FR62 (6)](force62.md) for every phase satisfying its exterior and reflection premises.

## 2. Look for one surviving reading without knowing the phase mean

In a fixed-cutoff limiting law as in §1 assume the same bound $H\ge g>0$ off the vacuum in almost every component. Use the conditional row transfer $R=e^{-H/m}$ there and write $A$ for the insertion of a real invariant cylinder $|G_0|\le1$ of temporal width $b$ lattice steps. The row Markov input represents it by the bilinear form of the two endpoint functions against $G_0$ and gives $\|A\|\le1$ by Cauchy. The reversed cylinder gives $A^*$. For integers $a,l$ both comparable to $m$, take the difference $F=(G_0-\tau_a G_0)/2$ in the width $b+a$ slab. Its insertion is $J_0=(A R^a-R^a A)/2$ in chronological order. Put
$$
 U=R^l(R^{b+a}+tJ_0)R^l,\quad
 d=(1+t)e^{-2lg/m}<1,\quad
 r=\max(\|(U-I)\Omega\|,\|(U^*-I)\Omega\|),
$$
with $0<t<1$ chosen to keep $1-d$ uniformly positive. Use a common cylinder on all phases at this cutoff. Let $Z_N^\pm$ be the **mixture** expectations of the product of $2N$ factors $1+tF$ and their alternating time reflections, with $l$ empty steps on either side of each slab. The signs denote the two starting orientations. Write $r_*$ for the essential supremum of $r$ over the phases. Then
$$
 \tfrac12\log(1+r_*^2)
 \le\liminf_{N\to\infty}\frac{\log\max_\pm Z_N^\pm}{2N}
 \le\limsup_{N\to\infty}\frac{\log\max_\pm Z_N^\pm}{2N}
 \le \frac{r_*^2}{1-d}.                                            \tag{2}
$$
Indeed the constant block of $U$ equals one. On $\Omega^\perp$ the compressed block has norm at most $d$ and the two off-diagonal blocks have norms at most $r$. Thus $\|U\|\le1+r^2/(1-d)$ by the largest eigenvalue of the symmetric two-by-two matrix with diagonal $1,d$ and off-diagonal $r$. In each phase the products give the vacuum moments of $(U^*U)^N$ and $(UU^*)^N$. Their maximum is at least $(1+r^2)^N$ by spectral Jensen. Average the two before taking the larger mixture value, losing at most a factor two. The $N$th-root limit of the moment of $1+r^2$ is its essential supremum. This proves (2).

In $r$ the two vectors are, up to signs, $t(I-R^a)R^l A^{(*)}\Omega/2$. On centered vectors $I-R^a$ lies between $1-e^{-ag/m}$ and one. Thus a uniform positive response in (2) finds a centered buffered signal in a positive-measure set of phases at each cutoff, however rare. A static sector cannot supply it. Take the ordinary thermodynamic limit for each finite train, then $N\to\infty$, then refine. These are repeated factors on one field. The result tests nontriviality of a bounded reading, with the construction and identification still needed. No interacting lower on (2) is proved.

## 3. An obstruction for four-dimensional scalar blocks

This separate calculation uses [M19.1](match19.md) at zero frequency, [SQ160i (2)](pressure160i.md), [AX158i §4](extend158i.md), [LS191 §2](scores191.md) and the axial reflection hypotheses of [CR201 §2](critic201.md). Write $p$ for the thermodynamic log pressure per site and $D_\beta(u)=p(\beta+u)+p(\beta-u)-2p(\beta)$, $B_0(\beta)=\liminf_{j\to\infty}j^2D_\beta(1/j)$. Use a stationary Wilson Gibbs law with axial site and bond reflections and reflection positivity. Let $a_x$ be one quarter of the sum of the 24 plaquette actions on the faces of the unit four-cube at $x$. For $Y_m$ the centered sum over $[0,m)^4\cap\mathbb Z^4$, set $F_m=\beta Y_m/m^2$ with earliest boundary on the reflection plane. Then
$$
 \|[F_m]\|^2 \le \beta^2 B_0(\beta)-\operatorname{Var}F_m,\qquad
 \liminf_{\beta,m\to\infty}\operatorname{Var} F_m\ \ge\ 9/2.        \tag{3}
$$
Uniformity is over those laws on the stated inputs. Moreover for every $0<\epsilon<1/24$ and $b\to\infty$,
$$
  \frac1W\int_b^{b+W}\beta^2 B_0(\beta)\,d\beta
          \le 9/2+o(1),\qquad b^{-1/24+\epsilon}\le W\le b .        \tag{4}
$$
Thus the reflected norm tends to zero outside sets of vanishing relative length on each such window, for any uniformly diverging choice of integer $m$. This covers the four-dimensional action block with its natural volume square-root normalization and its buffered versions. It does not settle a prescribed logarithmic tuning or nonlinear scalars.

**Proof of (3).** The pressure comparison in CR201 (5) holds also for rectangular blocks of unit cubes. Repeatedly double by axial reflection, using Cauchy against one, then pass to the ordinary pressure with the fixed boundary cost divided by volume. The independent-copy cosh bound then gives variance per cube at most $B_0$. A first time doubling of $Y_m$ adds precisely the covariance with its reflection to its variance per original block, giving the first part of (3). Variance per cube is nondecreasing in each integer length. Indeed sum equal layers in that direction. Each lag $j\ge1$ has nonnegative covariance by reflection about their midpoint (site or bond, assuming both reflection tests here), with coefficient $2(1-j/k)_+$ in variance divided by length $k$.

Here are details of the microscopic input for phases. For $h_p=1-\operatorname{Tr}U_p/2$ place one face strictly inside a side-three cube. Doubling the insertion $\exp(\beta h_p/2)$ across the exterior site planes repeats distinct faces. Majorize by inserting on **all** faces of the tiled box since $h_p\ge0$, then use the DLR boundary comparison. This gives
$$
       \log E e^{\beta h_p/2}\le 3^4[p(\beta/2)-p(\beta)]=O(1).
$$
The phase mean of $-a_x$ is a subgradient of $p$ by Jensen on a large box and the same boundary comparison. Hence $\beta E a_x\to9/2$ by the SQ160i asymptotic and real secants. These two facts give the inputs to the rooted Haar integration-by-parts proof in LS191 (4) for such phases. Specifically, fixed paths transport to a common root with errors vanishing in each finite moment. The local DLR identity gives the Gaussian recursion on finite curls, and the summed limiting second moment of the three-color scaled imaginary parts is nine since $|\operatorname{Im}P|^2=2h_p-h_p^2$. The curl projection has trace nine per site. The residual variances on the coordinate basis are nonnegative and sum to zero, as in LS191 §2. Consequently on each fixed box the limit of $\beta h_p$ is half the squared Gaussian curl field there, with convergence of second moments. Here the reflected block lower uses only this local limit. No uniform Gaussian approximation on growing boxes is assumed.

For the limiting Gaussian the integrated covariance of the action is $9/2$. For individual face-color entries the covariance of the half squares is half the squared projection entry, by Gaussian pairing. Summing over translations and all face indices gives half the projection trace per site by idempotence. Averaging over the four shifts with weight $1/4$ for each orientation leaves the sum unchanged. These covariances are absolutely summable. Thus Gaussian block variance divided by volume tends to $9/2$. Apply the monotonicity just proved at every fixed smaller side before sending that side to infinity. This gives (3).

**Proof of (4).** In the sense of measures on the large positive axis, M19.1 on equal even tori implies
$$
       \beta^2 p''\ge(9/2-C\beta^{-1/12}\log^C(2\beta))\,d\beta.
$$
Test on compact intervals before sending the side to infinity, so the size threshold in M19.1 is respected. With $f=p-(c-(9/2)\log\beta+\kappa/\beta)$, SQ160i (2) gives $|f|\le C_\eta b^{-2+\eta}$ on $[b/2,3b]$, while the preceding lower gives $f''\ge-C_\eta b^{-2-1/12+\eta}\,d\beta$. Add the compensating quadratic locally and use both secants at distance $b^{1/24}$ to get $|f'_\pm|\le C_\eta b^{-2-1/24+\eta}$ throughout $[b,2b]$. Integration by parts including possible endpoint atoms gives
$$
 \int_{[b,b+W]}\beta^2\,dp'(\beta)
      =(9/2)W+O_\eta(W/b+b^{-1/24+\eta}).
$$
The triangular averages defining $B_0$ integrate to at most this measure by Fatou, since the kernels have unit mass and the continuous weight is $\beta^2$. Take $\eta<\epsilon$. This proves (4). The nonnegative excess in (3) is therefore small in measure uniformly over the indicated windows, by the uniform lower there. This argument does not differentiate the pressure remainder twice as a pointwise asymptotic.

**Checks and decision.** [Finite checks](phase202.py) exercise a nonsymmetric insertion, thin phase weights and a static multiplier. The Gaussian control with covariance $r^{\|x\|_1}$, $0<r<1$, has susceptibility $c^4$, $c=(1+r)/(1-r)$. Its centered cube sum divided by $m^2 c^2$ has variance $a^4$ and adjacent reflected squared norm $a^3 r(1-r^m)^2/[m(1-r^2)]$ where $a=1-2r(1-r^m)/[m(1-r^2)]$, by geometric sums. This retains a signal at $r=e^{-g/m}$ and loses it at fixed $r$. Negative $r$ reverses the reflection sign. This is a control only. Pursue the interacting one-sided upper and the column lower on a common sequence. Give priority to readings beyond unsmeared action sums for matching, unless the specified tuning has excess pressure response. Same-lineage checks only.

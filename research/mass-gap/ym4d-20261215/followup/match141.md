# WM141. A fixed Wilson signal and a gap test on the ordered field hierarchy

21 December 2026 UTC. Working argument conditional on the specified OpenAI Wilson construction. No Lean replay, independent verification, empirical input or framework premise. The dynamical upper in §3 is open.

## 1. One family and one physical scale

Use the fundamental two-dimensional representation of SU(2), probability Haar, four isotropic directions and weight $\exp[-\beta\sum_p(1-\operatorname{ReTr}U_p/2)]$. Use **one** family in [the 4 November existence comparator][proof]. Denote its inverse mesh by $m=m_N$, physical period by $L=L_p$, and side in links by $s=mL$. Use the actual $\beta(N,p)$ even for the auxiliary transfer boxes at that pair of indices. The action, unit and insertion conventions are in [WilsonLattice][lat], [LatticeFields][fields] and [the native bridge][bridge]. The [calendar][calendar] has $4\mid L$, even though the inverse mesh can be odd. The logarithmic slope is in Wilson action units. No identification of a family from its slope is used.

The order below is $N\to\infty$ at each fixed $p$, then $p\to\infty$, possibly extracting an increasing sequence of periods. All times and separations in a given return stay fixed in these limits. Use the following inputs of [Construction.Realizes][run].

* One list of microscopic coordinates at each grade, linear at each cutoff, fixed finite stencils, gauge invariance, translation covariance and eventual exact conjugate reflection by a fixed token. The spatial reflection used in §3 holds for the native family by [Family.rotated and reality][rot] and [Register.token_adjoint][reg]. The two identities use the calibrated terminal map at $N\ge\mathrm{ref}(d)$ and the signed action on its initial cylinder. The abstract time-reflection clause alone would not supply spatial reflection.
* [FixedPointReturns.fixedPeriod][fixed] and the outer pointwise clause on separated configurations. In the proof [rows and outer][rows] use the full-mesh cluster on each period and comparison on a compact set inside the eventual period patch. Thus one may round sites with vanishing physical error, including sites of equal time at distinct positions. A fixed product may use arbitrarily large finite amplitudes. No coincident-point bound is assumed.
* Every increasing sequence of periods has a further extraction giving such a hierarchy. Use its [full support, character continuity, mixture and TraceTest][corr], [surjectivity at each grade][quot] and [two-cluster train law and signature separation][train]. The [train proof][trainproof] first takes the expectation of a ground product, then evaluates its characters multiplicatively. The [adjoint identity][adj] implements conjugation of a whole separated word. The selected centered trace has two-point function at times $\pm r/2$ asymptotic to $[3\dim\mathfrak g/\pi^4]r^{-8}\log^{-2}(1/r)$ by [publicTrace][trace] on its positive-amplitude and short-distance inputs. The selection and the trace's microscopic representative may depend on the extraction.
* Only §4 uses the [ordered tube, growth and tempered boundary][recon] for the selected Wightman theory, label coverage and [W1–W2][wight]. These are substantive inputs. The source's W0 includes a phasewise uniqueness clause. The argument below does not appeal to that clause to eliminate invariant vectors.

Let $v$ range over the **fixed coordinate basis at grade four** of the raw system, before any extraction. Write $A_v$ for the lattice insertion and $A_v^\sharp$ for its reflected conjugate token. At zero spatial coordinate put
$$
 c_v[l]= E_{N,p}\,A_v^\sharp(0)A_v(l),\qquad
 Q_v(l,h)= c_v[l]-2c_v[l+h]+c_v[l+2h].
$$
Write $c_v(t)$ for a limiting return at physical distance $t>0$ along a specified hierarchy. Then, **without any heat hypothesis**,
$$
 \boxed{\quad
 0<\liminf_{p\to\infty}\lim_{N\to\infty}\sum_v Q_v(m,m)
 \le\limsup_{p\to\infty}\lim_{N\to\infty}\sum_v Q_v(m,m)<\infty .
 \quad}                                                         \tag{1}
$$
Only sufficiently large periods matter. This is a finite list of unselected ordinary Wilson correlations at physical separations $1,2,3$. It uses neither a positivity gate nor an optimizer. The lower constant is not evaluated.

## 2. From the selected short-distance law to (1)

Use the ordinary positive transfer $R$ with both spatial half weights, integrated temporal links, gauge projection and this cube's own Perron divisor. Write $Z=\operatorname{Tr}R^s$. For each insertion take a slab of even width $w$ centered on its site with both boundaries outside the stencil. Use its marked kernel $A$ divided by the same top to power $w$. For $w<l<s-w$, in an orthonormal eigenbasis of $R$,
$$
 c_v[l]=Z^{-1}\operatorname{Tr}R^{s-l-w}A^*R^{l-w}A
       =Z^{-1}\sum_{i,j}r_i^{s-l-w}r_j^{l-w}|A_{ji}|^2.            \tag{2}
$$
The formula applies to any linear combination on a common slab. Ignore zero eigenvalues. Each summand receives the multiplier $(1-(r_j/r_i)^h)^2$ in $Q$. Consequently $Q$ is a positive semidefinite quadratic form on the finite coefficient space, nondecreasing in $h$ while all three readings fit, and log convex in $l$ by Hölder. The same trace argument gives log convexity of the reflected return of any fixed word at large separations, allowing padding to put its sites on one side of the reflection plane.

Fix an extracted hierarchy. For a separated word $W$ let $f(t)$ be its unselected return $\langle(\Theta W)\tau_t W\rangle$ for large $t$, with $\Theta$ conjugate time reflection. It is nonnegative and convex by (2) on a whole slab and the fixed-configuration limits. Along integers it has a finite limit by the train law. Hence it has that limit along all real times, since a convex function bounded above at all large integers cannot increase there or between them. Applied to $W-\tau_bW$ the train law gives
$$
 \int|\sigma_\chi(W)-\sigma_\chi(\tau_b W)|^2\,d\mu(\chi)
       =\lim_{n\to\infty}[f(n)-2f(n+b)+f(n+2b)]=0.
$$
Here $\sigma_\chi$ is the phase signature and $\mu$ the phase measure. This uses translation invariance of the unselected returns, inherited from the lattice. Continuity and full support give time-translation invariance of each signature, even if the selected point has zero individual mass.

Lift the selected centered trace to a single linear combination $A$ of our grade-four tokens using the graded quotient. Set $W_r=A(0)A(r)$ and $D=W_r-W_{2r}$. At the selected character the short-distance law and translation invariance give $\sigma(W_{2r})/\sigma(W_r)\to 2^{-8}$. Fix a sufficiently small positive dyadic $r$. Then
$$
 \lim_{n\to\infty}\langle(\Theta D)\tau_nD\rangle
     =\int|\sigma_\chi(D)|^2\,d\mu(\chi)>0 .                        \tag{3}
$$
Choose **one fixed** large integer $n$ with the left return nonzero. At the cutoff round $r$ by an even number of steps $d$ with $d/m\to r$. Cut at $nm+d/2$. To its left the factor is $(\Theta D)A(nm)$ in lattice notation. To its right it is $A(nm+d)-A(nm+2d)$. Reflection Cauchy gives
$$
 |E[(\Theta D)\tau_{nm}D]|^2\le B_{n,d}\,Q_A(d,d).
$$
The left factor's reflected square $B_{n,d}$ uses only separated configurations of six tokens. In each term the original three sites lie strictly to one side with a fixed positive physical margin and are distinct. The reflected sites have the same property. The torus half-period contains them for large $p$, and $B_{n,d}$ stays bounded in the ordered limits. The other factor is exactly the displayed difference by reflection about the chosen plane. Thus $Q_A(d,d)$ has positive limit.

Increase the step from $d$ to $m$. Interpolate the start $d$ between $\lfloor d/2\rfloor$ and $m$ by log convexity of $Q_A(\cdot,m)$. The earlier value stays bounded and the exponent on $Q_A(m,m)$ tends to $(r/2)/(1-r/2)>0$. Hence $Q_A(m,m)$ has positive limit. If $a$ is its coefficient vector, $Q_A(m,m)\le\|a\|^2\sum_v Q_v(m,m)$ by positivity. A sequence of periods violating either side of (1) would have a further extraction as above, contradicting positivity or finite point returns. No uniform choice of the lifting coefficients, small $r$ or late $n$ across hierarchies entered this argument.

**A finite band before the limits.** Sum the weights on the right of (2) at $l=m$ over the basis, as a measure $\rho_{N,p}$ of $E=m\log(r_i/r_j)$. There are constants $0<e<K<\infty$ such that
$$
               \liminf_p\liminf_N \rho_{N,p}([e,K])>0 .            \tag{4}
$$
Indeed (1) tests $(1-e^{-E})^2$. On $0\le E<e$ its cost is at most $e^2\sum c_v[m]$. Above $K$ it costs at most $e^{-K/2}\sum c_v[\lfloor m/2\rfloor]$. For $E=-x<0$ compare with $\sum c_v[Tm]$ at a fixed integer $T>3$. The ratio is at most $x^2e^{-(T-3)x}\le4/(T-3)^2$. For every such $T$ the outer upper limit of this sum is at most that at $1$, since each extracted return is convex and bounded at large integers by the train law. Both fixed upper limits at $1$ and $1/2$ are finite by extraction. Choose $T,K$ large and $e$ small, then take the ordered limits. On the retained interval the multiplier is at most one. Equation (4) concerns a difference of energies on an ordinary circle. The two indices have the same flat charge by local gauge invariance. Neither need be the vacuum.

## 3. A quantitative comparison with neutral vacuum readings

Here is a separate **open** input sufficient to get a gap on the hierarchy. On an increasing sequence of prescribed periods and arbitrarily fine mesh indices at each such period suppose a row of this table holds at the actual $\beta(N,p)$, with one fixed finite $D>0$. Use the same row throughout.

| Finite test | Required sizes | Physical rate $g$ |
|---|---|---|
| [Two orientations (1)–(4)](orientation141.md), $r_{\rm or}=BC/A-1\le1/316$ | Even $1024\le M\le Dm$, one $M\times(2M)^3$ geometry for the two-copy test | $1/(100D)$ |
| [EC140 (1)](envelope140.md), neutral excess at time $n$ at most $4^{-9}$ | Even $8\le n\le Dm$, four sorted triples with sides $n,6n$ | $\log(4^9/7^6)/D$ |
| [OC140 (1)](ordinary140.md), full excess at time $M$ at most $1/625$ | $64\le M\le Dm$ on $(2M)^3$ | $1/(5D)$ |

In the first row $B,C$ are raw partition sums with electric signs averaged using the short and one long direction as time. $A$ is the corresponding sum on the $(2M)^4$ cube. The two orientations use the same coupling. Use [CR141 §§1–3](critic141.md) on the smaller of the ordinary and complementary-flux excesses at that cutoff, retaining that choice in the enlargement proof. The auxiliary signed sum never defines the field correlations. The conclusion below applies to any matched hierarchy extracted along these periods. At each fixed period one may pass to the good meshes since all finite point returns have full mesh limits. In [AP138](application138.md) the first finite calibration uses a different coupling choice and the conclusion goes through a spatial limit at each fixed cutoff. No equality of the two orders or calibrations is assumed.

We spell out the finite comparison to avoid multiplying a total variation error by unbounded field renormalizations. Compare the earlier [Q8](neutral8.md) and [dyadic comparison](dyadic8.md), which already gave qualitative matching on their inputs. Use [FX138 (2)–(4)](flux138.md) on CR141 §3's range $[N',2N']^3$ with $N'=4\lfloor s/4\rfloor$ in the first row, or EC140 §3 with $N'=2^j n\le s<2N'$ in the second. The first choice is $s$ itself on the stated calendar. In either case $N'/m\gtrsim L$ and the neutral and pressure estimates in those references hold in the whole range, including the two lengths used by FX138. For some $c>0$ and $\epsilon=e^{-cL}$ these give, uniformly on the good pairs,
$$
 \|R(P_0-\Pi_\Omega)\|\le e^{-g/m},\qquad
 \operatorname{Tr} P_0R^s-1=O(\epsilon^2).
$$
Here $P_0$ averages the eight spatial flat signs and $\Pi_\Omega$ projects onto the unit Perron vector. The eight charge traces at time $s$ are either $1,0,\ldots,0$ or all ones up to $O(\epsilon^2)$ errors. Indeed the estimates of FX138 at $N'$ extend to $s$ by monotonicity of powers and $1-r^s\le2(1-r^{N'})$. The alternative may vary with the pair. For OC140 the first alternative follows immediately from its full heat bound at the cube $s$.

Let $W$ be any fixed separated word including any fixed finite train. Write $I_a(W)$ for its twisted integral divided by the **ordinary** partition, $a\in\mathbb F_2^3$. Use the electric seam outside all marks. For the kernel $A_W$ of a slab of width $u$ padded by positive physical margins, $I_a(W)=\operatorname{Tr} S_a R^{s-u}A_W/Z$ where $S_a$ is the flat flip. Let $v(W)=\langle\Omega,A_W\Omega\rangle$. Then
$$
                I_0(W)=v(W)+O_W(\epsilon).                         \tag{5}
$$
The constants only require upper bounds on separated ordinary moments at fixed configurations, eventually along the extracted hierarchy. In particular they may depend on the fixed late times in a train.

For the neutral average, diagonal Cauchy on the excited neutral indices gives
$$
 \left|\frac Z8\sum_a I_a(W)-v(W)\right|
   \le (\operatorname{Tr} P_0 R^s-1)^{1/2}
        (\operatorname{Tr}R^{s-2u} A_W A_W^*)^{1/2}.
$$
The last trace is $Z$ times an ordinary reflected word on adjacent slabs, separated because of the margins. Also $|v(W)|$ is bounded by its square root. In the first alternative apply the same argument directly to the full trace, where $Z=1+O(\epsilon^2)$.

In the eight-level alternative $Z=8+O(\epsilon^2)$ and $I_a(1)=O(\epsilon^2)$ for $a\ne0$ by finite Fourier inversion. For each such $a$ choose a spatial direction $j$ so clearing bit $j$ leaves $a'\ne0$. On reading in $j$ the remaining twists are magnetic, with the same signs in every slice. The cleared bit, if present, puts a commuting unitary flip at closure. Write $J_j$ for reflected conjugation through a slab end and put $X=W(J_jW)$. Then
$$
       |I_a(W)|^2\le I_{a'}(1) I_{a'}(X),\qquad
       |I_{a'}(X)|^2\le I_0(X J_0 X).                              \tag{6}
$$
Indeed with magnetic transfer $T$, flip $V$ and marked kernel $B$ of width $b$, Cauchy in a common eigenbasis bounds $|\operatorname{Tr}VT^{s-b}B|^2$ by $\operatorname{Tr}T^s\operatorname{Tr}T^{s-2b}BB^*$. Divide by the square of the original partition. The electric seam is distant, and the tangential twists are unchanged by the $j$ reflection. Now read $X$ in the original time direction with $S_{a'}$ at closure and use the same inequality with ordinary transfer. Choose both margins strictly positive so all four images are separated and lie clear of the seams. This proves (6) and bounds every nonzero twisted reading by $O_W(\epsilon)$. Substitution gives (5) also in this alternative. This step does not drop the charged leaders by a bound on their raw insertions.

Two padded words separated by $k$ free time steps have connected Perron reading
$$
        \langle\Omega,A_U R^k(P_0-\Pi_\Omega) A_V\Omega\rangle .
$$
Each endpoint norm is bounded by retaining the Perron term of an ordinary separated reflected pair as above. The neutral restriction holds because every simultaneous flat sign is a vertex gauge on each contractible stencil, including transport through the slab. Pass (5) at fixed placements, then vary physical separations. The connected limiting reading decays at rate at least $g$. Taking the adjoint two-cluster train, every signature has variance zero. Continuity, full support and signature separation leave a **single character on this hierarchy**. In (2) the limiting correlations now also come from the vacuum leg and neutral excitations by (5). The positive signal (1) survives there. This argument does not compare different extractions.

## 4. A spectral test for every Wightman word

This removes the need for an extra assertion that a particular stress observable detects all low energies. Use the same hierarchy as §3. For two nonempty lists of physical field labels, in that order, let $G$ be the selected continued joint function minus the product of its two continued marginal functions. Fix real spatial positions. Use [PhaseSource][recon] and write $z$ for the complex times with strictly increasing imaginary parts. All field labels are covered by grades and their microscopic lifts. Time-translation invariance within a continued marginal follows first on purely imaginary times from §2, then throughout its tube by holomorphic uniqueness, applying the identity theorem successively on small polydisks. In particular its value is unchanged by a common real shift.

At every strictly ordered imaginary configuration $iy$, translating the second list by $i t$, $t>0$, gives
$$
            G(iy+i t\mathbf1_{\rm right})
                    =\int_{[g,\infty)} e^{-tE}\,d\nu_y(E) .         \tag{7}
$$
Here $\nu_y$ is a finite complex measure. Indeed take the two padded words with room for a positive gap at the given placement. The connected Perron reading in §3 has the corresponding complex spectral measure on $E=-m\log r$, of variation bounded by the product of the two endpoint norms. Include the original free steps in the measure. Zero eigenvalues contribute nothing. For any countable dense list of increments choose a diagonal reproducing the ordered limits of the finite lists, with the endpoint bounds. Extract weakly on the compactified half-line, dropping any mass at infinity. For $t>0$ the rounded additional powers converge uniformly to $e^{-tE}$ there. Continuity gives (7) for all $t>0$. All lengths in this argument are fixed before the extraction at which they are used.

For a Schwartz function $h$ on the real line let $\widehat h_+(E)=\int h(b)e^{ibE}\,db$ vanish on $[g,\infty)$. The function of a complex shift $b$ in (7) equals $\int e^{ibE}d\nu_y(E)$ throughout $\Im b>0$ by one-variable uniqueness. Take boundary values at real $b$ using finite variation and continuity at the original strictly ordered heights. Thus
$$
            \int h(b)G(z+b\mathbf1_{\rm right})\,db=0 .                \tag{8}
$$
Initially this holds at $z=iy$. The slice growth bounds are uniform in real times and spatial positions when the imaginary gaps have a fixed positive lower bound. Thus the integral is holomorphic on the tube and vanishes identically by the same polydisk argument. This step filters before real-time boundary passage.

Smear against a product of Schwartz tests in all spacetime variables. At positive ordered heights $r y$ move the $b$ integral onto the joint test in the joint term. The resulting test is Schwartz because the translated seminorms grow at most polynomially in $b$. For the product term shift invariance supplies just $\widehat h_+(0)$ and the two smearings separate. Now take $r\downarrow0$ by the **joint** boundary clause, then use the tensor clause, adjoints in reversed order on the left, and translation covariance on the right. The test integral converges in the Schwartz topology, so continuity lets the joint boundary distribution evaluate it by integrating the translated tensor values. Pure translations fix field labels. For arbitrary polynomial vacuum vectors $X,Y$, (8) becomes
$$
    \int h(b)\langle X,(e^{ibH}-\Pi_\Omega)Y\rangle\,db=0.
$$
The empty list is automatic by vacuum invariance. The cyclic domain is dense by W1. By using smooth compactly supported transforms in $(-\infty,g)$ and the spectral theorem one gets
$$
    1_{(-\infty,g)}(H)=\Pi_\Omega,\qquad
    \|e^{-tH}u\|\le e^{-gt}\|u\|\quad(t\ge0,\ u\perp\Omega).       \tag{9}
$$
The bound holds after any previous wait and normalization of a nonzero centered survivor. There is no assertion about extra Hilbert spaces appended to the cyclic reconstruction.

For clarity the centered space cannot be empty. Otherwise every real-time two-point boundary factors, so its connected ordered continuation vanishes. To see uniqueness here, at fixed increasing heights $y$ Fourier transform in the real coordinates with kernel $e^{-ix\cdot\xi}$. The transform $U_r$ of a connected pair at heights $ry$ solves $\partial_r U_r=-(y\cdot\xi_{\rm time})U_r$ by the Cauchy–Riemann equations. On compact frequency tests $e^{r y\cdot\xi_{\rm time}}U_r$ is constant. The zero tempered boundary makes that constant zero by equicontinuity of the convergent distributions. The one-point factors are constant in time, and joint vanishing follows from tensor tests by density. Slice growth justifies the distributional derivatives on compact subintervals of $r>0$ by interior Cauchy estimates. Continuity would give a zero second difference in (1), a contradiction.

In fact, let $d_0$ denote the lower limit in (1) and $B$ the outer upper limit of $\sum_v c_v[\lfloor m/2\rfloor]$ after the mesh limit. A passing rate must satisfy $d_0\le B e^{-g/2}$. Apply (2) on the Perron leg by (5), with increments $m$ and distance from $\lfloor m/2\rfloor$ to $m$. Only neutral excited states contribute, and the multiplier is at most one. Thus arbitrarily small physical sizes with unbounded claimed rate cannot pass on this family.

On any extraction the reflected coordinate correlations are nonincreasing on the positive axis by §2. Thus $0<d_0\le B<\infty$ even without a passing rate. Write $G_*=2\log(B/d_0)$ and, at each mesh, let $R(T)$ be the minimum of $r_{\rm or}$ in the first row over **all** even $1024\le M\le Tm$, a nonempty range eventually at any fixed $T>0$. Then the same actual comparator family satisfies
$$
 \liminf_{p\to\infty}\liminf_{N\to\infty} R(T)
 \ \ge\ \max\left\{\min\left(\frac1{5000},\frac{e^{-3.2-G_*T}}8\right),
 \min\left(\frac1{316},\frac1{8+7e^{3.771+G_*T}}\right)\right\}>0 .       \tag{10}
$$
If the lower limit were below one of the two minima choose $u>0$ strictly between them. On increasing periods with arbitrarily fine good meshes at each, choose a minimizing $M$. By [the orientation comparison (2)](orientation141.md) the chosen excess is at most $7u/(1-8u)$. In the first case bound this by $d=8u<1/625$ and set $k=3.2$. In the second take $d=7u/(1-8u)<1/44$ and $k=3.771$. Retain $\log(1/d)$ in the initial exponent in [CR141 §2](critic141.md). The corresponding losses $3.14(1+1/M)$ and $3.767(1+1/M)$ are below their respective $k$. Thus §3 here applies with $g=[\log(1/d)-k]/T>G_*$, impossible by (1) and (5). If $G_*T<\log44-3.771$, even equality $r_{\rm or}=1/316$ is excluded eventually in the stated order, by taking $d=1/44$. This lower is qualitative in its dependence on the field amplitudes. It does not refute the sufficient threshold at large fixed $T$.

## 5. Scope, controls and decision

The inference in (1) rests on the supplied trace law and its link to the other phases. For a scalar control take one visible state with $e^{-E}=1/2$. Its $Q(1,1)=1/8$ survives unchanged if one tensors with independent modes of $e^{-E_j}=1-2^{-j}$ and keeps the visible coordinate. The tensor product then has zero centered edge. A single omitted direction with positive weight $a$ and $e^{-E}=1-2^{-j}$, $j\ge2$, eventually dominates that coordinate after long waits however small $a>0$ is. A static independent factor yields an extra invariant. These controls test the signal inference outside the Wilson hierarchy. The heat criterion includes every neutral level, even one invisible to the fixed list. Also, without the spatial comparison a diagonal insertion can distinguish eight nearly persistent charges while all its separated moments remain bounded. Such an insertion fails (6) when the magnetic partition is small.

**Decision.** Test the first row at the actual family couplings on arbitrarily fine meshes of an increasing sequence of periods. Keep the four finite neutral traces as a separate option. Even one such sequence would give (9) on an extracted hierarchy. Use the ordinary one-shape option if its charged cost is controlled. Failure of any one sufficient criterion alone gives no gapless conclusion. The comparison neither identifies this order with the volume-first [AP138](application138.md) crossing nor proves uniqueness across different outer extractions. No positive physical gap has been established without the seed.

**Sources and checks.** OpenAI's [existence proof][proof] uses a single run before volume requests. It passes the point-return, quotient, trace, phase and reconstruction clauses to each chosen hierarchy. The linked files are from source revision c1bb5a5566b2bad9d593980d470439f815895317. The arguments here use their stated mathematical content as hypotheses. The transitive proof and formal build have not been audited here. Compared [Q8](neutral8.md), [X8](twisted8.md), [TD30](tensor30.md), [FX138](flux138.md) and [CC139](crossing139.md). Searches of main and open pull requests for Wilson phase concentration, Wilson train spectral support and Wightman two-point transfer yielded no further input. [Rational checks](match141.py) test (2), the last-site isolation, the phase average, charge comparisons, late waits and adverse spectra. They do not evaluate Wilson integrals.

[proof]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/Comparators/Existence/Solution.lean
[run]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Existence.lean
[lat]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/WilsonLattice.lean
[fields]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/LatticeFields.lean
[bridge]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/WilsonProof/WilsonBridge.lean
[rot]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Source/Construction.lean
[reg]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Euclid/Register.lean
[fixed]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/FiniteVolume.lean
[rows]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/Solution/PointReturns.lean
[corr]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean
[quot]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/Solution/Research/IssuedBridge/FieldQuotient.lean
[train]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Phases.lean
[trainproof]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/WilsonProof/NativeSupport/IssuedBridge/OriginalTrainMoments.lean
[adj]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/WilsonProof/NativeSupport/IssuedBridge/OriginalAdjointTrain.lean
[trace]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/TraceBridge.lean
[recon]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/VacuumReconstruction.lean
[wight]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Wightman.lean
[calendar]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CutoffTrajectory.lean

# LP132. A finite range of one-link Gaussian readings at physical accuracy

21 December 2026 UTC. Working mathematics on [GE131 (5)](geometry131.md) and [PL131 §2](period131.md). No empirical or arithmetic premise. The estimate controls both discarded intervals relative to the actual heat, uniformly over the earlier pins. The upper endpoint has the required order under the single-link mixture hypothesis throughout the range of (3). A separate estimate in §4 also applies after all earlier harmonic successes.

## 1. The remaining integral

Use pure isotropic Wilson SU(2) in four dimensions, probability Haar and cost $\beta(1-\operatorname{ReTr}U_f/2)$ per face. Keep the temporal integrations, gauge projection and both spatial half weights. Let $K_j=R^j$ with the actual Perron divisor in $R$, $Z_j=\operatorname{Tr}K_j$, $g=\log Z_{2p}$ and $p\ge4$ even. One may instead insert the flat center projection in every $K_j$, by separate uniform sign averages before weighting. At even spatial side $s\ge4$ use the two raw rows at distance $p$ with laws
$$
 F=K_p(x,y)^2/Z_{2p},\qquad Q=K_p(x,y)K_{2p}(x,y)/Z_{3p},
 \qquad H=Q_X\otimes Q_Y .
$$
Apply GE131 (5) before coding at $k=3p$, hence with zero coding error. Read the $N=3s^3$ links of $X$ then those of $Y$ in fixed orders. On each exact strict prefix under $Q$ let $f$ be the conditional density of the next link $x$ and $h$ its forecast under $F$ or $H$ on that prefix. Omit $H$ in the first row only. The chain rule gives
$$
 g\le D_*=\sum_{3N}E_Q D(f\Vert h)
          =D(Q\Vert F)+D(Q\Vert H)\le3g.                           \tag{1}
$$
The two first-row laws $Q_X,F_X$ generally differ.

With $x\sim f$, $Z$ an independent standard four-vector Gaussian and $Y_u=\sqrt u\,x+Z$, let
$$
 b_u=E_f[x\mid Y_u]-E_h[x\mid Y_u],\qquad
 W(U)=\tfrac12\sum_{3N}E_Q\int_{1/8}^{U} E_{f,Z}|b_u|^2\,du .
$$
Here $E_Q$ averages the actual prefix. Set $B=1+6\beta$, $0<\delta\le e^{-1}$ and
$$
 L=\log(e/\delta),\quad R_0=\operatorname{arcosh}(1+L/B),\qquad
 \Lambda=L/R_0+\sqrt{BL}\log(eL).
$$
For every $u\ge C B$, pointwise in the prefix,
$$
 \boxed{\quad E_{f,Z}|b_u|^2\le C\Lambda^2 u^{-2}[D(f\Vert h)+\delta].
 \qquad
 \tfrac34 D_*-C N\delta\le W(U)\le D_*
 \quad(U\ge C_0\Lambda^2).\quad}                                   \tag{2}
$$
Constants are absolute with $C_0$ sufficiently large. Only the current link gets a Gaussian observation. The entire previous history is kept, including all of $X$ in the $Q,F$ forecasts during the second row. The $H$ forecast then uses the $Y$ prefix alone.

**Physical test.** In [SP132 (1)](single132.md) put $t=2p/m$ and fix $d>0$. With $\delta=e^{-dt}$ one may use
$$
 U=C_d\left[\frac{t^2}{\log^2(1+t/B)}
                + B t\log^2 t\right] .                            \tag{3}
$$
At fixed $B$ or for $B\le\sqrt t$ this is $O_d(t^2/\log^2t)$.
The second term can be absorbed in the first as $t/B\gtrsim\log^4 t$. Take the spatial limit first. With ordinary transfers a bound $\limsup_s W(U)/s^3\le e^{-d t+o(t)}$ at the chosen periods would give the centered edge $d$ on SP132's phase and refinement inputs. Round up to multiples of four if selecting the periods afresh. For [WH129 (1)–(3)](whole129.md) take $\delta=s^{-6}$ with the projection and test $W(U)=o(s)$ at $2p\sim C_*m\log(s/m)$ for edge $2/C_*$. Both integral estimates, the interacting total identification and vacuum uniqueness on that target remain open.

## 2. Relative Fisher bound for any two forecasts

Conditioning on all remaining links and seam signs gives the normalized density
$\phi_b(x)=e^{b\cdot x}/\int e^{b\cdot z}\,dz$ on $S^3$, $|b|\le 6\beta$, by the six incident plaquettes. Integrating with the respective conditional mixing laws gives positive mixtures $f,h$ of these kernels even at unusual prefixes. We prove
$$
 \int f|\nabla\log(f/h)|^2\le C\Lambda^2 [D(f\Vert h)+\delta] .      \tag{4}
$$

Write $M=(f+h)/2,\ G=f-h,\ A=\int G^2/M\le4D(f\Vert h)$ by the square-root distance bound. Work along any of the three orthonormal left quaternion fields $Jx$, $J^2=-I$. For $x\sim\phi_b$, $b\cdot Jx$ has moment generating function at most $e^{B v^2/2}$ at argument $v$. Indeed the tilted parameter has norm $|b|\sqrt{1+v^2}$ and the log normalizer is 1-Lipschitz in the radius. The same bound holds for the derivative $\partial\log M$ under $M$, by averaging conditionally. It also holds under either separate density for its own score.

Consider the entire Hilbert-valued function
$$
 A_z(x)=G(e^{zJ}x)/\sqrt{M(x)},\qquad z=a+iy.
$$
Use the real normalizers in the extension. Then $|G(e^{zJ}x)|\le 2e^{B(\cosh y-1)} M(e^{aJ}x)$. The real change of variables and Jensen in the posterior of $b$ give
$$
 \frac{M(x)}{M(e^{-aJ}x)}\le e^{Ba^2/2+\sin(a)\partial\log M(x)} .
$$
Thus $\int M(e^{aJ}x)^2/M(x)\,dx\le e^{B a^2}$ by the score moment bound. This gives $\log\|A_z\|_2\le C L$ for $|z|\le R_0$, since $BR_0^2\le2L$. On the real diameter use Hölder with $0<\theta\le1$ on $G^2/M^2\le4$ against this ratio in measure $M$. It gives
$$
 \|A_a\|_2^2\le A^{1-\theta}4^\theta e^{B a^2/2+B a^2/(2\theta)} .
$$
Taking $\theta=\min(1,|a|\sqrt{B/L})$ and using continuity at zero bounds $\log(\|A_a\|_2/\sqrt{A+\delta})$ by $C\sqrt{BL}|a|$ on the diameter.

For clarity, bound the same log on the upper half disc by the sum of $CL$ times the harmonic measure of its arc and the upper half-plane Poisson extension of $C\sqrt{BL}|a|1_{|a|\le R_0}$. This follows by the maximum principle on scalar pairings against unit vectors, then taking the supremum. The arc measure is $(2/\pi)\arg((R_0+z)/(R_0-z))$, bounded by $Cy/R_0$ for $|z|\le R_0/2$. Integrating the Poisson kernel there gives at most $C\sqrt{BL}(|a|+y\log(1+R_0/y))$ for the other term, by splitting $|a'|\le |a|+|a'-a|$. Reflect below the axis. At $|z|\le c/\Lambda$ the sum is bounded absolutely since $R_0\Lambda\le C L\log(eL)$. Cauchy now yields
$$
                   \int |\partial G|^2/M\le C\Lambda^2(A+\delta). \tag{5}
$$

We record the tail bookkeeping used twice. For probability densities $P,Q$, $0\le w\le1$, $T\ge0$ and $E_Q e^{T/C}\le C$,
$$
 E_P wT\le C'\{L E_Pw+D(P\Vert Q)+\delta\}.                        \tag{6}
$$
Truncate at $C''L$ and apply the entropy inequality to $(T-C''L)_+/(2C)$. Its exponential moment under $Q$ is at most $1+C\exp[-C''L/(2C)]$. This proves (6).

Where $1/2\le f/h\le2$, differentiating the ratio in terms of $G/M$ bounds the integrand of (4) by $C(|\partial G|^2/M+(G/M)^2 M|\partial\log M|^2)$ in each direction. Use (5) and (6) with $P=Q=M$, $w=(G/M)^2/4$, $T=|\partial\log M|^2/B$. On the complement the $f$-mass is at most $CA$. Apply (6) with $P=f$, $Q$ equal to each density in turn, $w$ that indicator and $T=|\partial\log Q|^2/B$. The score moment bounds justify all these uses. Since $\Lambda^2\ge BL$, this proves (4), including the small-denominator region.

## 3. From tangential scores to four-coordinate forecasts

The radius $r=|Y_u|$ has the same law for every input. At a fixed radius the observation direction $y$ has kernel $\phi_{\kappa x}(y)$, $\kappa=\sqrt u\,r$. Write $P,Q'$ for the output direction densities from $f,h$. They are mixtures of rotations of the input densities, since the kernel is central convolution on unit quaternions. In particular (4) applies to $P,Q'$ with the original $B$, and $D(P\Vert Q')\le D=D(f\Vert h)$.

For $\kappa\ge 2B$, the tangential part of $b_u$ equals $\kappa^{-1}\nabla_y\log(P/Q')$ and has the desired bound with $\kappa^{-2}$ in place of $u^{-2}$. The radial part requires a separate estimate. Let $w(y)$ be the minimum of one and the relative entropy of the two **input** posteriors at $y$ in the same order. Then $E_P w\le D$. By Cauchy on the two square roots and their difference,
$$
 |y\cdot b_u|^2\le C w(y)\sum_{j=f,h}E_j[(1-y\cdot x)^2\mid y].
$$
With the mixing label $b$ also given, $x$ has law $\phi_{\kappa y+b}$. Hence
$$
 \kappa^2 E[(1-y\cdot x)^2\mid y,b]\le C(1+|\Pi_y b|^2),            \tag{7}
$$
where $\Pi_y$ projects onto $y^\perp$. Indeed the maximizing direction is within $C|\Pi_y b|/\kappa$ of $y$, and the fourth chord moment about it is $O(\kappa^{-2})$. Use $|\Pi_y b|\le\kappa$ for the shifted fourth power. The moment bound follows by integrating $e^{-\ell v}\sqrt{v(2-v)}$ on $[0,2]$ with $v$ the loss of dot product from one and $\ell=|\kappa y+b|\ge\kappa/2$. It also gives a uniform exponential moment for a small multiple of $\ell v$.

Under either forward law, $|\Pi_y b|^2/B$ has bounded exponential moment at a fixed positive argument. Use $|\Pi_y b|\le|\Pi_x b|+2B|x-y|$, the three original score tails at fixed $b$ and the last exponential bound with $\ell=\kappa$. Jensen preserves this for the conditional expectation given $y$. Apply (6) under $P$ using the two separate reference laws $P,Q'$ for these conditional moments. This bounds the radial contribution by $CB(L D+\delta)/\kappa^2$. On $r\ge\sqrt u/2$ this proves the required estimate for $u\ge4B$. On the remaining radii, of probability $O(e^{-cu})$, conditional Pinsker gives $E_P|b_u|^2\le 2 D$ after averaging directions, for every radius. This proves the first bound of (2).

For completeness the output divergence $D_u$ satisfies $D'_u=E_{f,Z}|b_u|^2/2$. This is the Gaussian identity of [Sergio Verdú](https://doi.org/10.1109/TIT.2010.2050800). Scale the observation to $x+Z/\sqrt u$. Differentiating the divergence for two densities following the heat equation at variance $1/u$ and integrating by parts gives minus half their relative Fisher information per unit variance. Their score difference is $u b_u$. Gaussian tails justify the integrations. Data processing and lower semicontinuity under the weak noiseless limit give $D_\infty=D$, while $D_0=0$ by the common Gaussian law and continuity for bounded inputs. Conditional Pinsker as above costs at most $D/8$ through precision $1/8$. The remaining tail above $U$ costs $C\Lambda^2(D+\delta)/U$. Sum under the common history distribution to obtain (2).

## 4. Costly terms in the earlier survivor test

Return to [PL131 (1)](period131.md) at period $2p$. Use **its** forecast pair $f,h$ and exact normalized prior survivor law $Q_{i-1}$, different from the longer circle in (1). Smooth the fresh forecasts only by $e^{v\Delta}$ on the unit three-sphere. This preserves the mixture hypothesis by convolution with random rotations. Form $M,G$ as in §2 from these smoothed densities and set $d=G/(2M)$. Write
$$
 C_i(v)= E_{Q_{i-1}}\int M(1-d^2),\qquad w_i(v)=-\log C_i(v).
$$
Then
$$
 0\le -w_i'(v)\le C \min\{\Lambda^2(w_i(v)+\delta),\, B(1+w_i(v))\}. \tag{8}
$$
Indeed differentiation and integration by parts on the compact group give $C_i'=2 E\int M|\nabla d|^2$. The law outside the integral is fixed. By (5) and the $M$ score bound (6) this is at most $C\Lambda^2(1-C_i+\delta)$. This suffices for the first estimate if $w_i\le1$. For every $w_i$, use
$\nabla d=(1-d^2)\nabla\log(f_v/h_v)/2$.
The probability with density $M(1-d^2)/C_i$ over prefix and fresh Haar link is dominated by $2/C_i$ times either corresponding probability with the smoothed forecast. Thus the expected squared score of either forecast under this tilt is at most $CB(1+w_i)$ by the exponential moment and Jensen. This proves the second estimate and covers $w_i>1$ in the first.

Consequently $\sum_i w_i(c/\Lambda^2)\ge\frac12\sum_i w_i(0)-N\delta$ at small absolute $c$. Moreover, each term with $w_i(0)\ge1$ still retains at least half its price at the larger time $c/B$, by integrating the inequality for $1+w_i$. This includes exponentially small average survival. The estimate does not replace the earlier survivor laws by those of the new smoothed experiment and does not make their sampling cheap. For example the exact rejection construction of PL131 §3 through $i-1$ still costs $O(B^{3/2}N^2/r_{i-1})$ expected original posterior calls, with $r_{i-1}$ the original prefix mass. Conditional on a sampled prefix, one may propose from the smoothed mixture $M$ and generate labels as there with an additional independent rotation in each trial. The same bound $C B^{3/2}$ on the component densities holds. Two fresh accepted signs disagree with probability $(1-d^2)/2$ given the proposal. Estimating $C_i(v)$ to relative error $z$ by this Bernoulli event costs $O(1/(\eta z^2 C_i(v)))$ independent prefix experiments at failure probability $\eta$.

## 5. A counterexample below (3)

The order $t^2/\log^2(1+t/B)$ is necessary **for this uniform mixture argument**, whenever $B\ge2$ and $B\lesssim t/\log^4t$. On $S^3$ put $Z_k(x)=\operatorname{Re}[(x_1+ix_2)^k]$ for positive integer $k$. Use $h=1$ and mix $\phi_{b}$ with $b=(B/2)a$ and density $1+Z_k(a)$ on the direction $a$. Then $f=1+c_k(B/2)Z_k$ where $c_k(v)$ is the multiplier of $\phi_{v a}$ convolution. In fact
$$
 c_k(v)=E\frac{(v/2)^k}{(J+2)\cdots(J+k+1)}
        \ge [v/(v+2k+2)]^k ,
 \qquad \Pr(J=j)\ \propto\ (v^2/4)^j/[j!(j+1)!] .
$$
Expand $\int e^{b\cdot x}dx=\sum_{j\ge0}(|b|^2/4)^j/[j!(j+1)!]$ by the semicircle density of a coordinate, then differentiate $k$ times by $\partial_1+i\partial_2$ and take real parts. For the lower use $E J(J+1)=v^2/4$ and Jensen on $(J+k+1)^{-k}$. For an upper, $\Delta Z_k=-k(k+2) Z_k$ by homogeneity and harmonicity in four dimensions. Integrate the Laplacian onto the kernel at a maximum of $Z_k$. Its first norm is at most $6v$, since the two terms $v^2(1-(a\cdot x)^2)$ and $-3v(a\cdot x)$ multiplying the kernel cancel on integration. Hence $c_k(v)\le6v/[k(k+2)]$.

Take $k=\lfloor c t/\log(1+t/B)\rfloor$ with $0<2c<d$. Eventually $4(k+1)\le t$, so $c_k(B/2)\ge e^{-ct}$. The input divergence is comparable to $c_k(B/2)^2/(k+1)$ by the bounded likelihood ratio and $\int Z_k^2=1/(2k+2)$ from uniform squared complex radius. In particular $D/\delta\to\infty$. At the output, conditioning on radius multiplies this harmonic by $c_k(\kappa)$. Thus $D_U/D\le C E\kappa^2/k^4=C(U^2+4U)/k^4\to0$ whenever $U=o(k^2)$. This failure persists even with the whole Gaussian interval down to zero. The mixtures are comparison forecasts. No claim is made that the Wilson history produces them.

## 6. Replication, controls and next test

Choose a uniform term of (1), a uniform $u$ on the interval, a fresh $Q$ history, the actual next link and independent noise. At the observed value generate two independent pairs of posterior draws from the two specified laws. Their differences have dot product of conditional mean $|b_u|^2$, bounded by four in absolute value. Repeating a single difference would add the two posterior variances. Multiply by $3N(U-1/8)/2$ before averaging. For absolute accuracy $a$ in $W/s^3$, $O(U^2/(\eta a^2))$ independent repetitions suffice at failure probability $\eta$ by Chebyshev. For a threshold test as in [GE131 §3](geometry131.md), choose also a uniform real coordinate and from a posterior draw $x$ generate a Bernoulli with probability $(1+x_j)/2$. The squared difference of the two conditional probabilities, averaged over these choices, is $W/[24N(U-1/8)]$. Thus its two separated hypotheses at scale $a/U$ cost $O((U/a)\log(2U/a)\log(2/\eta))$ ideal calls for $0<a\le1$, with the same hard cap and fresh histories per offer.

At a fixed prefix and observation propose the current link from $\phi_{\sqrt u Y_u}$, the remaining free links from Haar and signs from their independent priors. Accept by the full unnormalized Wilson weight. This uses at most $\exp(36\beta p s^3)$ proposals in expectation per call, uniformly even at a Gaussian outlier, by the action range on at most $3p$ slices. Count an exact spherical draw as one, obtainable from the one-dimensional tilted semicircle quantile and an independent transverse direction. The unconditioned draw has the same bound using Haar throughout. Resampling a rejected prefix, sign-posterior weights inserted twice, or sharing a posterior draw between the two factors changes the experiment.

For a binary product with one mode of fixed physical energy $E>0$ per physical spatial volume the ordinary heat density is $m^{-3}\log(1+e^{-Et})$. A massless comparison with one mode per physical volume and energy distribution $3r^2\,dr$ on $[0,1]$ instead has density of order $m^{-3}t^{-3}$ by substitution, already from $r\le1/t$ for the lower. At SP132 growth the former passes the heat target for $d<E$ and the latter fails for every $d>0$. One extra mode of energy zero or tending to zero changes total log heat by at most $\log2$. These are spectral controls only. The density cannot test an invisible factor without the phase and completion hypotheses.

**Next test.** Bound the remaining conditional mean differences on the true $3p$ histories in (2), retaining the first-row price. A shortcut taking the clean first harmonic or an arbitrarily smaller Gaussian interval fails in §5. The one-link estimate does not allow simultaneously softening the whole prefix. [Finite controls](lifts132.py) test the angular multiplier, radial contribution, independent pair requirement and spectral examples. No Wilson simulation or independent check.

## 7. Source steps

After [PL131 §4](period131.md), reread Levent Alpöge's [outline](https://alpo.ge/remark.pdf), p. 3 footnote 4 and p. 4 items 8–10, 12, 14–16. The proposed square-root multiplicity schedule, individual lift costs, divisibility, common Bessel period and further column estimate are separate steps. In the [November mirror][nov], Formalism/ThetaLiftIndependence/Statement.lean 10–45 retains all intermediate weights and the full denominator product. Under Development/AbelianVarietyTheory/Proofs, TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–41 assumes a tower and three rung laws and uses even length. DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 82–120 includes both normalization factors and two decay checks. Following its density input into PeriodLinearRelationDensityOfUnfoldingSteps.lean 69–79, 111–145 shows one finite linear combination of translated periods, separate Sobolev continuity, two successive spanning arguments on finite vectors, then the extension using the Harish-Chandra module premise. Here all conditional projections must be taken on one present reading and prefix before the two factors are averaged. No analogous arithmetic spanning premise is available.

Separately read the [December Alpöge–Anonymous–Claude source inventory](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), target table and build. In the [December mirror][dec], M71675.lean 18–48 has separate approximation and aggregate weighted constraints with a common finite family. M62381.lean 21–90 uses $0<\delta<1/2$, the rounded square root, shifted window and both ends of the prime range. The rounding comparison M94366.lean 10–45 invokes the absolute sum estimate M28970.lean 139–180 via M10965.lean. It uses a log-Lipschitz bound for the normalized profile, a relative displacement at most $3/\sqrt{x_0}$ and the sum of $\log p/p$ before reinstating shares between zero and one. M98999.lean 12–90 splits off the complementary tail before comparing the displaced profiles. In (2) both omitted intervals are paid per term before common summation. These are selected mirror readings only, without archive comparison or Lean replay. Targeted searches of main, open PRs and the literature for Wilson conditional Bernstein and Gaussian information estimates supplied no further Wilson bound used here.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P

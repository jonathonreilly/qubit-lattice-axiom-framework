> **Expert prompt · Jürg Fröhlich (imagined).** Win with a scale comparison derived from the Wilson measure that controls the *normalized* reflected stress states. A positive Laplace measure alone allows arbitrarily thin tails, a mass fit misses late crossovers, and summing direction changes may already cost the gap. First try to falsify the comparison. Then isolate what the action adds, keep the continuum limits in order, and price every loss against the actual spectral conclusion.

# H · One finite loss and the infrared spectrum

**ARGUED · choice of question.** Keep Clay, with the field identification made explicit. For each compact simple group seek a pure theory on four-space with the Wightman properties or reconstruction to them, unique vacuum, cyclic gauge-invariant local fields identified with the Yang–Mills curvature polynomials and covariant derivatives up to justified mixing, short-distance matching including stress and operator products, and a positive finite lower spectral edge above that vacuum. No need to postulate an isolated particle. My question is whether the theory can exclude a later, slower component after one large loss using *less* input than an estimate over every level. The useful change is to test spatial translations on one cut and charge the mass changes only while the loss is high. The comparison below proves equivalence for the integrated test and gives no strict weakening. No new account or paid resource is needed for these results.

**Predeclared falsifier.** Try to break a prospective uniform fractional saving on A ≤ d from positivity and kinematics alone, by making the low component take over at 2t. Look for A/d above 0.95 at d above 100, with a positive massive continuum too. Compare radiation, an exponentially thin tail and a continuum with a positive threshold. This is a numerical guide about the proposed saving, never a test of summability from a single crossing.

**Verdict · H is OPEN on the matched law.** No proof of bounded attenuation, positive edge, or gapless unbounded attenuation on such a phase. **PROVED in writing under the stated imports, awaiting check** are the uniform angle estimates (5)–(8), the sufficient level (10) and series price (12), a selected Wilson estimate for rare events (17)–(22) and the trimmed test (W1), and the full-space factor \(1/2\) in (23). The first missing dynamical estimate is on the positive part of (W). No unconditional stopping level for M follows.

## 1 · What was tested

**CHECKED · author's floating-point guide only.** [guide.py](ym4d-H-2540/guide.py), [output](ym4d-H-2540/guide1.log), finer midpoint grid. The masses below are square roots of the lower endpoints of flat \(ds\) densities. For the last two rows choose the coefficient of the light density so that the components are equal at 2. All the controls below refer to positive spin-two data, without a claim of Wilson realization.

| data | \(t\) | \(d\) | \(A/d\) |
|---|---:|---:|---:|
| radiation | 1 | 6.9315 | 0.4150 |
| \(e^{-1/s}ds\) | 4096 | 288.36 | 0.1649 |
| mass 1, no first atom | 512 | 515.13 | 0.00253 |
| mass 500 plus tiny radiation | 1 | 502.44 | 0.99055 |
| mass 500 plus tiny mass 1 continuum | 1 | 502.44 | 0.99037 |

**ARGUED.** Look for a quantity that sees how many different masses are contributing *at a single height*, before estimating a three-height angle. The two components can give a large angle even though each component changes very little in direction. A second issue is the cost of sampling in physical time. An arbitrarily abrupt switch need not be well sampled by a fixed net of local derivative tests.

**CITED · conventions throughout.** L is `.claude/science/physics-loops/ym4d-hard-route-20261030` (staged tip fc70cb538 with later rows per footer). Bare .md citations use L/library. P and P0 are next-plan-2533-astra63.md and next-plan-2533-astra63-check.md. N is `_releases/OpenAI-YM-20261104/lean/YangMills`, with .lean implicit. Use **one** group, run, MatchedRun, strictly increasing input period sequence, returned refinement and its own selected character throughout. The results with a detector apply for each such choice. In defining SU(2) use product Haar probability with density proportional to
\(\exp[-\beta\sum_p(1-\operatorname{Re}\operatorname{tr}U_p/2)]\)
over geometric plaquettes in one orientation. All continuum assertions below assume the November statements. See N/PerturbativeMatching:17–53, VolumeLimit:13–17, Existence:20–37, WilsonLattice:20–57, LatticeFields:49–83, CutoffTrajectory:28–39, CorrelationHierarchy:24–49,117–158,177–197, StressTensor:57–91, VacuumReconstruction:35–149 and Wightman:84–114,137–164,226–277. No construction verification.

**CHECKED inputs · P0:25–75,99–101,319–338, Opus 5.6 in row 2536.** Put time last and call it 0. Use \(W_{ij}=\partial_iT_{0j}-\partial_jT_{0i}\) for \(i<j\) spatial, with continued mixed stress \(iT^E_{0j}\). Thus the positive sum C is the **negative** Euclidean sum. Write \(f=\log C,\ \mu=-f',\ d=f(t)-f(2t),\ A=f(t)+f(3t)-2f(2t)\), all logs natural. With \(m=\sqrt{s}>0\), \(E=\sqrt{s+|p|^2}\),
\[
 C(t)=\int e^{-tE}\,d\nu,\qquad
 d\nu=s\,d\rho_2(s)\, |p|^4\,\frac{d^3p}{2E}.                     \tag{1}
\]
Here and below the energy measure means the pushforward as appropriate. See plan-2514-T-astra63.md:29–68, plan-2524-D-astra63.md:20–28,39–42, P:33–50,122–127. Conservation kills the rest time row. For momentum along axis 1 the two transverse shears acquire a factor of modulus \(|p|^2/m\) from the boost and curl. The trace and null longitudinal parts drop out. This uses no regularity of \(\rho_2\) in mass. The short-distance limit \(t^{10}C(t)\to Y_0>0\) uses N/ScalingLimits:94–114 with two spatial derivatives and the checked Maxwell contraction (P0:99–101). Hence a zero detector on this class is impossible. Independently, zero at even one positive time kills the positive measure, so the checked hole implication for *every* \(a>0\) would remove the entire positive spectrum, contradicting the centered trace amplitude in N/CorrelationHierarchy:191–196. No convention for \(0/0\) is required.

**CITED · consumer.** P:72–106 and P0:54–68 give \(d(t)/t\downarrow m_W=\inf\operatorname{supp}\nu\) and H iff d is bounded or \(m_W>0\). The checked full-space lower bound is \(m_W/8\) by next-plan-2524-astra63.md:398–453, P0:37–50. It needs the charge on all words, spectral support, locality, rotations, boosts and cyclicity. A full gap implies \(m_W\) at least that gap. I use this as a conditional theorem. I do not assume any density of vectors made by a single curl, or any bound on an excited-state field operator.


**Definition · target from P:55–60.** For \(k\in\mathbb Z_{\ge0}\) let \(h_k=\sup\{A(t)/d(t): t>0,\ 2^k\le d(t)<2^{k+1}\}\), with an empty supremum set to zero. H means \(\sum_k h_k<\infty\). All constants and choices below refer to the fixed phase. Each new written result is the author's, subject to the team's check. The primary target uses no sign from J or escape from M.

## 2 · A bound in which the entire motion on each mass shell is paid

**PROVED · under (1).** The following three quadratic readings at **one height** suffice. Write
\[
 S_j(t)=\int |p|^{2j}e^{-tE}\,d\nu,\quad j=-1,0,1,\qquad
 F=5S_{-1},\quad C=S_0.
\]
In particular \(S_{-1}\) is the transverse momentum density reading with the curl removed. Define
\[
 b=\frac{t^2 C}{F},\qquad g=\frac{t^2 S_1}{7 C},\qquad
 R=\left[g-1-b-\frac{4}{b}\right]_+ .                           \tag{2}
\]
The term \(4/b\) covers the entire contribution at fixed invariant mass. My unpaid quantity will be **only the positive excess** in (2). Its Wilson realization and a bound for exceptional sets are below. The following statements hold at every physical time. Use \(d\ell=dt/t\), and a dot for \(d/d\ell\).

After radial integration the common density for C is \(2\pi s(E^2-s)^{5/2}e^{-tE}\,dE\,d\rho_2\) on \(E>m\). The adjacent powers are \(3/2\) and \(7/2\), so all three readings are finite by the low-mass and polynomial bounds in plan-2514-T-astra63.md:53–68. One integration by parts in E on each orbit, with zero boundary terms, gives
\[
 F'=-t C,\qquad F(t)=\int_t^\infty uC(u)\,du,\qquad
 g=-t C'/C,\qquad b=-t F'/F .
\]
The tail identity uses \(F(\infty)=0\) by domination. Let \(\mathbb P_F\) be the probability proportional to \(|p|^{-2}e^{-tE}d\nu\), and let \(U=\operatorname{Var}_F(tE)\). Differentiating (dominate at half the time) gives the two identities
\[
             \dot b=b-U,\qquad U=b(g-1-b).                       \tag{3}
\]
Indeed logarithmically differentiating \(t^2 C/F\) also gives \(\dot b=b(2-g+b)\). In particular \(b/t\) decreases to \(m_W\). The energy measures for F and C have the same support infimum, since the change of weight is finite and positive almost everywhere. For F, bound the Laplace integral below using the positive measure in \([m_W,m_W+\epsilon]\) for every \(\epsilon>0\) and above by \(F(1)e^{-(t-1)m_W}\) for \(t\ge1\). This gives the limit of \(-\log F(t)/t\), hence also of its decreasing instantaneous slope \(-F'/F\) by averaging. The same argument applies to C.

**PROVED · independent algebra check via spatial moments.** In the F law write \(Z=t^2|p|^2\). By the definitions, \(\mathbb E_F Z=5b\), \(\mathbb E_F Z^2=35bg\). Integrating derivatives of \((E^2-s)^{7/2}\) and \(E(E^2-s)^{5/2}\) against the exponential gives
\[
 \mathbb E_F Z^2=7\mathbb E_F[tE Z]
       =7\mathbb E_F Z+35\mathbb E_F[(tE)^2].
\]
This recovers \(U=b(g-1-b)\) without differentiating a ratio, and \(\operatorname{Var}_F Z=10b^2+35b+35U\). The spatial variance already contains a quadratic term before counting U. A bound of the right order alone misses the subtraction.

**PROVED · sharp uniform bound on the conditional variance.** At fixed \(x=tm\) put \(y=t(E-m)\). The conditional law is proportional to
\(y^\alpha(y+2x)^\alpha e^{-y}dy\) on \(y>0\), with \(\alpha=3/2\) for F, \(5/2\) for C. Put \(r=y/(y+2x),\ q=\mathbb E r,\ n=\mathbb E y\). Integration of the derivatives of the density and of y and \(y^2\) times the density gives
\[
 1=\alpha\mathbb E(1/y)+\alpha\mathbb E(r/y),\quad
 n=1+\alpha+\alpha q,\quad
 \operatorname{Var} y=n+\alpha\operatorname{Cov}(y,r).
\]
The covariance is nonnegative by averaging products of differences over two copies. It is at most \(1-q\). In fact it equals \(n(1-q)-2xq\), and
\[
 (n-1)\mathbb E(r/y)=\alpha(1+q)\mathbb E(r/y)\le q,
\]
since \(r\) increases while \(1/y\) decreases. Multiply by \(2x\) and use \(1-q=2x\mathbb E(r/y)\). Thus
\[
             1+\alpha\le\operatorname{Var} y\le1+2\alpha .
\]
The bounds are approached as \(x\to\infty,0\) respectively, by dividing out \((2x)^\alpha\) in the first limit and using the gamma integrals (or integration by parts). Also \(x+n>1+2\alpha\) for \(x>0\). Indeed \(\mathbb E(r/y)<1/(2\alpha)\) by the first identity, so \(\alpha(1-q)<x\). This proves \(b>4,\ g>6\).

Let \(a(x)=x+n(x)\) for the F law and \(V=\operatorname{Var}_F(a(tm))\) over the mass marginal. Total variance now gives, **including all rare components**,
\[
 \frac52+V\le U\le4+V,\qquad
               0\le V-bR\le\frac32 .                            \tag{4}
\]
In particular \(R=0\) for a single orbit, without any large-time approximation. The origin of the constants is the transverse phase space of this stress. For a direct check, \(0<a'(x)\le1\) for \(x>0\). The upper bound follows by differentiating n, since \(2\alpha/(y+2x)\) is decreasing in y. For strict positivity use \(z=x+y\), density proportional to \((z^2-x^2)^\alpha e^{-z}\) on \(z>x\). Its log derivative in x is strictly increasing in z, and its endpoint value as a density is zero. Differentiation gives positive covariance with z. Derivatives are integrable locally in positive x by \(\alpha>0\). Thus V really measures changes in contributing masses. If \(V_m=\operatorname{Var}_F(tm)\), then \(V\le V_m\) by two copies and \(\sqrt{V_m}\le\sqrt V+3/4\) by the triangle inequality for centered variables and the range \(5/2\le n\le4\).

**PROVED · two uniform angle savings.** First,
\[
        A(t)<d(t)-6\log(3/2),                                    \tag{5}
\]
since \(d-A=\int_{2t}^{3t}g\,d\ell\). Its uniform subtraction is sharp among spin-two data, as shown in §6. More usefully, writing \(J_t=[t,3t]\),
\[
 A(t)\le L_0+(b(t)+1)\int_{J_t}R\,d\ell,\qquad
 L_0=5\log(4/3)+\log2.                                           \tag{6}
\]
To see this, split \(g=b+1+U/b\) in the difference of consecutive log integrals over \([t,2t]\) and \([2t,3t]\). The 1 gives \(\log(4/3)\). The b difference is the second difference of \(\log F\), exactly
\(\int_{J_t}\lambda_t(u)U(u)\,du/u^2\), where \(\lambda_t=\min(u-t,3t-u)\) on \(J_t\). This follows by integrating twice since \((\log F)''=U/u^2\). Insert \(U\le4+bR\). The constant term integrates to \(4\log(4/3)\) by using \(-\log u\) in the same second difference. The other term costs at most \(b(t)\int_{J_t}R\,d\ell\), since \(\lambda_t\le t\) and \(b(u)/u\le b(t)/t\). Drop the negative \(U/b\) integral, and use \(4/b<1\) in the positive one. This proves (6). The constant in (6) costs at most \(L_0\,2^{1-K}\) in the series from level K on. In (5) the subtraction in the ratio on an occupied level k is at least \(6\log(3/2)2^{-k-1}\), which alone cannot sum the remaining bound.

**PROVED · a separate way to price the same kinetic effect.** In the C law, the second difference for A is the tent integral of \(\operatorname{Var}_C(uE)/u^2\). The same proof with \(\alpha=5/2\) bounds the within-orbit contribution between \((7/2)\log(4/3)\) and \(6\log(4/3)\), irrespective of the outer mass distribution. What remains there is the exact positive tent integral of the variance of the orbit means. Formula (6) has the advantage that (2) needs no inversion in mass.


## 3 · How much has to be paid, and when to stop M

**PROVED · finite criterion.** For any \(B\ge8\) put
\[
 I_B(t)=\int_{[t,3t]\cap\{b\ge B\}} R\,d\ell,\qquad
 P_B=\int_{\{b\ge B\}} R\,d\ell .                                \tag{7}
\]
No entrance is presumed. Even without a bound on \(P_B\), charging **only high b** gives
\[
 \frac{A(t)}{d(t)}\le
 \frac{L_B}{d(t)}+1-e^{-I_B(t)}+\frac{I_B(t)}{d(t)},\qquad
 L_B=(B+2+4/B)\log2+\log(B/4).                                   \tag{8}
\]
Indeed write \(h(u)=b(u)/u\). On any interval \([v,w]\) with \(b\ge B\), (3) gives
\[
 h(w)\ \ge\ h(v)\exp\left(-\int_v^w R\,d\ell\right)
                     -4(1/v-1/w),                               \tag{9}
\]
by the integrating factor for \(h'\ge-hR/u-4/u^2\). For \(v\in[t,2t]\), \(h(v+t)\ge e^{-I_B(t)}h(v)-B/v\). This is immediate if \(b(v)\le B\). If the path first hits B at w before \(v+t\), (9) bounds \(e^{-I_B(t)}h(v)\) by \(4/v+(B-4)/w\le B/v\). Otherwise apply (9) directly. Thus the b part of A is at most
\((1-e^{-I_B(t)})d(t)+B\log2\), since \(\int_t^{2t}b\,d\ell\le d(t)\). On \([t,2t]\) the high part of \(U/b\) costs at most \((4/B)\log2+I_B(t)\). On \(b<B\) integrate \(U/b=1-(\log b)^{\displaystyle\cdot}\) using the absolutely continuous \(\log\min(b,B)\). This costs at most \(\log2+\log(B/4)\). The 1 in g costs \(\log(4/3)<\log2\). This proves (8) with arbitrary recrossings.

**PROVED · crossing.** Suppose \(P_B\le P<\infty\), and put \(D=B e^P\). The single sufficient reading and consequence are
\[
 \boxed{\quad d(t_0)\ge D+\log D
 \quad\Longrightarrow\quad
 m_W\ge\frac{b(t_0)e^{-P}-4}{t_0}>\frac{B-4}{t_0}.\quad}           \tag{10}
\]
In fact \(b(t_0)>D\) alone works. To pass from d observe
\[
 d(t)=\int_t^{2t} b\,d\ell+2\log2+\log\!\frac{b(t)}{b(2t)}
       < b(t)+\log b(t).                                         \tag{11}
\]
Use \(b(2t)>4\) and monotonicity of h. From \(b(t_0)>D\), (9) gives \(b(w)\ge4+(w/t_0)(b(t_0)e^{-P}-4)>B\) right up to any first return to B. This excludes a first return. Let \(w\to\infty\). This argument even works if P bounds the cost only from the candidate time up to the first return, or forever if there is no return. In the latter formulation the bound must hold for all finite truncations, including times arbitrarily close to a putative return. No unconditional numerical stopping level is known from this argument.

**PROVED · the full moving suprema.** Take \(2^K\ge D+\log D\). If any such high level is occupied, write \(m_*=m_W>0\) by (10). At *every* visit with \(k\ge K\),
\[
       \frac{d(t)}{4e^P}<\frac{b(t)}{2e^P}\le m_* t\le d(t),
\]
by (10), \(B\ge8\), (11), and the energy support. Hence \(J_t\subset[2^k/(4e^P m_*),6\cdot 2^k/m_*]\). In (8) take the supremum, bound \(1-e^{-z}\le z\), and integrate the nonnegative cost over this entire larger interval. For fixed u the possible k lie in an interval of length \(\log_2(24e^P)=\log(24e^P)/\log2\). Thus
\[
 \sum_{k\ge K} h_k\ \le\
 L_B\,2^{1-K}+(1+2^{-K})(1+\lceil\log_2(24e^P)\rceil)P .           \tag{12}
\]
If no such level is occupied, the left side vanishes. Below K use \(A/d\le1\). The right side does not count visits or sample times.

**PROVED · converse.** H implies finiteness of (7) for some B. If d is bounded by M, monotonicity of \(-C'/C\) gives \(g(t)\le 2d(t/2)\le2M\), and \(b<g\) by (3). So B may be chosen above all b. If H holds with unbounded d, use P:84–92 to get \(m_*>0\). Then on \([T,\infty)\)
\[
       \int R\,d\ell\le\int (U/b)\,d\ell
                         =\log\frac{b(T)}{T m_*}.
\]
This is (3) integrated. Near zero b is bounded by \(2d(t/2)\), with \(d(0+)=10\log2\). Take B above that initial range. The intervening compact interval costs finitely by continuity. These arguments also show that one can replace \(R\) in (7) by \(V/b\) or \(V_m/b\) when asking for finiteness for *some* B. Indeed (4) and the range estimate give the reverse bounds up to a constant multiple and \(O(1/b)\), integrable on a gapped tail by \(b\ge m_*t\), and the high set can be empty on the bounded branch. No equivalence at a prescribed B is needed. No strict logical weakening of H is claimed.

**PROVED · one local sufficient estimate with an explicit price.** If
\[
       R(t)\le K_1 b(t)^{-\delta}\quad (b(t)\ge B),\qquad
       \delta>0,\quad 4/B+K_1 B^{-\delta}\le 1/2,                 \tag{13}
\]
then \((\log b)^{\displaystyle\cdot}\ge1/2\) there. Increase B first if necessary to exclude the ultraviolet neighborhood. On reaching B there is no return. Integration gives \(P_B\le2K_1/(\delta B^\delta)\). Now even \(d(t_0)\ge B+\log B\) suffices. In fact integrating \(U/b\le4/b+K_1 b^{-\delta}\) directly gives
\[
 m_W\ge \frac{b(t_0)}{t_0}
 \exp\!\left(-\frac8{b(t_0)}-\frac{2K_1}{\delta\,b(t_0)^\delta}\right).
\]
A useful distinction is that the spatial test (13) only asks for an upper bound on a difference of normalized quadratic readings. It permits \(U\) growing like \(b^{1-\delta}\) for \(0<\delta<1\). I do not infer (13) from H. A gap by itself supplies integration in (7), with no pointwise rate in this proof.


## 4 · A Wilson estimate on rare cuts

**PROVED · scope.** Here is a contribution one can actually remove from the angle and from (2). The result allows a rare event that depends arbitrarily on the links of an entire **spatial half** of the two time rows. It need not be far from the projected position of the mark. Use the selected *vacuum* test of rarity below. A union of a fixed number of such rare events works. The result also gives a quantitative bound for a mark on the opposite side of the spatial plane. It makes no assertion that every globally rare event is of this type.

### 4.1 The probabilities being compared

**CITED · input for the proof.** P:108–120, P0:70–73, plan-2524-D-astra63.md:226–249 and plan-2514-R-astra63.md:43–68 give the time-cut construction. Use N/FiniteVolume:33–42, Existence:20–37, Phases:13–48, CorrelationHierarchy:11–22,117–134 and LatticeFields:20–27,49–83. For a **second** mirror one needs the actual microscopic insertion family. Put Y = N/../YM. By N/PerturbativeMatching/NativeLattice:12–36 the native family satisfies Makes. The statements Y/Source/Construction:24–61,69–97 and Y/Extraction/LatticeFamily:20–26 identify the cylinders and their transformation under every affine signed coordinate permutation and ordinary conjugation. In particular the reflected conjugate is a fixed token at the mirrored site for each fixed input, on the fine tail. See also Y/Extraction/Pairs:17–19. Only those statements of the base are used for this mirror.

**PROVED.** Let \(X\) be the spatial links in the two opposite time rows, at 0 and half the period. Denote conjugate time reflection by \(\Theta_0\), conjugate spatial reflection across \(x_1=0\) by \(\Theta_1\). Both are site reflections with a second fixed plane halfway around the torus. Both are available by N/CutoffTrajectory:35. Specify halves by bonds with both endpoints in the closed half, assigning bonds lying in a seam to both sides. Opposite open halves are conditionally independent given the tangential seam links. In fact no plaquette uses off-seam bonds from both sides, the prior is product Haar, and reflection preserves the real plaquette trace and Haar. The two conditional integrals are mirror copies. This proves reflection positivity and its Cauchy–Schwarz inequality also for bounded measurable half functions, without gauge fixing or a sign condition on an inserted function. The reflections commute on configurations and as conjugate pullbacks on functions. Use exact lattice mirrors and consistent rounding at fixed physical positions. Finite stencils away from the planes eventually fit. Physical offsets of the spatial plane can be implemented by translating the setup, rounding the plane first.

A central mark Q is for now a finite linear combination of single positive-time tokens, with the empty mark 1 allowed. For a polynomial \(P\) in word signatures and their conjugates, use a train \(L_P\) of positive time stations to realize it. Use the same stations for all central marks. Define
\[
        p_Q=\mathbb E[Q L_P\mid X],\qquad v=p_1 .
\]
The star limit means mesh at fixed period, then period along the chosen refinement, then time station spacing to infinity, then character localization, then physical differences and quadratures if present. Work at fixed physical times until all these limits have been taken. A limsup with a star means the nested upper limits. In particular no limiting cut measure is presumed. For \(0\le H(X)\le1\) there is the exact equality
\[
 \mathbb E[H\,\overline{p_Q}p_{Q'}]
   =\mathbb E[H\,\Theta_0(Q L_P)\,Q' L_P].                        \tag{14}
\]
For \(H=1\) the first three limits give the phase average of the central reflected word weighted by \(|P|^2\). This follows by expanding the trains, padding with empty stations and translating the whole word. At a single station the time adjoint has conjugate signature. Indeed use the train law once with its adjoint flag and once with the already reflected word. Testing the difference against arbitrary other stations gives zero against all signature polynomials, hence zero by continuity, separation and full support. Each phase signature is translation invariant by the phase source (on ordered configurations by translation covariance and uniqueness of the tube boundary, then continuity). For this uniqueness argument translate the wave by the same real four-vector in all its slots and subtract the untranslated wave. Their difference has zero tempered boundary by translation covariance. Along a strictly ordered ray of imaginary heights, the Cauchy–Riemann equations make each compact-frequency pairing constant after multiplication by the compensating exponential, just as in plan-2514-T-astra63.md:47. The slice-growth bound justifies differentiation away from zero height and boundary convergence gives equicontinuity on Schwartz tests as height decreases to zero. Thus the difference vanishes. A common complex time translation is entire and bounded by the slice bound at fixed gaps, hence constant. This gives Euclidean time translations as well. Permutation and continuity handle equal times. See also plan-2524-D-astra63.md:240–242. The central two-point case follows directly from (1).

Take real \(P=S^2\) with S a real-valued signature polynomial, \(\int S^4\,d\mu_{\rm ph}=1\), \(S^4d\mu_{\rm ph}\to\delta_{c_*}\). Such polynomials exist by uniform approximation of fourth roots of continuous probability bumps by the self-adjoint separating algebra on the compact character space. Full support gives the bump normalization. This choice will let us split the train. Then \(\mathbb E |v|^2\to_*1\). For an event E of the cut use
\[
              \pi(E)=\limsup_*\mathbb E[{\bf1}_E|v|^2] .           \tag{15}
\]
At finite stages divide by \(\mathbb E|v|^2\) if a probability is desired, on tails where it is nonzero. The definition includes all inner choices of the event, with fixed choices when an auxiliary test is varied. The selection belongs on the vacuum on the right of (15) as well. For instance, an event containing the selected phase might be rare under a mixture.

### 4.2 The spatial mirror at the chosen character

**PROVED.** For any separated finite token word W write \(z(W)\) for its signature as a function of the character. We need
\[
                      z(\Theta_1 W)=\overline{z(W)}.               \tag{16}
\]
A symmetry of the mixture alone need not fix a character. Here is the argument using the second positivity. Both \(\Theta_1 W\) and \(\Theta_1\Theta_0 W\) are available as words by the native transformation just cited. Identities obtained by reflecting twice or commuting the mirrors hold at signature level. In detail the two resulting words agree as functions on every sufficiently fine torus. Put either into a station with the same arbitrary other stations, take the ordered limits and use separation, density and full support as for the time adjoint. Thus the possible choice of token representatives causes no problem.

Translate W and \(\Theta_1\Theta_0 W\) separately in space so their supports are strictly in \(x_1>0\). Form their difference D in that order. Its signature is \(d_W=z(W)-\overline{z(\Theta_1 W)}\), and the reflected difference has signature \(-\overline{d_W}\), by time adjunction. For J separate time stations average the J copies of D with weights \(1/J\) in the positive **spatial** half. Apply spatial reflection positivity. For unequal station indices the mesh, period and spacing limits of the terms are \(-\int |d_W|^2\,d\mu_{\rm ph}\). The J diagonal terms have a common finite limit, since the spatial mirror keeps all the reflected points separated from the original ones. They contribute \(O(1/J)\). Let J increase. Positivity forces the integral to vanish, and continuity gives (16) at every character. This proof uses no spatial clustering theorem.

### 4.3 Splitting the selector without squaring its peak twice

**PROVED.** Suppose \(E\) uses only X bonds in the closed negative spatial half, and Q lies strictly in the positive spatial half as well as at positive times. Then, for fixed finite Q,
\[
 \limsup_*\mathbb E[{\bf1}_E |p_Q|^2]
   \ \le\ \sqrt{\pi(E)}\,\sqrt{G_Q},\qquad
 G_Q=\left\langle(\Theta_1 D_Q)D_Q\right\rangle_{c_*},\quad
 D_Q=(\Theta_0 Q)Q .                                               \tag{17}
\]
Here \(G_Q\) is an ordinary separated four-point expression, with fewer letters for an empty term. It is finite and nonnegative. It is **not** claimed bounded as a function of t after normalization.

To prove this, for fixed S use a train \(L\) with signature S strictly on the left and another M with signature S strictly on the right. Move each station word spatially as needed. Give them disjoint positive station lists. In each half take an average of J versions of the train on mutually disjoint lists, still denoting the averages by L and M. At fixed J these are finite polynomials in translated words. Unused stations are empty. By (14) with \(H=1\), replacing the original \(L_P\) by \(LM\) changes the prediction in \(L^2\) by a quantity tending to zero in the first three limits. Indeed the limiting squared difference contains \(|P-S^2|^2=0\), including the cross term. Station overlap in this comparison between two different positive-side preparations causes no collision since one is reflected in time. This \(L^2\) replacement is valid inside any cut event by Cauchy–Schwarz, uniformly in the choice of event at that stage. It does not replace the event itself.

Put \(\Gamma_L=(\Theta_0 L)L\), and likewise for M. Spatial Cauchy–Schwarz bounds the square of \(\mathbb E[{\bf1}_E\Gamma_L D_Q\Gamma_M]\) in modulus by the product
\[
 \mathbb E[{\bf1}_E\Theta_1({\bf1}_E)\Gamma_L\Theta_1\Gamma_L]
 \ \cdot\ \mathbb E[\Theta_1(D_Q\Gamma_M)D_Q\Gamma_M].             \tag{18}
\]
The first factor is at most \(\mathbb E[{\bf1}_E|\mathbb E[L\,\Theta_1 L\mid X]|^2]\). This uses **time** conditioning, because \(\Gamma_L\Theta_1\Gamma_L=\Gamma_{L\,\Theta_1 L}\) and both indicators are on X. Dropping the reflected indicator inside an unconditioned signed word would not justify the inequality.

For detail on the repeated stations, let \(L_i\) be the J copies. In \(J^{-2}\sum_{i,j}L_i\Theta_1 L_j\), the off-diagonal terms all have limiting signature product \(S\overline S=P\) by (16). Here a product of signatures means the value assigned by factorization across stations. Each diagonal term is a train with a *paired word within each reused station*. Its points are distinct by the opposite spatial supports. Its time-prediction norm has a finite limit bounded independently of i and J for fixed S, by (14) and the station law. Slot numbers and intervening empty stations do not affect that limit. By the triangle inequality the diagonal part costs \(O_S(1/J)\) in prediction norm. Consequently the prediction of \(L\,\Theta_1 L\) differs from v by at most \(O_S(1/J)\) in limiting norm, by expanding the cross Gram entries of the off-diagonal part with v. The second factor in (18) is a time-prediction norm square for \(Q\,\Theta_1 Q\,M\,\Theta_1 M\). The identical argument with the fixed central word \(Q\,\Theta_1 Q\) gives its limit as \(J\to\infty\) equal to
\(\int S^4\langle(\Theta_1D_Q)D_Q\rangle_\chi\,d\mu_{\rm ph}\).
All uses of station factorization here are on finite lists, after both cutoff limits. The original left side and the original vacuum weight need no J. Send J to infinity in the bound **at fixed S**, then localize. Character continuity gives (17). This avoids an uncontrolled fourth moment of the original selector P. For vectors, apply (17) component by component or sum the central time pairs before spatial Cauchy–Schwarz.


### 4.4 From a displaced preparation to the actual position

**PROVED.** For the physical curl at height \(t/2\), take the real central spatial differences at fixed displacement of tokens for \(iT^E_{0j}\) as in plan-2524-D-astra63.md:240. Sum the curl components in squared norm. By (14), the star-limit Gram of spatial translates is the Fourier transform in p of \(e^{-tE}d\nu\), and for heights r and s the exponent uses \(r+s\). For the common cut take identical trains, reflecting at the fixed diametric rows. Each term has just one central token per side. No exact tensor law for a microscopic difference is necessary. Real spatial difference quotients after localization give the physical derivatives. Thus
\[
 \|p_{t/2}\|^2\to_* C(t),\quad
 \|\nabla p_{t/2}\|^2\to_* S_1(t),\quad
 \|(-\Delta)^{-1/2}p_{t/2}\|^2\to_* S_{-1}(t).                  \tag{19}
\]
The last two stand for limits of finite real-space translation sums on the mark only. Here a height subscript on p denotes the predicted curl and an integration variable p denotes spatial momentum. In particular no inverse at the constant mode on a torus is being taken.

Here is a proof that even the inverse can be so read and that the mark in **each** norm can be approximated from the opposite half. In the scalar multiplier space \(L^2(e^{-tE}d\nu)\) restricted to functions of p, the span of \(e^{ip\cdot x}\) for x in any nonempty open ball is dense. If u is orthogonal, the Fourier transform of \(\bar u\) times the spatial marginal is analytic on \(|\operatorname{Im} x|<t/2\) by the cone and Cauchy–Schwarz. It vanishes on the ball, hence everywhere by real analyticity and connectedness. Fourier uniqueness (or convolution with Gaussian approximate identities) gives \(u=0\) almost everywhere. The multipliers \(1,ip_a,1/|p|\) are square integrable by (1). Use the same scalar multiplier for all three curl components. Take the ball strictly in the positive spatial half. At each fixed approximation precision take the spatial differences small enough to keep those finitely many stencils there, using (1) and dominated convergence in the limiting Gram. In comparing with the original preparation always use the same selector. This is approximation in **prediction norm**. Neither the coefficients nor the four-point costs are asserted to be well conditioned.

In particular for a target p with positive limiting squared norm S and any \(\eta>0\), choose a fixed finite opposite-side \(Q_\eta\) with limiting error at most \(\eta\sqrt S\). Then
\[
 \limsup_* \|{\bf1}_E p\|_2/\sqrt S
       \le \eta+\big(\pi(E)G_{Q_\eta}/S^2\big)^{1/4}.              \tag{20}
\]
The norm on the left is for the whole cut probability and the components. One may freeze the approximant before taking all limits of the target. For each finite outer difference scheme the comparison is on the same finite probability space in its inner limits, and the mixed Grams converge. No uniform four-point estimate in approximation precision is used. If \(\pi(E)=0\), let \(\eta\) decrease. In particular it suffices that the ordinary cut probability vanish already at mesh or period limit for every fixed experiment. To see that assertion about v, move the entire selector strictly into the positive spatial half without changing its prediction in limiting \(L^2\), as in §4.3. Apply spatial Cauchy–Schwarz to the indicator against its time pair. The indicator norm squared is at most its ordinary probability and the reflected selector norm stays finite in the mesh and period limits at fixed spacing and selector, since the two lists are separated. One must still take those limits first.

### 4.5 Explicit price for the angular series

**PROVED.** Use independent copies of the Wilson cut, writing their variables as X and \(X'\). For \(p=p_{t/2}, q=p_{3t/2}\), set
\[
 D_{ij}(X,X')=\frac{p_i(X)q_j(X')-q_i(X)p_j(X')}{\sqrt2}.
\]
Here i and j enumerate the three curl components. Put \(S=C(t)C(3t)\). Then \(\mathbb E\sum|D_{ij}|^2\to_* S-C(2t)^2\) by expansion and (14). The same inequality as (20) holds for D, with error normalized using \(\sqrt S\), and
\(\pi_2(E)=\limsup_*\mathbb E[{\bf1}_E |v(X)v(X')|^2]\).
The event can couple the two negative halves arbitrarily. For clarity, reflect the two copies simultaneously, use independent selectors, and apply (18) to the sum of central time pairs of the antisymmetrized preparation. Its spatial norm square \(G\) is evaluated in the product of the two selected characters. Expanding into products gives exactly the same slot argument in each copy, with the reflected indicator still dropped by time positivity. Replace p and q by opposite-side finite sums. For tensor products the norm of the error is at most the first error times the original second norm plus the first approximating norm times the second error. Apply this also in reverse order and add. Thus one can arrange error at most \(\sqrt S/4\), and fix that approximant and its \(G=G(t)\) from now on.

For **any** such half-cut exception with
\[
                 \pi_2(E)\le [256(1+G/S^2)]^{-1},                  \tag{21}
\]
(20) bounds the discarded squared norm by \(S/4\) in upper limit. For example, condition on the two negative halves. Denote conditional expectation of \(\sum |D_{ij}|^2/S\) by j and of \(|v(X)v(X')|^2\) by w. The event \(j>256(1+G/S^2)w\) satisfies (21) by integration, even on \(\{w=0\}\). The test uses the vacuum weight and the conditional mean of the **full** squared determinant. This is a bound on high contributions in a conditional Wilson integral, without an assumed bound on its likelihood ratio.

Let \(J_{\rm keep}=\liminf_*\mathbb E[{\bf1}_{E^c}\sum |D_{ij}|^2]\) and \(A_{\rm keep}=\log(1+J_{\rm keep}/C(2t)^2)\). The full norm has a limit, so
\[
      0\le A_{\rm keep}\le A\le A_{\rm keep}+\log(4/3).           \tag{22}
\]
Indeed \(C(2t)^2+J_{\rm keep}\ge3S/4\). Keeping d and its level sets unchanged, summability with the retained numerator implies H with extra cost at most \(2^{1-K}\log(4/3)\) from level K on, and H implies that summability. Neither direction requires a uniform choice of approximant in t. Likewise for each of (19) a desired fractional squared loss \(\epsilon\in(0,1)\) costs only the condition \(\pi(E)\le \epsilon^2/[16(1+G_{Q_\eta}/S^2)]\) in the notation of (20), taking \(\eta=\sqrt\epsilon/2\). The bound applies to a fixed finite union by adding the losses, using different coordinate planes if needed.

**Limit of this payment · ARGUED.** One may integrate over the omitted halves before applying (21). All rare behavior *inside* those conditional means is included. Deleting configurations solely because of their small probability on the **joint full** cut is unjustified. In (18) that indicator could not be placed on one side of the spatial reflection. Nor does (22) imply any smallness of the retained angular numerator relative to the squared overlap. In particular \(G/S^2\) can enter the price and is not controlled here uniformly at high attenuation.


### 4.6 Signed Wilson estimate after trimming, with the error absorbed

**PROVED.** Here is how the second reflection pays a term in (3) without a prior bound on g. At a fixed t with \(b\ge8\), take \(\lambda=\lfloor b\rfloor\). For \(j=1,-1\) use the corresponding preparations \(p_j\) of (19), with squared norm tending to \(S_j\). For each choose finite opposite-side approximants as in (20) with \(\eta=1/(2b)\), and write \(G_j\) for the corresponding finite costs. Retain the positive readings outside any exceptions \(E_j\) in the negative half satisfying
\[
 \pi(E_j)\ \le\ \frac{1}{16 b^4(1+G_j/S_j^2)} .
\]
For instance put \(w=\mathbb E[|v|^2\mid X_-]\) and \(j_*=\mathbb E[\|p_j\|^2/S_j\mid X_-]\), where \(X_-\) denotes the observed half. Discard \(j_*>16 b^4(1+G_j/S_j^2)w\). The conditional expectations are finite Wilson integrals. In particular this prescription bounds the retained integrands relative to the vacuum. As before the bound is allowed to depend on t. Put \(S_j^o=\liminf_*\mathbb E[{\bf1}_{E_j^c}\|p_j\|^2]\). By (20)
\[
 (1-b^{-2})S_j\le S_j^o\le S_j .
\]
Keep C itself untrimmed. The remaining signed test is the positive part
\[
 R_o(t)=\frac1C\left[\frac{t^2}{7}S_1^o+
        \frac{5\lambda^2-20}{t^2} S_{-1}^o-(1+2\lambda)C\right]_+.      \tag{W}
\]
**Both comparisons**, with no boundedness assumption on the original excess, are
\[
       R_o\le R+1/b,\qquad R\le 2R_o+3/b,\qquad U\le7+2b R_o .   \tag{W1}
\]
Indeed, before trimming and taking the positive part the quotient is
\(g-1-b-4/b+(\lambda-b)^2/b\). The coefficients of the first two terms in (W) are positive. Put \(\epsilon=b^{-2}\). Their full sum divided by C is at most \((R_o+1+2\lambda)/(1-\epsilon)\). Thus the excess over \(1+2\lambda\) is bounded by \(R_o/(1-\epsilon)+\epsilon(1+2\lambda)/(1-\epsilon)\). For \(b\ge8\) the last term is at most \(3/b\). This absorbs the rare cost even at a very bad switch. In particular the proof does not replace an unknown \(g/b^2\) by \(O(1/b)\).

**PROVED · consumer for (W).** Use a measurable upper envelope for \(R_o\) on \(b\ge B\), \(B\ge14\), of log-time integral at most Q. No measurability of an arbitrary choice of approximants is necessary. The last inequality of (W1) gives (9) there with 7 in place of 4 and twice the envelope in place of R. Therefore \(D=B e^{2Q}\), \(d(t_0)\ge D+\log D\) suffice and \(m_W\ge(b(t_0)e^{-2Q}-7)/t_0\). For (8) keep the actual b, use 7 in the high integral and in (9), retaining 4 as the global lower bound on b. This changes \(4/B\) to \(7/B\) in \(L_B\), with the same \(\log(B/4)\). Equation (12) follows with \(P=2Q\) and this new constant since \(B\ge14\). Conversely H supplies such an envelope for some B by \(R+1/b\) on the gapped branch and an empty high set otherwise. A pointwise \(R_o\le K_1 b^{-\delta}\) suffices with \(7/B+2K_1 B^{-\delta}\le1/2\) and B above the short-time range by the proof of (13). None of these bounds on the retained **difference** has been established. The kinetic, rounding and stated exceptional-set costs have been established.


**PROVED · a finite momentum range in the same test.** The following estimate removes both extreme momenta even in the presence of a delayed change of mass. In (W) one may first restrict the two positive readings to the annulus
\[
       \frac{e^{-1}}b\le r=t|p|\le
       \Lambda=4\left(d(t/2)+2\log b+\log64\right).              \tag{W2}
\]
Here the earlier loss is an explicit cost. The cutoff can be very large. Keep the definitions of C and b unchanged. For either sign of j, the removed fraction of \(S_j\) is at most \(1/(2b^2)\).

For the low end work on each mass orbit with \(x=tm\). Its radial integrand is proportional to \(r^{6+2j}e^{-E_r}/E_r\), \(E_r=\sqrt{x^2+r^2}\). Compare \(0<r<a=e^{-1}/b\) with \(1\le u\le2\). Use \(E_u/E_r\le2/r\), \(E_u-E_r\le2\), and \(u^{6+2j}\ge1\). Integration gives at most \(2e^2 a^{6+2j}/(6+2j)\) times the orbit integral, less than \(1/(4b^2)\). For the high end retain \(e^{-tE/2}\) in the measure. With \(d_-=d(t/2)\), the remaining multiplier in \(t^2 S_1\) is at most \(64e^{-\Lambda/4}\) by maximizing \(r^2 e^{-r/4}\). Since \(t^2 S_1=7gC\), the fraction is at most \(64e^{d_- -\Lambda/4}/(7g)<1/(4b^2)\). For \(S_{-1}/t^2=C/(5b)\) the remaining multiplier is at most \(e^{-\Lambda/2}\) since \(\Lambda>1\). The fraction is at most \(5b e^{d_- -\Lambda/2}<1/(4b^2)\). Both estimates apply to the full phase including rare masses.

Read the restricted multipliers by the same spatial Gram approximation as in §4.4. The inequalities are in the physical measure. There is no hard projection at finite lattice spacing. For the restricted readings use \(\eta=1/(4b)\) and a rarity threshold \(256 b^4(1+G_j/\widetilde S_j^2)\) in place of \(16 b^4(1+G_j/S_j^2)\), where \(\widetilde S_j\) is the annular value and the approximant is now for that reading. By (20) the additional removed fraction is at most \(1/(4b^2)\). Thus (W1) holds unchanged for this implementation too. Conversely the same envelope \(R+1/b\) bounds either retained version. This is a payment within (W), with no assumed matching scale.

**PROVED · why the remaining sign needs more than spatial positivity.** Without exceptions the signed numerator of (W) is the integral against \(e^{-tE}d\nu\) of
\[
          z/7+(5\lambda^2-20)/z-(1+2\lambda),
          \qquad z=t^2|p|^2.
\]
It is negative at \(z=7\lambda\) and positive for sufficiently small or large z. Even just within (W2), the lower end gives a positive value for \(b\ge8\), and \(7\lambda\) is inside since \(b<g\le2d_-\) and \(\Lambda>2b\). Thus the desired upper bound needs relative weights. Replacing the spatial convolution by its positive norm bound loses the cancellation. This calculation locates the failed sign inference, without furnishing a Wilson counterexample.


## 5 · Consequence for all fields, with a smaller loss

**PROVED · conditional on the same phase and implementation laws, pending review.** One can improve the factor in P:92. With \(m_{\rm phys}=\inf\operatorname{spec}(H_{\rm phys}|_{\Omega^\perp})\),
\[
          \boxed{\qquad m_W/2\ \le m_{\rm phys}\le m_W .\qquad}     \tag{23}
\]
Thus (10) yields at least \((b(t_0)e^{-P}-4)/(2t_0)\) in the full phase. The upper inequality is immediate because a curl on the vacuum has no vacuum component and its energy measure is carried by the physical spectrum. This is a comparison of infima. No implication in the argument requires an atom at either one.

**CITED · method and inputs.** I use the smoothed wave and timelike-segment lemma in next-plan-2524-astra63.md:409–433, the tested commutator support argument at 437–447 and charge step at 449–453, checked in next-plan-2524-astra63-check.md:253–312. The change is to localize the **bra momentum before enlarging the support cone** and choose a variable Cauchy slice. Here is the proof.

Assume \(0<e<m_W/2\). Let \(\psi\) have spectral support in \(0<H\le e\). Partition its spatial momentum support, contained in the closed ball of radius e, into finitely many Borel pieces of radius at most r with \(e+r<m_W/2\). Treat a projected bra on one piece, centered at c. For a compactly smeared field word A and any curl component consider
\[
            B_I(x)=\langle\psi,[W_I(x),A]\Omega\rangle
\]
with this projected bra. It is a tempered distribution supported in \(|\mathbf x|\le |x^0|+D_A\) by locality. In the frequency convention of the cited proof,
\[
 \operatorname{supp}\widehat B_I\subset
 \{\omega\le e+r-|k-c|\}\ \cup\ \{\omega\ge m_W\}.                \tag{24}
\]
The term with W acting on the vacuum has the second support, first for domain bras by the adjoint of A and then by approximation for each tested vector. The other term has frequency \(p-q\) with p in the bra piece and q in the forward cone. In particular \(|\mathbf q|\ge|k-c|-r\). Use independent translations on the two sides of a tested W. The bra resolution confines one frequency. Moving the adjoint of the tested W to a domain bra confines the other, and norm approximation on tests extends that support. Averaging the difference of translation variables by a compact approximate identity and then restricting to equal translations adds the supports (the first support is compact). This is exactly the domain-safe argument at 441–443 there. The projected bra is never an input to an unbounded field.

Choose numbers
\[
              e+r<a<l<\tau,\qquad 2\tau<M<m_W.
\]
Smooth in frequency with a compact probability of small enough radius \(\xi\) that \(e+r+2\xi<a,\ m_W-\xi>M\). As in the cited lemma multiply in the original variables by \(\cos(y\sqrt{(x^0)^2-|\mathbf x|^2})\) after the corresponding smoothing multiplier. This gives a smooth wave \(U_{\omega\omega}=\Delta_k U+U_{yy}\) with zero full jet at \(y=0,\ a-|k-c|<\omega<M\). In detail the smoothing can use the product of sinc factors from widths proportional to \(j^{-\zeta},1<\zeta<2\), whose decay with derivatives beats \(\exp(C\sqrt{1+|x^0|})\) on the thickened causal support. The first y derivative is zero and the higher jets follow from the wave equation. The construction of the wave needs only the thickened causal support, which is unchanged by a spatial frequency shift.

Fix \(\tau<R<M-\tau\) and take L large enough that \(L^2+R^2<(L+\tau-l)^2\). For each k take a unit n pointing along \(k-c\), arbitrary if that is zero. The tips
\[
                 (l-L,k+Ln,0),\qquad (M',k,0),
               \qquad \tau+R<M'<M
\]
are in the open zero-jet region, since \(|k+Ln-c|=|k-c|+L\). Their joining segment is timelike and stays there by the unit Lipschitz bound on the lower graph. Its open double cone contains \((\tau,k,y)\) for every \(|y|\le R\), by the two strict inequalities. The timelike-segment lemma gives a zero neighborhood there. For recall, boost the segment to a time axis in the wave variables. Each degree-j spherical harmonic coefficient divided by radius to the j satisfies the radial wave equation with damping \((3+2j)/r_{\rm rad}\). The integral of squared radial and time derivatives on the time interval shrinking at unit speed starts at zero by the jet condition and is nonincreasing, by integration by parts and the boundary square inequality. Harmonic completeness gives vanishing throughout the double cone.

The slice at \(\tau\) is now zero with its time derivative for **all k** and \(|y|\le R\). For \(|\omega|<R-\tau\), the whole ball of dependence from \((\omega,k,0)\) at \(\tau\) is inside that strip. Integrating wave energy on the expanding balls gives zero at the starting point (the boundary energy dominates the flux, and the value follows by continuity). Restrict to \(y=0\) and let \(\xi\downarrow0\). This removes the frequencies \(|\omega|<R-\tau\) for each bra piece, hence for their sum. The use of the momentum partition saves the second copy of e in the first branch of (24).

Finally take a Schwartz time test of integral one with transform supported in that interval. Pair with \(-|\mathbf x|^2/2\) times a growing spatial cutoff. Every pairing vanishes. The causal support permits removal of the cutoff by first inserting a smooth causal-shadow cutoff of radius \(O(1+|x^0|)\), then passing in Schwartz topology. For compact time tests, integration by parts on the curl gives the spatial rotation charge in the commutator, since only the orbital factors \(x_iT_{0j}-x_jT_{0i}\) remain and derivative terms on the outer cutoff commute. The implementation law N/VacuumReconstruction:65–87 applies on every letter and hence by the product rule on A. The equality with the infinitesimal rotation matrix element times the test integral extends to Schwartz time tests by the same cutoff. Thus the bra annihilates infinitesimal rotations of all compact words applied to the vacuum. Use rotated words, integrate each subgroup, and use cyclicity. All spatial rotations act trivially on the whole energy band. Since spatial translations preserve it, rotating each displacement to its negative makes the translation and its inverse equal there. Halving displacements proves triviality. A nonzero boost moves the remaining positive-energy zero-momentum support to a disjoint set. Strong continuity as the boost tends to the identity forces the band to vanish. Let e increase to \(m_W/2\). This proves (23), with no ordered stress triple estimate.


## 6 · Checks against changes of spectrum and model

**PROVED · controls for the estimates based on (1).** These are measures for testing specific implications, without physical realizability claims. Constants multiplying all readings cancel.

* **Radiation.** With \(d\rho_2=ds\), rescaling gives \(C\propto t^{-10}\), \(F\propto t^{-8}\), \(d=10\log2,\ A=10\log(4/3),\ b=8,\ U=8,\ R=1/2\). H and (7) for \(B>8\) pass. The choice of B matters. More generally comparability of C to \(t^{-10}\) at both ends with positivity and continuity between suffices for bounded d. Conversely bounded d precludes a gap by \(d\ge m_W t\). It need not imply radiation with a nonzero limiting coefficient, as \(d\rho_2=\min(s,1)ds\) gives \(C\asymp t^{-12}\) at infinity by rescaling and dominated convergence.
* **Thin.** For \(e^{-1/s}ds\), put \(s=t^{-2/3}v,\ p=t^{-1/3}z\). Apart from power \(t^{-10/3}\), the exponential is \(\exp[-t^{2/3}(\sqrt{v+|z|^2}+1/v)]\). The cost has positive minimum c. Keep one copy of the exponential for integrability in the upper bound. For the lower bound use a fixed positive-measure neighborhood arbitrarily close to the minimum and away from \(z=0\). Thus \(\log C\sim-ct^{2/3}\), d tends to infinity, and \(A/d\to(2\cdot2^{2/3}-1-3^{2/3})/(2^{2/3}-1)>0\) by strict concavity. Continuity visits every high level. H fails, hence every (7) fails. Multiplying by any function bounded above and bounded away from zero, including the ultraviolet g-control of P:127, leaves this conclusion intact.
* **Even a vanishing local excess can fail.** For \(d\rho_2=e^{-\exp(1/m)}ds\), take \(t=L^2e^L,\ T=e^L,\ z=L^2(m-1/L)\), \(L\to\infty\). The mass marginal of F has density proportional to
\[
 m^3 H(tm)\exp[-tm-\exp(1/m)]\,dm,\qquad
 H(x)=\int_0^\infty y^{3/2}(y+2x)^{3/2}e^{-y}\,dy\asymp (1+x)^{3/2}.
\]
The comparison follows by integrating on \([1,2]\) and bounding \(y+2x\le(2+y)(1+x)\). Now \(tm=LT+Tz\). Above its minimum the cost is \(T[z+\exp(-z/(1+z/L))-1]\), at least \(T(z+e^{-z}-1)\) on \(z>-L\). The latter is at least a positive constant times \(T\min(z^2,|z|)\) by Taylor expansion and convexity away from zero. On \(|z|\le T^{-1/2}\) the cost difference is bounded by a constant by Taylor with uniform second derivative near zero. Dividing the prefactor by its value at zero leaves a bounded positive factor there and at most a fixed polynomial in \(1+|z|\) elsewhere. The normalizing integral in z is therefore at least a constant times \(T^{-1/2}\). Its second-moment numerator is \(O(T^{-3/2})\) by Gaussian integration on \(|z|\le1\) and exponential decay outside. Hence \(V_m=O(T)\), \(b=LT+O(\sqrt T+1)\), and \(R\le V_m/b=O(1/\log b)\). The parameterization covers all sufficiently large t. Unbounded b implies unbounded d by \(b<g\le2d(t/2)\), yet \(m_W=0\). Thus mere convergence \(R\to0\) is insufficient, even at this logarithmic rate.
* **Massive without a first atom.** The density \({\bf1}_{s\ge s_0}ds\) for \(s_0>0\) has \(m_W=\sqrt{s_0}\) by (1) since every open energy interval just above the threshold has positive weight. It passes H and (7). In fact for any positive threshold the converse in §3 applies regardless of the amount of weight near it. No use of a regular edge was made.
* **Rate is extra.** Here is a positive-edge example where (13) fails for all positive exponents. Put atoms of weight \(e^{-4^j}\) at \(m_j=1+2^{-j}\), \(j\ge1\), so that 1 belongs to the support and has no atom. Add \(ds\) on \(s\ge9\) for the ultraviolet. At \(t_n=6\cdot8^n\) the F weights of atoms, apart from common factors, are \(m_j^2 H(t_nm_j)e^{-t_n}\exp[-4^n(r^2+6/r)]\), \(r=2^{j-n}\). The prefactors after removing \(t_n^{3/2}\) are bounded above and below uniformly. The cost in parentheses is 7 at 1 and 2, at least 12 for \(r\le1/2\), and at least \(r^2\) for \(r\ge4\). Hence all other atoms are negligible by a finite sum of at most n terms on the left and a geometric majorant on the right. The added continuum contributes exponentially less by its threshold, also after a first energy moment. Both winning probabilities stay bounded below, \(b=O(t_n)\), and the two orbit means differ by at least \(3\cdot4^n-3/2\) by §2. Thus \(V/b\) grows at least as a positive constant times \(2^n\) there. So does R by (4). H holds. This separates the *pointwise* rate on spin-two measures only.
* **A tiny later component and the sharpness of (5).** For the guide's two components with lower endpoints \(M^2\) and fixed \(m^2\), let the light coefficient be \(C_M(2)/C_m(2)\), with \(C_a\) denoting the flat tail above \(a^2\). At fixed positive u, \(\log C_M(u)=-Mu+O_u(\log M)\). For instance integrate s first to get a constant times \((E^2-M^2)^{7/2}(M^2+2(E^2-M^2)/9)\) for the energy density. Put \(E=M+y\) and bound the polynomial factors against \(e^{-uy}\), using \(1\le y\le2\) for a lower bound. Thus at \(t=1\), d tends to infinity while \(d-A\to\log(2C_m(2)/C_m(3))\). With \(m>0\) both components are massive with no first atom. With \(m=0\) the light tail eventually restores radiation, so each fixed example still has H. To approach the subtraction in (5), use instead a light flat density on \([\epsilon^2,4\epsilon^2]\) normalized by \(\int s\,d\rho_2=1\), with coefficient \(e^{-3M/2}\). At time 1 the heavy part dominates, at 2 and 3 the light part dominates as \(M\to\infty\) with \(\epsilon>0\) fixed. Now \(d=M/2+O_\epsilon(\log M)\), and then as \(\epsilon\downarrow0\) the light readings converge to a common constant times \(u^{-6}\) by the radial formula and domination by \(E^5e^{-uE}\). Consequently \(d-A\) approaches \(6\log(3/2)\). These examples disprove a fixed fractional saving at high loss **uniform over these spectra** and show sharpness of the additive bound. No one high crossing refutes H. Nothing in these examples violates a claim made only on matched phases.

**ARGUED · other laws, with the following conditional deductions PROVED.**

| control | what survives |
|---|---|
| Maxwell | Homogeneity of the free stress and the nonzero curl coefficient (P0:99–101) give the radiation row exactly. No entrance or gap. |
| Weak four-dimensional U(1) | If the infrared reading is comparable to radiation and the ultraviolet d is bounded, H follows. The simple-algebra matching premise does not transfer. No phase diagram is inferred. |
| Weak five-dimensional SU(2) | Positive Laplace facts survive if there is a positive reading. A radiative stress of dimension five has a curl of dimension six and \(C\propto t^{-12}\), hence bounded d. The four-dimensional shell factors in (1)–(4) and the four-dimensional detector proof as written are not imports there. |
| Thin slab | On an even Wilson torus the two conditional-independence statements hold along available axes with room for the marks. A fixed thin direction does not supply the full Lorentz orbits, spatial approximation from an arbitrary open ball by this proof, or the boost argument. |
| Coexistence twin | For product Haar and a positive reflection-invariant nearest-plaquette weight the two finite-cut factorizations survive. The rest needs the stated token, limit, train and phase hypotheses. For example a fixed positive radiative fraction plus the massive continuum above has bounded d by ultraviolet and infrared comparability. A direct sum with two vacuum vectors fails uniqueness. Neither selects an answer for the specified character. |
| Hidden spectator | A visible-sector stress alone can have a gap in its curl while a translating spectator is gapless. Its commutator with spectator letters vanishes, so it cannot generate their nontrivial rotations by cyclicity and covariance as in §5. With a total implementing stress the argument applies to the total detector. A massless radiative summand of a product stress contributes positively by factorization and zero curl means. |


## 7 · Verification and decision

**CHECKED · by the author using the local Lean 4.36.0 kernel.** [Angle.lean](ym4d-H-2540/Angle.lean) imports Std. I ran `zsh kernel.zsh 1` then, after adding four checks, `zsh kernel.zsh 2` in [ym4d-H-2540](ym4d-H-2540/). Each preflight recorded 67 percent free memory and no running Lean or Lake process for the account. See [job1.pre](ym4d-H-2540/job1.pre), [job2.pre](ym4d-H-2540/job2.pre), [kernel.zsh](ym4d-H-2540/kernel.zsh) and the two saved .source files. Both returned exit 0. The compiler command in each was

```sh
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Angle.lean
```

The proofs use kernel decision or proof terms from grind. Lines 6–54 cover the radial powers, parameter algebra in (3)–(4), integral comparison arithmetic and crossing constants. Lines 56–92 cover the sign and counting identities, real minor expansion (use conjugate products for complex entries), loss fractions, completion of the square and absorption in (W1). Lines 94–104 cover aperture algebra and dimension arithmetic, 106–140 the spectral controls, 142–163 the annulus constants, signed weights and spatial check. These finite statements do not formalize differentiation, integration, selection, locality, propagation, or any inequality on the matched law. No base replay. No non-author review performed here. [audit.zsh](ym4d-H-2540/audit.zsh) checks the saved source, receipts, log excerpt, links and report structure. [audit.log](ym4d-H-2540/audit.log) records the file hashes.

Verbatim `#print axioms` output from [job2.log](ym4d-H-2540/job2.log). The first 19 lines are also the entire output from [job1.log](ym4d-H-2540/job1.log).

```text
'H2540.orbitPowers' depends on axioms: [propext, Classical.choice, Quot.sound]
'H2540.evolutions' depends on axioms: [propext, Classical.choice, Quot.sound]
'H2540.orbitVariance' depends on axioms: [propext, Classical.choice, Quot.sound]
'H2540.covBudget' depends on axioms: [propext, Classical.choice, Quot.sound]
'H2540.totalVariance' depends on axioms: [propext, Classical.choice, Quot.sound]
'H2540.threshold' depends on axioms: [propext, Classical.choice, Quot.sound]
'H2540.chargeConstants' depends on axioms: [propext, Classical.choice, Quot.sound]
'H2540.mirrors' depends on axioms: [propext, Classical.choice, Quot.sound]
'H2540.slots' depends on axioms: [propext, Classical.choice, Quot.sound]
'H2540.angularMinor' depends on axioms: [propext, Classical.choice, Quot.sound]
'H2540.rareConstants' depends on axioms: [propext, Classical.choice, Quot.sound]
'H2540.completion' depends on axioms: [propext, Classical.choice, Quot.sound]
'H2540.trim' depends on axioms: [propext, Classical.choice, Quot.sound]
'H2540.aperture' depends on axioms: [propext, Classical.choice, Quot.sound]
'H2540.waveAndGap' depends on axioms: [propext, Classical.choice, Quot.sound]
'H2540.thinPowers' depends on axioms: [propext, Classical.choice, Quot.sound]
'H2540.superthin' depends on axioms: [propext, Classical.choice, Quot.sound]
'H2540.layers' depends on axioms: [propext, Classical.choice, Quot.sound]
'H2540.layerScales' depends on axioms: [propext, Classical.choice, Quot.sound]
'H2540.flatTail' depends on axioms: [propext, Classical.choice, Quot.sound]
'H2540.radialPrice' depends on axioms: [propext, Classical.choice, Quot.sound]
'H2540.signedWeights' depends on axioms: [propext, Classical.choice, Quot.sound]
'H2540.spatialCheck' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**CHECKED · guide limitations and machine record.** [guide.log](ym4d-H-2540/guide.log) records the rejected virtual-memory limit setting before execution. [guide1.log](ym4d-H-2540/guide1.log) is the short streaming midpoint calculation in §1 with both thread variables set to one. The job was invoked under `nice -n 12`. The sandbox rejected the priority change, so the guide ran without a verified reduction in priority. Its timing wrapper also failed on a kernel clock query after the printed rows. The code uses scalar math and generator sums, with no mesh array or BLAS. I did not measure peak memory. A priority-only test of the background wrapper also failed ([priority.log](ym4d-H-2540/priority.log)). No further numerics. The analytic crossover proof does not use the guide or its rounding. No account, payment, remote job, post, commit, push, change to the source record or modification of machine policy.

**ARGUED · what to carry forward.** Keep M's full window quantifiers unless an actual bound on (7) or the retained integral in §4.6 is supplied on the same tuple. Equation (10) is usable with such a bound. The factor \(1/2\) in (23) improves the conversion from \(1/8\) once an edge is known. Positivity of the edge is still missing. The annulus and conditional tails are controlled with stated costs. Neither the signed Wilson balance on the retained part nor an unconditional upper bound on d has been shown. The spin-two examples constrain possible proofs, with no adverse verdict about a matched phase. This is one H return. No in-band endpoint moved. I stop at the signed inequality, since recasting its unknown integral again would leave the same physical question.

RESULT: PROVED in writing conditional on the stated November and checked inputs, pending review, the angle savings (5)–(8), crossing and series bounds (10)–(12), the selected spatial-half rare-event bound and prices (17)–(22), (W1)–(W2), and the whole-space comparison (23). Lean checked finite algebra and arithmetic only. FAILED to prove or disprove H on a matched Wilson phase. FIRST UNPROVED is a finite log-time integral of an upper bound on (W) over b ≥ B for some finite B on that law, or a direct proof that its attenuation stays bounded. No unconditional stopping level or mass gap.

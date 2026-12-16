# Sharper simultaneous defect suppression for the positive adjoint transfer

15 December 2026. Addendum to [adjoint19](adjoint19.md), using the mixed-orientation fold of [audit19](audit19.md). This is a strictly quantitative improvement to the **comparison window**, not to the continuous SO(3) heat estimate itself. The inherited construction, lower partition bound and magnetic-sector tests remain necessary. All constants below are absolute except where otherwise specified.

## S19.1. Exact simultaneous adjoint tilt

Work on a four-torus of periods $n_i\ge4$, $V=\prod_i n_i$, probability Haar, $\beta\ge2$. Use the augmented adjoint law $Q$ of adjoint19 with uniform reference face-bit measure, and effective signed face action
\[
 h_f^b=1-(-1)^{b_f}r_f(A),\qquad
 f_t(r)=\tfrac12\sum_{b=0}^1 e^{-t(1-(-1)^b r)}=e^{-t}\cosh(tr).
\]
Here $r_f$ is computed from a fixed Borel representative of every link. Changes of lifts change the signs and the face bits simultaneously; all effective actions are invariant. For every arbitrary deterministic set $S$ of faces, permit coupling 1 on $S$ and $\beta$ elsewhere. Exactly, by summing **the same conditional bits**,
\[
 \mathbb E_Q\exp[(\beta-1)\sum_{f\in S}h_f^b]
   = Z_{\rm ad}(\beta;S\mapsto1)/Z_{\rm ad}(\beta).
\tag{S19.1}
\]
There are no auxiliary independent field samples or extra bit normalization factors.

For completeness, here is the mixed-orientation trace fold used on this ratio, as opposed to the one-orientation grouping in A19.2. In a chosen axis of period $P\ge4$, let $M_j$ be the tangential spatial multiplier (full weights, not half weights), and $K_j$ the crossing with the actual individual face couplings. $K_j$ is positive on the gauge-invariant slice Hilbert space: quotient SU(2) even Gram tensors have nonnegative coefficients in the cosh expansion; take their product and the commuting gauge projection. The true cyclic steps are $T_j=M_j^{1/2}K_jM_{j+1}^{1/2}$, not necessarily selfadjoint. Schatten Hölder and the factorization through $K_j^{1/2}$ give
\[
 \begin{split}
 Z&\le\prod_j\|T_j\|_P\\
 &\le\prod_j\left[
  \operatorname{Tr}(M_j^{1/2}K_jM_j^{1/2})^P\;
  \operatorname{Tr}(M_{j+1}^{1/2}K_jM_{j+1}^{1/2})^P
 \right]^{1/(2P)} .
 \end{split}\tag{S19.2}
\]
For example $\|M_j^{1/2}K_j^{1/2}\|_{2P}^{2P}=\operatorname{Tr}(M_j^{1/2}K_jM_j^{1/2})^P$, by singular values. The finite spatial kernels and bounded multipliers give finite trace powers. Each resulting factor is the partition in which crossing layer $j$ and one of its two bordering tangential layers are repeated throughout the axis, with the original nonnegative face couplings and no replacement of the torus lengths. This folds both orientations simultaneously.

Choose $j$ uniformly, and the bordering layer uniformly, to describe the geometric mean in (S19.2). For each of the six orientation types separately the expected number of marked faces is exactly its original number: crossing marks are counted once across the $P$ choices, multiplied by $P$; each tangential layer is encountered twice across the $2P$ choices, also multiplied by $P$. Fold successively along all four axes. Homogeneity already created along previous axes survives each new choice. At a terminal partition, a subset $O$ of the six types has **all** its faces marked. Consequently
\[
 \mathbb E|O|=|S|/V,\qquad \Pr(O\ne\varnothing)\le |S|/V .
\]
The unmarked terminal partition is exactly $Z_{\rm ad}(\beta)$. For a marked terminal partition, monotonicity of every $f_t$ in $t\ge0$ bounds it by $Z_{\rm ad}(1)\le1$. From the lower bound A19.1, uniformly over the periods and $\beta\ge2$,
\[
 D_\beta=Z_{\rm ad}(\beta)^{-1/V}\le C\beta^{9/2}.
\]
Thus **without dividing the exponential parameter by the number of orientations**,
\[
 \boxed{\mathbb E_Q e^{(\beta-1)\sum_S h_f^b}\le
       (C\beta^{9/2})^{|S|}.}\tag{S19.3}
\]
The same proof works for ordinary (untwisted) Wilson SU(2), replacing the even Gram expansion by the full exponential Gram expansion and the adjoint lower bound by H17.1. For the actual neutral Wilson law, use the same folded trace Hölder estimate in each electric twist sector, with the commuting flat seam unitary of norm one on the closing step in the first (time-axis) fold. All terminal factors can thus be untwisted; sum the eight sectors with their original equal weights and use the lower bound $W_0\ge Z_{\rm W}/8$ for the denominator, as in audit19. This yields the same simultaneous tilted moment bound for effective signed face actions with a prefactor eight. In particular it applies to a spatial face at any designated slice, untouched by the electric twist seam. This is a moment comparison, not a general domination of the neutral density by eight times the ordinary Wilson density. This factor eight is outside the power $|S|$; it must not be interpreted as independent sampling.

Alternatively weakening to any fixed $\eta\beta$, $0<\eta<1$, gives (S19.3) with parameter $(1-\eta)\beta$ and constant $C_\eta^{|S|}$ by the full upper/lower A19.1 ratio (bounded $\eta\beta<2$ is irrelevant for the asymptotic statement). The fixed coupling 1 gives the following sharper exponential rate up to a polynomial.

## S19.2. Preference and magnetic defect bound

Let $\widehat b(A)$ choose the nonnegative effective trace at **each face**. A tie is Haar-null: each plaquette depends bijectively on at least one independent reference Haar link, and the trace-zero set is Haar-null; the finite-volume adjoint law has a density. No marginal or conditional independence after selecting the magnetic sector is assumed. If $b_f\ne\widehat b_f$, then $h_f^b\ge1$. By (S19.3),
\[
 Q(b_f\ne\widehat b_f)\le C\beta^{9/2}e^{-\beta}.
\tag{S19.4}
\]
If $(db)_c\ne0$ on a cube $c$, the product of its six effective transported plaquette holonomies in a compatible boundary order is $-1$. This is the exact lattice cube identity multiplied by central bits; conjugations preserve the spherical distance to identity. By triangle inequality the six SU(2) angles $\theta_f\in[0,\pi]$ have sum at least $\pi$. Put
\[
 \alpha=6(1-\cos(\pi/6))=6-3\sqrt3=0.803847577\ldots .
\]
If any angle is at least $\pi/2$, its face alone costs at least 1, larger than $\alpha$. Otherwise $1-\cos\theta$ is convex on the entire angle interval and Jensen gives $\sum_{\partial c} h_f^b\ge\alpha$. Applying the **six-face mixed-orientation** estimate,
\[
 Q((db)_c\ne0)\le C\beta^{27}e^{-\alpha\beta}.
\tag{S19.5}
\]
The factor $e^\alpha$ from $\beta-1$ and the six fixed constants are absorbed into $C$. The same $C$ can be increased to cover every finite $\beta\ge2$.

There are $4V$ cubes and $6V$ faces. Define
\[
 \delta'_V=\min(1,CV\beta^{27}e^{-\alpha\beta}).
\tag{S19.6}
\]
The probability of **either** nonclosed bits **or** any preference error in the full augmented experiment is at most $\delta'_V$, with no assumption of independent bad events. This recovers A19.5 with $\delta'_V$ throughout. In particular on its good event, $b=\widehat b,db=0$, the preferred spatial face cochain on every spatial slice is exact if and only if the magnetic period bits of $b$ vanish, permitting the three electric bits. The original magnetic sector $C_0$ is unchanged. The conditional law of Wilson bits (even if closed) is not the independent reference bit measure; the exact restriction and normalization A19.3 must still be used.

The same one-face tilt gives $d'_0=\min(1,CN\beta^{9/2}e^{-\beta})$ as an upper bound for the probability of any negative lifted spatial trace in the ordinary Wilson slice, for every finite cylinder of temporal period at least four (and then its stationary finite-spatial Perron limit). The finite-period neutral discard bound is at most $8d'_0$, with the ordinary to neutral trace comparison as above. This supplies both different uses of $d_0$ in A19.7 and A19.12.

## S19.3. Actual Perron comparison, improved passing window

For spatial side $n$, $N=n^3$, let $K_G$, $K_0$, $J$, and their tops be exactly those in adjoint19; the scalar $p=2^{-3N}\lambda_0$ is unchanged. For every integer period $P\ge4$ with $\delta'_{NP}<1$, set
\[
 \epsilon'_P=64\delta'_{NP}/(1-\delta'_{NP}).
\]
Substitution into the actual relative trace comparison A19.6 gives $\left|Z_G(P)/(2^{-3NP}W_0(P))-1\right|\le\epsilon'_P$. The proof of A19.7–9 compares the actual tops, not free rescaling; it now gives the same interval
\[
 \log(1-d'_0)\le a_*:=\log(\lambda_G/p)\le
   [B_*+\log(1+\epsilon'_P)]/P,
 \quad B_*=CN+\tfrac32\log\beta+\log(1+\log\beta).
\]
This uses $d'_0<1$; the Perron kernel inequality A19.8 and all Haar/good-fiber factors are untouched. A19.10 remains true with primes, and for even $u=2m\le P$, $u\ge4$, A19.13 likewise reads
\[
 \frac{\|(K_0/\lambda_0)^m-J(K_G/\lambda_G)^mJ^*\|_{\rm HS}}
 {\sqrt{M_0(u)}}\le
 \sqrt{8u d'_0}+\sqrt{\epsilon'_u+8u d'_0}
 +|1-e^{-m a_*}|\sqrt{1+\epsilon'_u}.
\tag{S19.7}
\]
This invokes only the same nonnegative-kernel comparison, with the retained gauge/neutral Haar isometry and the actual time-cycle traces. Neither Loewner ordering nor a pointwise envelope with an arbitrary renormalization is invoked.

For varying $\beta\to\infty$, $u\ge4$, $n\ge4$ a sufficient condition is now
\[
 \boxed{Nu(N+\log\beta)\beta^{27}e^{-\alpha\beta}\longrightarrow0.}
\tag{S19.8}
\]
Indeed write the positive expression in (S19.8) as $x_\beta$; choose $P=\lceil u(N+\log\beta)x_\beta^{-1/2}\rceil$. Then eventually $P\ge u$, $u B_*/P\to0$ and $NP\beta^{27}e^{-\alpha\beta}\to0$. Also $u d'_0\to0$ since $\alpha<1$. The relative heat ratio tends to one and the relative HS discrepancy in (S19.7) tends to zero. Either direction of seed transfer needs bounded heat and strict slack in the designated short-aspect criterion; even $u$ is needed for this HS-power formulation but not for the trace ratio.

For example $n=\exp(c\beta+o(\beta))$, $4\le u\le\eta n$ with any fixed $\eta>0$, satisfies (S19.8) if $c<\alpha/7=0.114835368\ldots$ (for subexponential $n$, the condition holds too). More generally $n=\exp(c\beta+o(\beta))$, $u=\exp(d\beta+o(\beta))$, $c,d\ge0$, suffice if $6c+d<\alpha$. The borderline is not claimed. Compare with the original $\kappa/7=(1-\sqrt3/2)/7$, six times smaller; the polynomial factor is immaterial for the strict exponential inequality. This improvement still does not imply the necessary windows hold on the unknown matched trajectory.

## S19.4. Sharper bounded-heat passing window

For an **even** time $u=2m\ge4$, A19.14 makes the longer auxiliary period unnecessary if either model has bounded heat at the passing time. To see the improved quantitative scale, retain the unnormalized operators $A=(K_0/\lambda_0)^m$ and $B=J(K_G/p)^mJ^*$ (isometric embedding and extension by zero), with $\gamma=(\lambda_G/p)^m>0$. From the two unnormalized comparisons preceding A19.13,
\[
 \|A-B\|_{\rm HS}\le e'_u\sqrt{M_0(u)},\qquad
 e'_u=\sqrt{8u d'_0}+\sqrt{\epsilon'_u+8u d'_0}.
\]
Consequently $|1-\gamma|\le e'_u\sqrt{M_0(u)}$ because their operator norms are $1,\gamma$. If $M_0(u)$ is bounded, the condition $e'_u\to0$ gives $\gamma\to1$ directly. Otherwise, if $M_G(u)$ is bounded, the relative trace comparison gives $M_0(u)\le\gamma^2 M_G(u)/(1-\epsilon'_u)$ whenever $\epsilon'_u<1$. Define $s'_u=e'_u\sqrt{M_G(u)/(1-\epsilon'_u)}$; then $|1-\gamma|\le s'_u\gamma$, hence
\[
 (1+s'_u)^{-1}\le\gamma\le(1-s'_u)^{-1}
 \quad(s'_u<1).
\]
Again $\gamma\to1$; then $M_0(u)$ is bounded too. In either case the actual normalized operators converge in absolute HS discrepancy, by the displayed bound and the factor $\gamma^{-1}$, and the actual normalized heats converge to one another. All required small errors follow if
\[
 \boxed{Nu\beta^{27} e^{-\alpha\beta}\longrightarrow0,\qquad
        \min\{M_0(u),M_G(u)\}=O(1).}\tag{S19.9}
\]
The two heat bounds can even hold on alternating subsequences: the preceding proof applies separately to each. For $n=\exp(c\beta+o(\beta))$, $u\le\eta n$, this allows $c<\alpha/4=0.200961894\ldots$ (instead of $\kappa/4$). For $u=\exp(d\beta+o(\beta))$, it suffices that $3c+d<\alpha$. Here a strict-slack bounded heat seed in **either** model passes to the other with no extra time-period cost, provided the hypotheses hold. This remains conditional on that seed; it does not bootstrap a pair of unbounded heats to boundedness or establish the seed.

## S19.5. Optional sharper polynomial price by an orientation forest

The stronger deletion price of [map19](map19.md) also applies to the adjoint model. This adaptation uses **reference Haar independence**, not independence in $Q$. In (S19.1) replace coupling 1 by 0: the original sum over the same bit at every marked face then gives $f_0(r)=1$ exactly, so the exponential parameter is now $\beta$. All folds (S19.2) remain valid at zero coupling, including the even Gram term of degree zero. For a terminal deleted orientation set $D\ne\varnothing$, run the triangular coordinate construction of M19.1 in the quotient group SO(3). Multiplication and inversion preserve probability Haar exactly as in SU(2); the retained orientation forest yields $J=\sum_{i\ {\rm nonroot}}V(1-1/n_{p(i)})$ mutually independent reference Haar plaquettes. Drop all other factors (at most one); each selected factor now has integral
\[
 \int_{SO(3)} f_\beta(r(g))\,dg
 =\int_{SU(2)} e^{-\beta}\cosh(\beta\,\operatorname{Re}g)\,dg
 =\int_{SU(2)} e^{-\beta(1-\operatorname{Re}g)}\,dg
 \le C\beta^{-3/2}.
\]
The middle equality is Haar antipodal invariance, and the last is the one-link Wilson estimate. With A19.1's lower bound and $k$ components of the retained forest,
\[
 V^{-1}\log(Z_{{\rm ad},D}/Z_{\rm ad})
 \le C+\frac32(k-1+\sum_{i\ {\rm nonroot}}1/n_{p(i)})\log\beta.
\]
As in M19.1, $k-1\le |D|/2$ for the four-axis complete orientation graph, and the sum is at most $3/n_{\min}$, where $n_{\min}=\min_i n_i$. When only spatial orientations are deleted, a retained time-centered star gives $k=1$, all $p(i)=0$, and the sum $3/u$ for time period $u$. Use the exact no-mark factor, $\mathbb E_{\rm fold}|D|=|S|/V$, as before. Thus
\[
 \mathbb E_Q e^{\beta\sum_{f\in S}h_f^b}
 \le [C\beta^{3/4+9/(2n_{\min})}]^{|S|},
 \qquad
 \mathbb E_Q e^{\beta\sum_{f\in S}h_f^b}
 \le [C\beta^{9/(2u)}]^{|S|}\quad(S\text{ spatial}).
\]
In particular a cube violation costs at most $C\beta^{9/2+27/n_{\min}}e^{-\alpha\beta}$, or $C\beta^{27/u}e^{-\alpha\beta}$ for a purely spatial cube. The latter polynomial price is bounded at $u\ge c\log\beta$ for a fixed $c>0$. Preference errors are bounded per face by $C\beta^{3/4+9/(2n_{\min})}e^{-\beta}$, or $C\beta^{9/(2u)}e^{-\beta}$ for spatial faces. The global defect bound improves to
\[
 \min(1,CV\beta^{9/2+27/n_{\min}}e^{-\alpha\beta}).
\]
Analogously M19.4 bounds the ordinary Wilson one-slice discard by $CN\beta^{9/(2u)}e^{-\beta}$, tending to $CN e^{-\beta}$ for the stationary limit at fixed $\beta,N$. The neutral finite-period version still carries the prefactor eight. These powers can be substituted at each actual period in the preceding trace/HS estimates; they do not improve the strict exponential threshold beyond $\alpha/7$ or $\alpha/4$. The simpler conservative conditions S19.8–9 above avoid any implicit dependence of $n_{\min}$ on the auxiliary period. No new continuous-heat bound is obtained.

## Limits, checks, and next obligation

Finite diagnostics in [sharpen19.py](sharpen19.py) check the exact sum/bit normalization, exponent and angle threshold, joint mixed-fold marked-face accounting (the operator fold itself is checked in audit19.py), and auxiliary-period scale arithmetic. As before, independent whole-experiment replicas multiply normalized weights and add log ratios; a union bound increases the finite defect error at most linearly in replica count. There is no independent replication at intermediate fields. A massless sign-trivial neutral oscillator can satisfy the strongest sign comparison identically and still fail the short-aspect heat seed. No lower spectral edge follows from this defect result alone. Next obligation remains bounding the continuous normalized $K_G$ heat or obtaining a still stronger **relative-rate**, not just global union-bound, comparison in the matched scaling regime. No construction, continuum uniqueness, or generalization beyond this SU(2) model follows.

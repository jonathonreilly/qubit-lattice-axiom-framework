# Repo search

Research row 2079 at `e3bdbe58c`. Searched the pinned checkout and `origin/main` (`8b11ae2bb`), `pr/10114` (`f76f6c649`), `pr/10133` (`89faef229`), `pr/10134` (`1e70c7211`) and `pr/10141` (`c73ad7b17`). The row-specific prior file is absent.

- The five-ref searches used adjoint-summed, two-cutoff vacuum, calibration root, frozen side, cubic seed, first-passage seed, pressure excess, cubic defect and cutoff summability. A follow-up for a common pressure level, intersecting pressure intervals, interlacing of pressure, radius bracket and frozen-side carry returned no matches. The pressure-profile search also hit the simulator controls in `docs/EXPONENTIAL_SCALAR_COMPOSITE_CHARGE_BOUNDED_THEOREM_NOTE_2026-10-14.md` 319–325 on all five refs. Its pressure profiles are synthetic inputs to static and dynamic fixtures.
- **CITED.** A scoped follow-up for BASE-Phi, pressure excess, bulk cancellation and two-cutoff comparison found `origin/main:research/mass-gap/library/gap-phys-seed.md` 281–294, 408–420. Lemma Z3 bounds the full cube pressure excess by \(1024 u^{2^i}/5041\) above a thermal seed of strength \(u<1\), in the \(i\)-th dyadic band. The same note sums normalized cubic defects to recover the excess. BASE-Phi asks for a uniform upper bound at one side. The check in `research/mass-gap/library/gap-phys-seed-check.md` 94 requires APR in its separate monotonicity argument. The response comparison cited in `research/ym4d/gates/layer-part-ref.md` 183 on main and PR 10141 concerns tempered profiles. It does not compare the four Wilson masses in (J).

## Existing inputs

- **CITED.** Rows 1332/1335 give Theorem T for all its first-passage data. For a nonempty finite base supremum, row 1392 gives the exact additive margin \(\sup_{K\ge K_0} M_K-M_{K_0}\) for its one-base comparison. That criterion uses the same defect at both ends. Rows 2048/2059, correction C12, fix the tolerance and the physical side before the finer tests. Row 2074, item 4, checks the slab exit on its rounded side. The slab start, net step and physical exit have their own hypotheses. The output of an exit here is the full, periodic, untwisted Wilson defect. [Theorem T](gap-shrink-box-check-astra.md) · [Row 1392](gap-univk-rate-check-astra62.md) · [Frozen tree](gap-crux-skeleton-combined.md) · [Row 2074](gap-p4-slab-carbon-check-astra62.md)
- **CITED.** Row 2065 proves the total-mass identity U1. Row 2070, (13)–(14), compares the original difference with the two independent adjoint sums, including their six period tests. The error divided by \(q^4m^4\) is at most \(\tfrac72(1+L^{-32})h^{-32}\). Row 2075 (A), (F), (G) gives the large-side bound for the original Wilson mass. Its (J) asks for the comparison at the two specified release roots on the remaining sides. [Row 2065](gap-uvrate-astra62.md) · [Row 2070](gap-onecell-astra62.md) · [Row 2075](gap-adjoint-astra62.md)
- **CITED.** The November 8 inventory, §13, concerns the same signed vacuum entry in a healed history. The registry assigns CA-III §9.5's field-independent remainders and kept factors. These are local data on aligned runs. This row concerns pressure as a function of torus side after integration. [Prior inventory](prior/repo-search-2026-11-08.md) · [Registry](open-registry.md)

Ethan Sussman and Levent Alpoge wrote the outline and account with Claude and Codex. Their E2 requires a bracketed tuning map on an admitted interval. E3 requires summable differences of marked correlations at matched coupling. E4 requires compatibility of calibrations. CA-III labels the comparison of field-independent remainders outstanding. Tadeusz Bałaban's CMP 122b, Theorem 1, gives the CMP 119 density bounds, including large-field operations, on a run whose couplings stay weak. These statements enter here at their quoted scopes. [Outline, 4195–4248](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L4195-L4248) · [CA-III, 43702–43732](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L43702-L43732) · [CA-I, 4209–4240](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L4209-L4240) · [Bałaban source record](lit-balaban.md)

## Pressure at one cutoff

Fix the six witnesses of Theorem CUB before testing tori. In particular the strictly increasing sequence of cutoffs is fixed throughout. Write \(b_K=\mathrm{betaAt}(L,M,K,g_0)\), \(h=L^{K-k_T}\), and \(m=nL^{k_T}\) for the terminal side corresponding to physical side \(n\). For integer \(u\), let \(F_K(u)=\log Z_{b_K}(uh)\) and \(\Phi_K(u)=q^4F_K(u)-F_K(qu)\). Use normalized link Haar measure and all Wilson fields. Put \(f_b=\inf_{x\ge3}x^{-4}\log Z_b(x)\), with the infimum over integer cubes. Define

\[
 E_K(u)=F_K(u)/u^4-h^4 f_{b_K},\qquad
 H_K(u)=u^4 E_K(u),\qquad
 A_K(u)=E_K(u)-E_K(qu)=\Phi_K(u)/(q^4u^4).
\]

**PROVED from the positive Wilson transfer.** \(E_K(u)\) is nonnegative and nonincreasing where \(uh\ge3\). In one direction with transverse volume \(V\), the log pressure per site is \(V^{-1}\log\|(\lambda_i)\|_t\) at length \(t\), for the nonnegative eigenvalues of the same transfer. This decreases with \(t\). Apply this in each direction. The action bound \(0\le\sum_p a_p\le12x^4\) makes the infimum finite. Cofinal cubes approach it, so it agrees with the bulk pressure in row 2075 (F). In particular \(E_K(u)\to0\) as \(u\to\infty\) at fixed cutoff. The exact identity for \(A_K\) cancels the bulk pressure. [Outline GL8](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2313-L2336) · [Rectangular transfer and pressure, row 1335](gap-shrink-box-check-astra.md)

## A finite pressure interval at each radius

Take odd admissible \(L\ge13\), \(q=L^3\), \(Q=q^4\), and a fixed \(k_T\). Write \(h_K=L^{K-k_T}\), with \(K\ge k_T\). Let \(\mathcal U\) consist of the admitted terminal sides \(u=L^{k_T}n\) with \(n>0\) even on which the test is to run. Use a family closed under multiplication by \(q\). Both the full even-side family and the compatible sides \(n=2L^v\) above a floor have this property. On a restricted family the exit used below must belong to it. Each mass uses the full periodic integral on its own torus.

Fix \(0<\gamma<1/2\) before selecting an exit. Also fix \(K_{\rm tail}\ge k_T+1\) from which \(1\le b_K\le L(K+1)\) and row 2075 (F) holds at all cube sides \(x\ge h_K\). This onset exists by the calibrated slope and the size floor in (F). Every onset below is chosen before the exit. For \(u\in\mathcal U\) put
\[
 \tau=(q-1)/81,\qquad \eta=\tau/(8Q),\qquad
 t_K=\min\{t\in\mathbb N:q^t\ge h_K^5\},\qquad
 R_K(u)=q^{2+t_K}u .
\]
This minimum exists since \(q>1\). Use \(p_K(v)=F_K(v)/v^4\). Measure three tori at the **same** \(b_K\). In units of the middle torus their two pressure differences are
\[
 Y_K(u)=(qu)^4[p_K(qu)-p_K(R_K(u))],\qquad
 X_K(u)=(qu)^4[p_K(u)-p_K(R_K(u))].                         \tag{1}
\]
They satisfy \(0\le Y_K(u)\le X_K(u)\), and the interval width \(X_K(u)-Y_K(u)\) equals \(\Phi_K(u)\). The reference side is in the proved large-side range on the late tail, since \(a_K\le1\) there. The three masses in (1) are finite. No infinite-volume free energy is needed to form the interval.

**GUESSED, single-cutoff inequalities for Wilson SU(2).** There are a finite \(K_B\ge K_{\rm tail}\) and numbers \(c(u)\in\mathbb R\), one per \(u\in\mathcal U\), such that
\[
 \boxed{\quad Y_{K_j}(u)-\eta\ \le\ c(u)\ \le\ X_{K_j}(u)+\eta
 \quad(K_j\ge K_B,\ u\in\mathcal U,\ u\le h_{K_j}^{\gamma}).\quad}   \tag{2}
\]
The same number must pass all the eligible tests at its radius. It may vary freely with the radius. It has no prescribed small value. Thus (2) asks whether a pressure level lies between the pressures at two different sizes, up to a fixed error. The width of this interval can be large or can alternate as the cutoff changes. Neither endpoint is required to converge. Positivity orders the two endpoints of each individual interval. It leaves open whether the intervals from different runs share a level.

## From an exit to one frozen side

**PROVED, route (b).** Fix the calibrated witnesses and the other hypotheses of `CubicSeed.massGap_of_cubic`. Assume (2). It suffices to have **one** index \(j_*\) with \(K_*=K_{j_*}\ge K_B\) and one admitted \(m=L^{k_T}n_*\) such that
\[
 N=mh_{K_*}\ge3,\qquad qm\le h_{K_*}^{\gamma},\qquad
                 \Phi_{K_*}(m)\le\tau .                            \tag{3}
\]
Then at the fixed physical side \(n_0=q^2n_*\), **every** \(j\ge j_*\) satisfies the CUB test, with its original dilation \(q\).

Use the full periodic transfer at the **exit coupling alone**. Write \(S(t;B)\) for the sum of the excited eigenvalues to the power \(t\), divided by the top eigenvalue to that power. The positive trace and exchange of axes give row 1930's CP inequality
\[
 (q-1)\log[1+S(N;(qN)^3)]\le \Phi_{K_*}(m).
\]
Here the three spatial changes take the cube of side \(N\) to the spatial box \((qN)^3\) at time \(N\). In the last time change the top cancels and the excited sum decreases. This is the full untwisted transfer used by Z3. Condition (3) gives \(\log(1+S)\le1/81\), hence \(S(N;(qN)^3)\le1/80\), since \(e^x\le(1-x)^{-1}\) for \(0\le x<1\) by the positive series. Put \(d=\lfloor q/2\rfloor\) and \(N'=qN/2\). The even side \(N\) makes \(N'\) integral. For normalized eigenvalues \(r_i\in[0,1]\),
\[
 s=S(N';(2N')^3)=\sum_i r_i^{N'}
     \le \sum_i(r_i^N)^d\le\Big(\sum_i r_i^N\Big)^d\le80^{-d}.
\]
The middle inequality follows by expanding finite nonnegative sums and taking their increasing limit. [CP, rows 1930/1932](../ym4d-term/GapChain/CubicDefect.lean#L57) · [Scope check](gap-term-repair-fable-check-astra62.md)

Since \(q\ge256\), we have \(d\ge128\), \(q\le 3d\), and \(2^d\ge d^2\) for \(d\ge4\). The last bound starts at 4 and persists since \((d+1)^2\le2d^2\) there. Thus
\[
 80^d\ge(2^d)^6\ge d^8 2^{2d}
       > 2^{31}d^8\ge128\cdot162\,q^8 .
\]
For the last step use \(162<2^8\) and \(q<4d\). In particular \(5041s<1\). At the **first** dyadic endpoint \(2N'=qN\), Lemma Z3 of row 720 gives \(H_{K_*}(qm)\le128s\). This uses the Wilson shape inequalities and Theorem S on that one run. Thus
\[
                  H_{K_*}(qm)\le \frac{\tau}{2Q^2}.                 \tag{4}
\]
Indeed \(128s<1/(162q^8)\le\tau/(2Q^2)\). The positive trace is symmetric in the axes. The action bound gives finite pressure infima for each pair of spectator sides, as required by the shape theorem. [Row 720, Lemma Z3](gap-phys-seed.md#L281) · [Endpoint constants, check of Z3](gap-phys-seed-check.md#L56) · [Theorem S and its hypotheses, check 1335](gap-shrink-box-check-astra.md#L23)

Now freeze \(u=qm\). Let \(K=K_j\) for any \(j\ge j_*\). Strict increase of the witness sequence gives \(u\le h_{K_*}^{\gamma}\le h_K^{\gamma}\). At the base, \(X_{K_*}(u)\le QH_{K_*}(u)\), since the subtracted finite-torus pressure is at least the bulk value. At the finer cutoff, \(R_K(u)\ge q^2u\), so pressure monotonicity gives \(\Phi_K(qu)\le QY_K(u)\). The upper and lower tests in (2) use the same \(c(u)\). Consequently
\[
 \Phi_K(qu)\le Q [X_{K_*}(u)+2\eta]
       \le Q^2 H_{K_*}(u)+2Q\eta\le 3\tau/4<\tau .                 \tag{5}
\]
Both uses of (2) are at the one frozen \(u\). The physical side tested in (5) is \(qu/L^{k_T}=q^2n_*\), positive and even. This proves `CubicSeedAlong` on the original \(K_j\). With the release hypothesis `Inputs L M g₀ K ν S`, the existing theorem gives `HasMassGap (centredOf S) (gapRate (2*q*n₀))` and `HasUniqueVacuum (centredOf S)` on the specified release witnesses. [Theorem CUB, rows 1930/1932](../ym4d-term/GapChain/CubicSeed.lean#L205)

**CITED and PROVED, fit to row 2074.** Keep its start at the precision used for every slab step, its net decrement and its exit on the actual rounded periodic cube. Write \(r=g_1/\kappa=3/(2+3\eta_0)\), with \(0<\eta_0\le1/3\). Then \(1/2-(r-1)=9\eta_0/[2(2+3\eta_0)]>0\). Item 4 gives \(n_{*,j}\le2+C_\epsilon L^{(r-1+\epsilon)K_j}\) for every \(\epsilon>0\), eventually. Choose \(r-1<\gamma<1/2\), then \(0<\epsilon<\gamma-(r-1)\). With \(m_j=n_{*,j}L^{k_T}\) the ratio \(qm_j/h_{K_j}^{\gamma}\) tends to zero. Indeed both terms of the upper bound after division are constant multiples of negative powers of \(L^{K_j}\). Thus unboundedly late such exits supply (3), even if their sides never repeat. More generally Form A needs just one eligible exit after the onset in (2). The constants, side family and tolerance in (2) precede that choice. [Row 2074, item 4](gap-p4-slab-carbon-check-astra62.md)

There is also a direct illustration of the room inside an exit. At its cutoff take even \(n_*\le n'\le2n_*\) and dilation \(s=256\). Since \(s n'\le q n_*\), monotonicity bounds the pressure drop on \([n',sn']\) by the drop on \([n_*,qn_*]\), in physical-side coordinates. Multiplication by the new volume gives a defect at most \((2s/q)^4\tau\le(s-1)/81\). For the last inequality use \(q\ge13^3>4s\), so \(16s^4(q-1)/q^4\le s/4\le s-1\). This side interval uses only the finite Wilson transfer. Formula (5) keeps the original dilation and so also works on the sparse compatible family.

## Strength of the new input

**PROVED.** Row 2075 (J), on its stated calibrated family, implies (2), using the bounds already proved on its complement. The proof accounts for the volume subtraction in (1). A fixed-torus bound on a single cubic defect would not by itself identify a bulk term.

Assume (J) just for this comparison of hypotheses. Put
\[
 B=\max\{2^{37}L^3,\ C_*+\tfrac72(1+L^{-32})\},\qquad D=2^{37}.
\]
For every sufficiently late \(K\) and every admitted \(v\in\mathcal U\),
\[
 |A_{K+1}(v)-A_K(v)|\le B h^{-2},\qquad h=h_K.                    \tag{6}
\]
On \(v<h^5a_K\) use row 2070 (14) for the unrestricted masses and (J). The smaller error contains \(h^{-32}\le h^{-2}\). On \(v\ge h^5a_K\) use row 2075 (A), whose adjoint version on the intervening range is (G). Here \(a_K=\max_{i=0,1} b_{K+i}^{-3/16}\le1\) eventually by the calibrated slope. Row 2075 (F), independently of (J), gives
\[
 0\le E_K(y)\le D h^3 b_K^{-3/16}/y,\qquad
 0\le E_{K+1}(y)\le D L^3 h^3 b_{K+1}^{-3/16}/y                  \tag{7}
\]
for \(y\ge1\) on the late tail. Its finite-size floor is polynomial in \(b_K\). The factor \(h_K\) eventually exceeds it at the two roots, as shown in that row.

For fixed \(u\) telescope the **spatial** differences from \(u\) to \(y=q^{t_K}u\) at both cutoffs. There are \(t_K\le1+5\log_q h\) terms. Their differences cost at most \(t_K B h^{-2}\) by (6). The two nonnegative remainders in (7) differ by at most \(D L^3 h^{-2}\), since \(y\ge h^5\). Hence
\[
 |E_{K+1}(u)-E_K(u)|
 \le [B(1+5\log_q h)+D L^3]h^{-2}.
\]
Thus \(E(u)=\lim_{K\to\infty}E_K(u)\) exists on this family. With \(z=L^{-2}<1\), the tail is bounded uniformly in \(u\) by
\[
 |E_K(u)-E(u)|\le T_K=
 h^{-2}\left[
 \frac{B(1+5\log_q h)+D L^3}{1-z}
 +\frac{5B(\log_q L)z}{(1-z)^2}\right].                             \tag{8}
\]
To sum, use \(h_{K+i}=hL^i\), \(\sum_{i\ge0}z^i=(1-z)^{-1}\) and \(\sum_{i\ge0}i z^i=z/(1-z)^2\), the latter from differentiating the convergent power series. The logarithm in (8) pays for summing cubic contrasts up to the outer reference.

Choose \(c(u)=(qu)^4 E(qu)\). The lower test for \(c\) follows from \(E_K(R_K)\ge0\) and (8). For the upper test use \(E_K(qu)\le E_K(u)\) and restore the removed \(E_K(R_K)\le D h^{-2}\) by (7). Both tests hold when
\[
                 Q h^{4\gamma}\,[T_K+D h^{-2}]\le\eta .              \tag{9}
\]
This is a uniform eventual condition because \(4\gamma<2\). Indeed the left side is at most a constant times \((1+K-k_T)L^{-(2-4\gamma)(K-k_T)}\), whose successive ratio tends to \(L^{-(2-4\gamma)}<1\). This proves the asserted implication, with no use of a seed or of (3). The derivation of (5) takes (2) as input and uses no small-side two-cutoff estimate.

**PROVED, allowed error in the physical scale.** For example, a single-run supplier could give a nonincreasing function \(P\) on real radii. Suppose for each eligible \(u,K\) and each \(v\in\{u,qu\}\) there is \(1\le\theta_{K,v}\le q\) with
\[
 \left|E_K(v)-P(\theta_{K,v}v)\right|\le \eta/[2(qu)^4].
\]
The factors can vary with both arguments without a limit. At \(v=u\) the profile is sampled at or below \(qu\). At \(v=qu\) it is sampled at or above \(qu\). Thus \(c(u)=(qu)^4P(qu)\) satisfies (2) once \((qu)^4E_K(R_K(u))\le\eta/2\). This last bound follows on the window from (7) alone. Equation (8), if (J) holds, also gives this supplier with \(\theta=1\) (extend the monotone limit from its integer domain by a monotone step function). Row 2061 proves a compact running-coupling window and a conditional bounded first-passage lag. A common pressure profile does not follow from its coupling window. [Row 2061](gap-scalelock-astra62.md)

## Two polynomial inequalities at one root

A weaker input than (2) suffices. It needs one choice per physical radius and tests only two unnormalized polynomial partition functions at a time.

**CITED and PROVED.** Use the positive plaquette polynomial of rows 1348/1350 and the rational Haar moments of row 2055. Choose \(d_\eta=\min\{d\in\mathbb N:2^d\ge48Q/\eta\}\) and \(D_K=12L(K+1)+d_\eta\) before evaluating any root. Row 2065 gives \(b_K/(K\log L)\to11/(3\pi^2)<1\), so \(b_K\le L(K+1)\) on a late tail. The chosen \(K_{\rm tail}\) has this property. Since \(2^L\ge L\) by induction and \(h_K\le L^K\), \(D_K\ge12b_K\) and \(2^{D_K}\ge 48Qh_K^6/\eta\). For a terminal side \(v\), define the polynomial in a free variable \(b\)
\[
 P_{K,v}(b)=\int \prod_{p\text{ on }(vh_K)^4}
       \sum_{a=0}^{D_K}\frac{[b(1+\tfrac12\operatorname{tr}U_p)]^a}{a!}\,dU.
\]
The degree is fixed while \(b\) varies in this definition. Its coefficients are nonnegative rationals. Nonnegativity follows from \(1+\tfrac12\operatorname{tr}U_p\ge0\). For rationality, quaternion products and conjugation have integer coordinate polynomials. Integrate each link monomial using the spherical Haar moments. For even component degrees \(2a_i\) the moment is \(\prod_i(2a_i-1)!!/[2^A(A+1)!]\), \(A=\sum_i a_i\). Odd component degrees give zero. This also defines \(P\) without quadrature nodes. At the specified root \(F_K(v)-[\log P_{K,v}(b_K)-12b_K(vh_K)^4]\) is in \([0,6(vh_K)^4 2^{-D_K}]\). This uses (18) of row 1348 pointwise on every plaquette, including large fields. [Row 1348, (18)–(20)](gap-blockstep3-astra62.md#L257) · [Check 1350](gap-blockstep3-check-opus.md#L114) · [Row 2055, Haar moments](gap-driftcal-astra62.md#L262)

Let \(d_K=(R_K(u)/(qu))^4\), an integer independent of \(u\). Write \(P_v=P_{K,v}(b_K)\) and \(R=R_K(u)\) inside a test. With this notation define \(\widehat X,\widehat Y\) by
\[
 d_K\widehat X=\log(P_u^{Qd_K}/P_R),\qquad
 d_K\widehat Y=\log(P_{qu}^{d_K}/P_R).
\]
The exponential bulk factors cancel exactly. After division by terminal site counts the three log errors belong to the same interval of width \(6h_K^4 2^{-D_K}\). Their differences in (1) therefore give
\[
 |X_K(u)-\widehat X|,\ |Y_K(u)-\widehat Y|
      \le6(quh_K)^4 2^{-D_K}\le\eta/8 .
\]
Here \(u^4\le h_K^{4\gamma}\le h_K^2\). The error bound is independent of the size of the third torus after normalization.

**GUESSED, remaining Wilson input.** There exists \(K_B\ge K_{\rm tail}\) such that for **each** \(u\in\mathcal U\) at least one of the following inequalities holds at **every** eligible witness \(K=K_j\ge K_B\) with \(u\le h_K^\gamma\). The choice goes outside the quantifier over \(j\).
\[
 \begin{array}{ll}
 \text{inner lower bound:}& P_u^{Q d_K}\ \ge\ (1+5\eta)^{d_K}P_R,\\[2pt]
 \text{outer upper bound:}& P_{qu}^{d_K}\ \le\ (1+15\eta/2)^{d_K}P_R .
 \end{array}                                                          \tag{10}
\]
All coefficients and thresholds in these polynomial sign tests are rational. The argument is the actual positive real root \(b_K\). No approximation to it has been made. Both the degree and the volume grow with the cutoff in (10).

**PROVED, (2) implies (10).** For \(0\le a\le8\),
\[
                 a\eta-\eta/8\le\log(1+a\eta)\le a\eta .
\]
Integrating \(1-x\le(1+x)^{-1}\le1\) on \([0,a\eta]\) bounds the loss by \(a^2\eta^2/2\le32\eta^2<\eta/8\), since \(\eta<1/648\). If \(c(u)\ge25\eta/4\), the upper test in (2) gives \(\widehat X\ge41\eta/8\ge\log(1+5\eta)\) throughout the window. This gives the first inequality. If \(c(u)<25\eta/4\), the lower test gives \(\widehat Y\le59\eta/8\le\log(1+15\eta/2)\). This gives the second. Thus the inputs in (10) are consequences of (J) and the already proved large-side estimates.

**PROVED for Wilson without (J) or (2).** At each individual eligible cutoff at least one polynomial inequality in (10) holds. Indeed \(\widehat Y\le\widehat X+\eta/4\) by \(Y\le X\) and the two truncation errors. If the inner test fails, \(\widehat Y<5\eta+\eta/4<59\eta/8\), so the outer test holds. A failure of the uniform choice at a radius therefore requires two distinct eligible cutoffs. At one, say \(i\), the inner test must fail. At the other, say \(j\), the outer test must fail. In particular \(Y_{K_j}(u)-X_{K_i}(u)>17\eta/8\), by the same log bounds and the two errors. There is no required ordering of these indices. Signs at a single root, including large fields, already have this overlap.

**PROVED, (10) and (3) suffice without (2).** At the frozen \(u=qm\) the exit and (4) give \(X_{K_*}(u)\le4\eta\). Hence \(\widehat X\le33\eta/8<39\eta/8\le\log(1+5\eta)\). This single index rules out the inner lower bound for that radius. The outer upper bound now holds for every \(j\ge j_*\). At each such index,
\[
 \Phi_{K_j}(qu)\le QY_{K_j}(u)
      \le Q[\log(1+15\eta/2)+\eta/8]
      \le (61/64)\tau<\tau.                                           \tag{11}
\]
This gives the same \(n_0=q^2 n_*\) and the original release witnesses. The choice in (10) cannot be made separately at each cutoff. It expresses the remaining uniform physical information.

## Logical strength and the remaining Wilson estimate

**PROVED for a comparison class.** The polynomial alternatives do not imply a two-cutoff rate even for positive axis-symmetric transfers with exact polynomial masses. Give each site one of two labels and require adjacent labels to agree. Give the first label weight 1 and the second weight \(w_K=\exp(-\lambda_K/h_K^4)\) per site. The partition polynomial on a connected torus of volume \(V\) is \(1+w^V\). The two nonzero transfer entries on transverse volume \(B\) are \(1,w^B\), on its diagonal. Thus the exact cube log mass at terminal side \(v\) is \(g_\lambda(v)=\log(1+e^{-\lambda v^4})\) and the bulk log pressure is zero. Equations (1) and (10) use those polynomials with zero approximation error.

Take all successive cutoffs as witnesses and alternate \(\lambda=1,2\). For each \(u\), take \(c(u)=g_1(qu)\). Then \(Y\le g_\lambda(qu)\le c(u)\) and \(X\ge (Q-1/d_K)g_\lambda(u)\ge c(u)\), since \(Q-1/d_K\ge1\) and \(\lambda\le Q\). Hence (2) and (10) hold. Yet \(\Phi_\lambda(v)=Qg_\lambda(v)-g_\lambda(qv)\) has derivative in \(\lambda\)
\[
 Qv^4\big[(1+e^{\lambda Qv^4})^{-1}-(1+e^{\lambda v^4})^{-1}\big]<0 .
\]
At each fixed \(v>0\) the adjacent normalized difference has a fixed positive magnitude. This violates (6) for every finite \(B\). The analogous growing-side estimate still holds on \(v\ge h^5a_K\) of row 2075. Indeed \(0\le\Phi_\lambda(v)\le Q\log2\), while \(v^4h^{-2}\ge h^{18}a_K^4\to\infty\), since the reference calibration has \(b_{K+i}\le C(1+K)\) for \(i=0,1\). This separates the scalar hypotheses within this comparison class. It makes no claim about failure of (J) for Wilson.

Conversely, frequent cubic seeds alone do not supply (10). Fix an admitted \(u_0\) and alternate two positive rates. Choose \(\lambda_{\rm slow}\) so small that \(g_{\rm slow}(qu_0)>\log(1+15\eta/2)\) and \(\lambda_{\rm fast}\) so large that \(Qg_{\rm fast}(u_0)<\log(1+5\eta)\). They exist by the limits \(\log2\) and zero. At \(u_0\) the inner bound fails at every fast cutoff. On the slow subsequence \(Y=g_{\rm slow}(qu_0)-g_{\rm slow}(R)/d_K\to g_{\rm slow}(qu_0)\), so the outer bound also fails arbitrarily late. Nevertheless \(0\le\Phi_\lambda(v)\le Qg_{\rm slow}(v)\to0\) uniformly in the two rates. A sufficiently large fixed admitted side passes even the half-tolerance exit at **all** cutoffs. This also separates (10) from propagation of a seed at a single chosen side.

**ARGUED, source scope.** In CA-III §9.98 the one-run volume comparison bounds a pressure drop per reference volume by \(((2L-1)/(L-1))^4(\mathsf B+\bar\delta)\) under its stability and vacuum hypotheses. Row 1933 identifies the comparison and its even cell-count condition. The bound controls one sign and has no decay in the smaller side. Conversion to the middle-torus units in (1) multiplies a pressure per terminal cell by \((qu)^4\). This leaves the uniform choice in (10) open. The outstanding Wilson statement is precisely (10) at the actual \(b_{K_j}\), with one choice per radius, including all large fields. [Row 1933, item 2](gap-wrap-read-luna.md#L100) · [CA-II, rectangular trace](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L141019-L141035) · [CA-III, volume comparison](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L73906-L73960)

**Verification.** The proofs and both comparison examples above are analytic. No computation supplies a premise. The optional Lean source covers the common-level choice, its integer coefficient margins, the frozen side and the frequent-index implication. Its intended trusted base is the Lean 4.36.0 kernel and Init. The source requests an axiom report for each declaration. The replay script passed shell syntax checking. Local replay stopped before elaboration because the compiler was unavailable, so those declarations have no reported kernel result here. [Lean source](../ym4d-uvfix/PressureInterval.lean) · [Replay script](../ym4d-uvfix/replay.sh)

## Summary

**PROVED.** Fix the calibrated SU(2) witnesses, \(q=L^3\), \(0<\gamma<1/2\), and a common onset for (10). A single admitted periodic exit (3) at or above that onset fixes \(n_0=q^2n_*\) before any finer test. Under (10), every \(j\ge j_*\) has defect at most \((61/64)(q-1)/81\) at that same side. Row 2074's side growth fits this window. Row 2075 (J), combined with its proved growing-side bounds and row 2070's error, implies (10) without an exit. The comparison examples distinguish these statements at the level of positive transfer data.

RESULT: Route (b) gives a proved conditional passage to Theorem CUB. The new input is the uniform choice of one polynomial inequality per radius in (10). Establishing that choice for the calibrated Wilson trajectory, supplying the physical exit, proving (J), and the Clay existence and gap problem remain open.

## Repo search

Row 1733. Codex, gpt-6.2-astra xhigh queue. Cross-provider research check of Claude Fable 5.2's [row 1730](gap-largen-t1c-fable.md) at `ad30119be`. Line numbers below refer to that file. This check grants no scientific status.

The lead searched main and PRs 10114, 10133, 10134 and 10141. The November 8 digest concerns earlier targets. I opened PR 10114's `MASS_GAP_LOCAL_BLOCK_ASTRA.md` 106–149 (one-step transfer correlation and Haar trace variance) and `CODEX_REVIEW_C2.md` 138–142 (winding of spatial currents). A targeted search of the YM4D paths on those five refs also found PRs 10114 and 10133’s identical review at CODEX_REVIEW_OFFGLOB.md line 326, a sign in a log-coordinate Ward identity. None supplies the determinant-charge response. The target-specific prior file was absent. The registry has no entry for this check. The closest sources are [check 1727, §6](gap-largen-ps7-fable-check-astra62.md) on differentiating the planar equation and [check 1729, §§1–7](gap-largen-t1-fable-check-astra62.md) on the homogeneous Wilson fibre, the local source, the centre norm and the conditional floor. I use these results. [Row 1734, §§3–4](gap-largen-vort-fable.md) already examined the proposed winding statements. Row 1736 owns the search for a conversion theorem. Here the question is whether row 1730 stated and used these inputs correctly.

I searched the outline chunk index, its obligations and the CA-I 4.12–4.19 index for the response, finite-rank loop equations, determinant charge, plaquette winding, mergers and pinning. The nearby gap example (outline 588–599) distinguishes decay from a spectral gap. CA-I 2705–2710 lists the scope of its theorem. The outline’s “merger” at 18576–18585 assigns leaves in a history tree. These passages concern different objects. Credit for those texts belongs to Ethan Sussman and Levent Alpoge, with Claude and Codex as authors, revision `31a47c543775`.

The check proceeds from the homogeneous row to the sourced odd row, then to winding, the merger bound and conversion. The independent arithmetic test must reproduce the signed charge moment and the direct Ward defect coefficient by coefficient at ranks 2, 3 and 4. Reversing the determinant sign must change the first nonzero coefficient. PROVED below means a written argument in its stated domain. CITED identifies a source. ARGUED and GUESSED mark steps without a proof.

## 1. The three contractions and the determinant charge (lines 37–94)

**C1 — HOLDS for the raw homogeneous equation. (R0) — HOLDS AFTER CORRECTION. PROVED.** Put $q_l=\mathrm{Tr}(U_l)/N$, $F=q_1Y$, $n=n_e(l_1)>0$, and $t_i=t_e(l_i)$. Here and below use the ambient trace words as extensions off $SU(N)$. The central generator omitted from the orthonormal unitary basis is $iI/\sqrt N$ in the metric $-\mathrm{Tr}(XY)$. Removing it from the self, spectator and action contractions in [row 1724, lines 63–72](gap-largen-t1-fable.md) gives, after division by $n$,

$$
 \frac{t_1}{i nN^2}\rho\bigg(
 i t_1 F+i q_1\sum_{i\ge2}t_i q_iY_i
 +F\frac{iN^2\beta}{2}\sum_{p\ni e}(q_p-q_{p^{-1}})\bigg)
 =\frac{t_1}{i nN^2}\zeta_e(F).
$$

This checks the signs of all three terms. The joined trace uses the unitary exchange tensor and survives in both groups. For $M$ raw copies of the same plaquette, the scalar coefficient is $M/N^2$. At $M=N^2$ it cancels the original diagonal. The other contractions still act. This is a coefficient cancellation, with no spectral conclusion.

In the **centred** equation, expansion of the action contraction also gives a constant $A_W\rho(Y)$, where
$$
 A_W=\frac{\beta t_1}{2n}W(l_1)\sum_{p\ni e}\big(W(p)-W(p^{-1})\big).
$$
Row 1724 already cancelled this constant using its **full** planar equation. Thus line 59 needs $-A_W\rho(Y)$ on the right when it restores the raw defect. It holds as printed on a common unitary-form background, in particular for inversion-even plaquette means, or when $\rho(Y)=0$. The general background of row 1724 line 59 assumes only the special-unitary planar equation. The group also enters the law, the background and the admissible responses. C1 counts explicit contractions on the same words. In line 178 the term on the right contains $+i\beta(t_1/n)W(l_1)\rho(J_eY)$ for an even background. Moving it to the left changes its sign. Its coefficient supplies no smallness or dominance estimate.

**C2 (CR) — HOLDS. C3 (conditional first moment) — HOLDS. Their extension to all sourced responses HOLDS AFTER CORRECTION. PROVED.** For $d q_i=i t_i q_i$ and $dS_e=-N^2\beta J_e$, $J_e=\sum_p\Im q_p$, the product rule gives $N^2\beta\rho(YJ_e)=\rho(dY)-\zeta_e(Y)$. This holds for any linear response on the indicated extensions. An ambient derivative depends on that extension. For example, $\det U_e-1$ is zero on $SU(N)$ and has derivative $iN$ there.

Fix the exterior and let $g(\phi)=\int_{SU(N)}G(e^{i\phi}V)\,dV$, with $G=F e^{S_e}$. On each fixed complex strip the continuation using inverse entries is bounded. Shifting the Fourier contour gives absolute convergence even after one derivative. Haar disintegration and the period $2\pi/N$ identify the coefficient at $kN$ with $m_k(G)=\int_{U(N)}G(U)\det(U)^{-k}\,dU$. Evaluation and differentiation at zero give $\sum_k m_k(G)$ and $iN\sum_k k m_k(G)$, respectively. Divide the latter by $\sum_k m_k(e^{S_e})>0$ to get the conditional expectation $\Xi_F$. These are Fourier coefficients, which may be complex or zero. Only frequencies divisible by $N$ are allowed. For the unitary integral the **unweighted** derivative integrates to zero. Its auxiliary coefficients $m_k$ can still be nonzero.

The formula $\zeta_e(F)=\rho(\Xi_F)$ requires a signed mixture of common Wilson fibres. It applies to two exterior laws or to a source away from $e$. At a source on $e$ the exact unscaled covariance formula is
$$
 \zeta_e^\rho(F)=\zeta_e^\mu(gF)-E[g]\zeta_e^\mu(F)-E[F\,dg].
$$
Thus even on $U(N)$ one has $\zeta_e^\rho(F)=-E[F\,dg]$ in general. The sourced loop equation also contains $E[Y\Gamma_e(q_1,g)]/(nN)$. Removing the central generator from this source adds $t_1 E[F\,dg]/(i nN^2)$ to the unitary source. Together with the defect this leaves the determinant moments for $gF$ and $F$ with their proper weights. For a scaled covariance multiply all source terms by $N^2$. Check 1729 §2 supplies the separate joined-trace source.

**Lines 92–93 — HOLDS AFTER CORRECTION. PROVED.** A charge $kN$ monomial needs at least $N|k|$ link letters. The Gibbs exponential contributes letters too. For the staple convention $q_p=\mathrm{tr}(U_e B_p)$, put $B=\sum B_p$. The leading $k=1$ term for $F=1$ is $(N\beta/2)^N\det B/N!$. The alternating tensor is the sole copy of the determinant in $V^{\otimes N}$, and the map $B^{\otimes N}$ acts there by $\det B$. A short observable can have a defect under the tilted law. The derivative for $F=1$ is the derivative of a periodic log partition function and has zero period average. Its magnitude also depends on the singular values of the staples. For example in $SU(4)$ take two pairs $A,A^{-1}$ and one pair $iA,iA^{-1}$, with $A=\operatorname{diag}(e^{it},e^{-it},e^{it},e^{-it})$. Their sum is $(4+2i)\cos t\,I$. For $0<t<\pi/2$ the phase of its determinant is fixed. The leading term of $\Xi_1$ is proportional to $\Im\det B$, nonzero and varying as $\cos^4t$. The phase alone cannot specify this conditional row. When $\det B=0$ that phase is undefined.

## 2. Independent rank check (lines 95–99)

**HOLDS. PROVED for the finite arithmetic specified below.** Write $T=\mathrm{Tr}\,V$ and $x=N\beta/2$. At zero tilt let $H_{ab}$ be the special-unitary Haar moment of $T^a\bar T^b$. I used two different constructions.

* The Python check walks the dominant weights. Start at $(0,\ldots,0)$. Tensoring by the fundamental adds one to one entry, and tensoring by the dual subtracts one. Keep weakly decreasing rows and subtract the new last entry from every entry. Count the paths back to zero after $a$ additions and $b$ subtractions. These are the one-box tensor rules and determinant identification on $SU(N)$.
* For the unitary Fourier integral use Schur orthogonality. In tensor degree $a$ the character $T^a$ contains each partition $\lambda$ of $a$ with multiplicity $f^\lambda$, the number of standard tableaux. Tensoring by $\det^k$ shifts every row by $k$. Thus the only possible sector has $k=(a-b)/N$. If this is an integer, its moment is $\sum_{\mu} f^\mu f^{\mu+(|k|^N)}$, over partitions of $\min(a,b)$ padded to $N$ rows. Otherwise it is zero. The hook-length formula evaluates $f^\mu$. Retaining just $a=b$ gives the uncharged unitary Haar moment. **CITED inputs** to the arithmetic are the Pieri rule, Schur orthogonality and the hook-length formula.

Python integers and fractions gave agreement on all $55,55,45$ monomials through total degrees $9,9,8$ at ranks $2,3,4$. I compared two numerators under $e^{x(T+\bar T)}$. The direct one uses $(T+\bar T)/(2N)+\beta(T-\bar T)^2/4$. The charge one inserts $T-\bar T$ with sector weight $k/2$. Divide each by the same partition series with constant term one. The table gives the nonzero coefficients of $D=E\Re q-N^2\beta E[(\Im q)^2]$.

| $N$ | Through degree | $D_{SU(N)}$ | $D_{U(N)}$ |
|---|---:|---|---|
| 2 | 7 | $\beta-\frac23\beta^3+\frac23\beta^5-\frac{32}{45}\beta^7$ | 0 |
| 3 | 7 | $\frac98\beta^2-\frac{81}{128}\beta^4-\frac{81}{128}\beta^5+\frac{729}{5120}\beta^6+\frac{2187}{2560}\beta^7$ | 0 |
| 4 | 6 | $\frac43\beta^3-\frac{16}{15}\beta^5$ | 0 |

I also tested C1 directly with a marked $q_{\pm1}$, where $q_j=\mathrm{Tr}(V^j)/N$, and zero, one or two shifted trace spectators of either orientation. For each Taylor order zero through four I evaluated the self, spectator and action terms by the special-unitary weight walk and the signed charge by the unitary tableau sum. All 60 row/order pairs agreed at each rank. Dropping the self, spectator and action terms changed respectively $(54,38,0)$ coefficients at rank two, $(56,46,46)$ at rank three and $(50,34,36)$ at rank four. At rank two the action correction vanishes identically. These are additional exact diagnostics from **contractions.py** and **contractions.log**. The product rule in §1 proves the identity.

Reversing $k$ reverses the first nonzero coefficient at every rank. As a separate sign check, the Haar integral of $d(\det^{-k}e^{S})$ on $U(N)$ gives $m_k((\Im q)e^S)=-ik\,m_k(e^S)/(N\beta)$. Hence in this twin $D=\sum_k k^2m_k(e^S)/(\beta\sum_k m_k(e^S))$ for $\beta>0$. The tableau expansion gives nonnegative terms here and a strictly positive $k=1$ term. Its first term and the $k=-1$ term give $(N\beta/2)^{N-1}/(N-1)!$ for the leading defect.

**Trusted base.** The appendix gives the exact Lean checker. At each of 23 rank/order pairs the Lean 4.33.1 kernel checked equality of the direct numerator, the signed-sector numerator, and the displayed series times the partition series. It also checked the zero unitary numerator. The proof used integer reduction with **decide +kernel**. Each axiom report lists only propositional extensionality. The character and Fourier arguments above connect the integers with the integrals on paper. Python, a compiled proof evaluator and Monte Carlo carry no proof step. The Python comparison is an additional diagnostic. Checked source and logs in the new scratch directory are **Ward.lean**, **lean.log**, **moments.py** and **moments.log**.

## 3. Size of the homogeneous row (lines 101–121, 137–141, 162–169)

**C4(a,b) — HOLDS on the stated short, homogeneous, unmasked rows. C4(c) — HOLDS AFTER CORRECTION. PROVED.** Use the odd difference of the two orientations with the *same* spectator $Y$. Taking the imaginary part of $\rho(q_pY)$ instead can conjugate a complex $Y$. Check 1729 §6 specifies the common endpoint weight for the six plaquettes and the mask for the true norm $Z_*$. On a valid equation row, removing the marked plaquette costs at most $16/(\eta a^4)$. The derivatives of the spectators cost at most $L$ on the same sequence, and at most $(L/2)c_3/\eta$ on shorter sequences, since $h_i^3a^{-h_i}\le c_3$. This proves the coefficient in line 107. If $dY=0$ because $Y$ avoids the link, the conditional defect is $Y\Xi_1$. Apply Jensen to the two centre rotations by $\pm2\pi/N$ of the Wilson integral. Their exponential action increments have mean one. This gives $|K_eJ_e|\le\tan(\pi/N)K_e\sum_p\Re q_p\le6\tan(\pi/N)$ for $N\ge3$, with $K_e$ the fibre expectation. Multiplying by the pinned factors and applying (AP) gives line 113 and the stated absolute residual. It has no decay in $R$ at a fixed spectator length. This is an upper bound.

For a spectator reading $e$, the exact expression is $K_edY-N^2\beta[\operatorname{Cov}_{K_e}(Y,J_e)+(K_eY)(K_eJ_e)]$. Line 119 loses the mean product and the minus sign. Six absolute terms give the elementary estimate in individual plaquette weights, or $6\beta e^m\Psi$ with the common endpoint weight. The short-row identity does not extend the $O(L/N^2)$ error in line 141 to the supremum over all lengths or to masked/source rows. Those rows need separate bounds. Line 117's common-phase maximizer is also heuristic. Stationarity of $\sum_j s_j\cos\alpha_j$ at fixed $\sum_j\alpha_j$ requires $s_j\sin\alpha_j$ constant. Unequal singular values $s_j$ generally require unequal phases.

The asserted $1/N$ size **HOLDS in the iterated limit** by a simpler example. Fix five staples to $I$ and the sixth to $zI$, $z=e^{2\pi i/N}$, $N\ge3$. Write $5+z=r e^{i\psi}$, so $0<\psi\le\pi/(2N)$ since $5+\cos(2\pi/N)\ge4$. At a maximizer of $\Re\mathrm{Tr}(e^{i\psi}U)$ the eigenangles $\alpha_j$ of $e^{i\psi}U$ satisfy $\sum(1-\cos\alpha_j)\le N(1-\cos\psi)<1$ by comparison with $I$. All lie in $(-\pi/2,\pi/2)$. Their mean equals $\psi+2\pi k/N$, whose absolute value is smallest for $k=0$. Strict concavity of cosine gives the unique maximizer $U=I$. Concentration on that maximizer yields $K_eJ_e\to\sin(2\pi/N)$ as $\beta\to\infty$ at fixed rank. This attains order $1/N$ along sufficiently cold fibres.

**F2 — HOLDS AFTER CORRECTION as an operator comparison. PROVED.** Assume $W(p)=W(p^{-1})$ at each incident plaquette. Set $C_e\delta=\beta\sum_p(\delta(p)-\delta(p^{-1}))/(2i)$. Then $(D^e-D_0^e)\delta=i(t_1/n)W(l_1)C_e\delta$. In the norm of check 1729, the extra operator costs at most $(a^4/16)\sup_{h\ge2}h^2a^{-h}$ times the centre-row norm, since $\lambda(l_1)\ge\lambda(e)$. This proves equivalence of the two augmented norm estimates for the **same** $W$, class and weights. Physical classes, data and pinning can differ between groups. The 4D weak-side unitary photon and its overlap with this trace response are ARGUED. The estimate with a finite floor alone would not exclude a power tail below that floor.

## 4. The odd source and the order of limits (lines 123–160, 171–180, 278, 284–286)

**F1’s finite-rank Maxwell counterexample — HOLDS. Claimed refutation of (T1-C) — FAILS. PROVED.** In the one-plaquette model let $g=\Im q$, $\rho=N^2\operatorname{Cov}(\,\cdot\,,g)$. Inversion gives $Eg=0$. The ambient derivative $dg=\Re q$ gives exactly $\beta N^2 E[g^2]=E\Re q-D$. The denominator $E\Re q$ is positive for $\beta>0$: its Haar value is zero and its derivative is $N^2\operatorname{Var}(\Re q)>0$. The ratio in line 149 is undefined at $\beta=0$. For $U(N)$ the full trace-direction Ward identity gives $D=0$. For $SU(2)$ the entire signed response is zero, since $g$ vanishes on the group. Its ambient derivative still gives the formal Maxwell forcing. Thus $D=E\Re q$ exactly. At every $N\ge3$ the preceding positive sector sum already disproves the sourced finite-rank Maxwell identity for $\beta>0$.

For fixed $N$ the limiting fraction at weak coupling is also correct. Put $u=N-\Re T$. If $n_V=0$, subtract $\sum\theta_i=0$ from $\sum\sin\theta_i$ to get $(\Im T)^2\le\pi^6 u^3/288$. If $n_V\ne0$, Cauchy–Schwarz gives $u\ge8/N$. In exponential coordinates at the identity, $u$ is comparable to the squared Euclidean norm and Haar density is smooth and positive. Outside a fixed chart $u$ has a positive lower bound. Thus $Z_u(s)=\int e^{-Nsu}$ is bounded above and below by positive $N$-dependent multiples of $s^{-(N^2-1)/2}$ for $s\ge1$. Using $Z_u(\beta/2)/Z_u(\beta)$ gives $Eu^3=O_N(\beta^{-3})$, $Eu=O_N(\beta^{-1})$ and $P(u\ge8/N)=O_N(e^{-4\beta})$. Therefore $\beta E[(\Im T)^2]\to0$, $E\Re q\to1$ and $D/E\Re q\to1$. At fixed $N\ge3$ and small $\beta$, $E\Re q\sim\beta/2$ by Haar orthogonality. This confirms the leading ratios in line 155. A fixed-rank series alone gives no remainder uniform in $N$.

The rung asks for $Z_*\le\theta\Psi+C\tau e^{-mR}$ with $\kappa\theta<1/2$. The calculated fraction compares the defect to the formal source. The rung compares the spatially weighted $Z_*$ to the global response norm $\Psi$ and includes a separate source allowance. At rank two $Z_*=\Psi=0$. In the one-link experiment the insertion sits on the measured link, so $R=0$ or the link is outside the homogeneous set. The allowed source term can pay the residual there. The twin supplies no family at growing depth to test the inequality against every admissible constant. Check 1729 §7 had already identified the source issue. The finite Maxwell identity fails, while the weak-side homogeneous rung remains open even after this test. At $R=0$ the short-row absolute bound from (AP) is already a constant times $\tau$ in this twin. A signed response at frozen winding is an additional restriction of the law.

**F1(iv) and the claimed order-of-limits deduction — FAILS.** For the unitary twin write $S=\sum\sin\theta_i$ and $T_\theta=\sum\theta_i$ in the principal branch. The smooth Ward calculation gives $\operatorname{Var}S=E\Re q/\beta$. Differentiating $T_\theta$ adds a cut term. If $r_1$ is the one-angle counting density with integral $N$, then $\beta\operatorname{Cov}(S,T_\theta)=1-2\pi r_1(\pi)/N$. This follows by rotating all angles: the derivative is $N$ between crossings and each crossing subtracts $2\pi$. At finite positive coupling the cut density is positive. Even for a joint limiting Gaussian, conditioning on $T_\theta\in2\pi\mathbb Z$ gives a mixture of sectors with their conditional means. The squared-correlation formula alone uses a **single** fixed sector. The staircase, the claimed interchange failure, and a fixed-$\beta$, large-$N$ Maxwell violation are GUESSED. The fixed-rank limit just proved tests none of them.

## 5. Winding and its response (lines 123–133, 171–184, 263–279)

**C5 — HOLDS. PROVED.** Off the cut, the sine series is the Fourier series of the principal angle. Averaging over the eigenangles gives $2\pi n_p/N$ because $\det U_p=1$. At an eigenvalue $-1$ the series assigns zero to the jump while the chosen angle is $\pi$. For an integrated Wilson plaquette the cut has Haar measure zero. On $U(N)$ the same angle average is real and generally nonintegral in units $2\pi/N$. It has jumps at the cut. At $N=2$ the special-unitary average vanishes off $-I$. The odd response says nothing there about how often a plaquette comes near $-I$.

**(VORT) — FAILS as a suppression statement with the printed quantifiers. PROVED.** For fixed $\beta$ the allowed choice $C(\beta)=\exp(c_v\beta)$ makes the inequality automatic. Row 1734 §3.1 already identified this. A decay claim must choose $C,c_v,\beta_0$ before $\beta\ge\beta_0$, name the allowed exteriors, and specify which positive law defines $P$. Theorem R itself acts on a signed response. Row 1734’s one-free-link boundary example does not place all four links of the tested plaquette in the homogeneous interior. The following example does.

Take the box $\{0,\ldots,6\}^4$, fix its boundary links, and integrate its interior with the Wilson weight. Take $N=512$ (the same bounds hold for every larger rank), $z=e^{2\pi i/N}$ and $\theta=2\pi/N$. Prescribe the boundary values of the field $U_2(x)=z^{x_1}I$, $U_1=U_3=U_4=I$. Its extension to the box has $U_{12}=zI$ everywhere and identity in the other five orientations. In units $N^2\beta$, its action loss from the absolute plaquette maximum is $M(1-\cos\theta)<1$, where $M=6^2\,7^2$ counts the $12$-plaquettes. So every minimizer of the loss has $\alpha_p=\arccos(\Re q_p)<\pi/2$ at every plaquette.

Each $12$-slice contains $A=36$ squares with boundary holonomy $z^AI$ fixed by the exterior. Peeling off the squares expresses that holonomy as the ordered product of their positively oriented plaquette matrices conjugated to a common base point. At each removal the shared edge cancels with its inverse. View the successive partial products as unit vectors with real inner product $\Re\mathrm{Tr}(U^\dagger V)/N$. Their spherical step angles are the $\alpha_p$. The angle between the endpoints $I,z^AI$ is $A\theta<\pi$. The triangle inequality and strict convexity of $1-\cos t$ on $[0,\pi/2)$ give
$$
 \sum_{p\ {\rm in\ slice}}(1-\cos\alpha_p)
 \ \ge\ A\left(1-\cos\left(A^{-1}\sum_p\alpha_p\right)\right)
 \ \ge\ A(1-\cos\theta).
$$
Summing over slices exhausts the loss of the displayed extension. Every minimizer must have equality on every slice. All step angles equal $\theta$, and all partial products lie in order on the unique shorter great-circle arc $e^{it}I$, $0\le t\le A\theta$. Thus each conjugated plaquette, and hence each $U_{12}$ itself, equals $zI$. This also follows from the equality case of Cauchy–Schwarz on the plane of the two endpoints.

Choose a $12$-plaquette based at $(3,3,3,3)$. All four links and their plaquette stars are interior. The event $n_p=1$ contains a neighbourhood of every minimizer. Compactness gives a strictly positive excess loss outside such a neighbourhood, and product Haar measure is positive on every open neighbourhood of a minimizing field. The Wilson probability of $n_p=1$ therefore tends to one as $\beta\to\infty$ at this fixed rank. This refutes genuine $\beta$-suppression over arbitrary fixed exteriors, including for a plaquette in the interior. It does not test the even periodic torus or a class that requires further pinning or stability of a specified background. Every prescribed boundary link has determinant one. In the unitary twins integrality is absent.

The event of an eigenangle near the cut needs a separate estimate. A central $zI$ has winding one with every eigenangle far from the cut at large $N$. The spectrum $e^{\pm i(\pi-\varepsilon)},1,\ldots,1$ has zero winding with two eigenvalues near the cut. The centre-orbit calculation at line 175 is exact for the Wilson weights of centre translates. For an oriented twist by $\alpha$ its local loss is $N^2\beta[(1-\cos\alpha)\Re q_p+\sin\alpha\,\Im q_p]$. Even at a real background the cost of a minimal sheet is not a probability estimate. Its proposed activation rate is GUESSED.

The approximation part of line 182 **HOLDS** on a specified arc for a chosen polynomial. For $0<\gamma\le1$ convolve the periodic sawtooth with the normalized even kernel proportional to $[\sin(Mt/2)/(M\sin(t/2))]^{2s}$, where $M=\lceil4\pi/\gamma\rceil$ and $s=\lfloor J/(M-1)\rfloor\ge1$. The degree is at most $J$. The unnormalized integral on $|t|\le1/(M\sqrt{s})$ is at least $c/(M\sqrt{s})$ by $\sin u/u\ge1-u^2/6$ there. The integral for $|t|\ge\gamma$ is at most $2\gamma(\pi/(M\gamma))^{2s}/(2s-1)$ by $\sin(|t|/2)\ge |t|/\pi$. Away from the cut the error comes only from wraps by $2\pi$, since the kernel has zero first moment. The error on $|\theta|\le\pi-\gamma$ is thus at most $C e^{-c'\gamma J}$ with absolute constants. For smaller $J$ enlarge $C$ and use the zero polynomial. The ordinary partial Fourier sum in (Q) has no such estimate from this calculation.

**(RESP-Q) — FAILS as a homogeneous equation for the stated responses. PROVED.** For any sine polynomial $P$ put $\Theta_p^P=N^{-1}\sum P(\theta_j)$ and $E_p^P=N^{-1}\sum(P(\theta_j)-\theta_j)$. The physical row is
$$
 \rho(\Theta_p^P Y)=(2\pi/N)\rho(n_pY)+\rho(E_p^PY).
$$
Row 1734 §4 already gives this source and its cut-error estimate. For a centred slice $\delta_Y(p^j)$ also subtract the corresponding $W$ winding polynomial times $\rho(Y)$ unless its odd part vanishes. A probability of a rare sector alone does not bound this signed row relative to $\Psi$, especially after scaling a covariance by $N^2$. Even on a law supported on $n_p=0$ a finite nonzero sine polynomial is generally nonconstant. For $SU(N)$, $N\ge3$, use eigenangles $(t,t,-2t,0,\ldots,0)$ near zero. The function $2P(t)-P(2t)$ cannot vanish on an interval: its Taylor coefficients would force $P$ to be linear, hence zero by periodicity. Taking the polynomial itself as the real source tests a positive variance on a full-support patch in that sector.

Row 1722 §2.2 constructs a curve of positive planar solutions and labels its identification with conditioned finite-rank sectors ARGUED. Line 133 inherits that qualification. An exact zero row needs exact zero winding (or a centred fixed sector), the true angle functional and a class on which it acts. Even the full Fourier functional is unbounded in the bare single-loop norm: changing an isolated $p^{\pm J}$ odd pair by order $J$ changes the Fourier row by order one, at cost $O(J^{1+q}a^{-4J})$ in the length weight. Row 1734 §4 proposes a signed spectral measure, a nonzero right-hand side and a bound for that right-hand side. Those inputs and the inverse estimate remain open. A varying-winding tangent can be excluded if its actual mean-angle derivative is proved nonzero in that class. An integer at finite $N$ does not construct this planar tangent.

On $U(N)$, including $U(1)$, a small central rotation changes the mean angle continuously on an arc away from the cut. There is no determinant-one identity. At $N=1$ it is the ordinary principal angle. It exists, although the special-unitary quantisation constraint does not apply. Even the unitary finite-rank angle law has bounded support and need not be Gaussian. A failure of a necessary response identity does not refute an inverse inequality posed only on functions that obey an imposed row. The domain, source and physical membership all matter.

## 6. Merger size and the conditional floor (lines 186–213, 232–249)

**M1 — HOLDS for the merger and split bounds. HOLDS AFTER CORRECTION for “equation row.” PROVED.** Put $h=|l_1|$, $h_i=|l_i|$, $A_q=\sup_{h\ge2}h^qa^{-h}$, and $M_e=\sum_{i\ge2}n_e(l_i)\min(h,h_i)^q$. Use unreduced words as in row 1724. For the joined word $m$, $h+h_i-2\le|m|\le h+h_i$ and $|m|\ge(h+h_i)/2$. The ratio for its centred trace is at most $2^q\min(h,h_i)^q/\eta$. Its constant part costs at most $A_q^2/\eta^2$. Deleting sites cannot increase the spatial weight. Division by the marked multiplicity $n$ leaves $n_e(l_i)$ terms per spectator. Since $\min(h,h_i)\ge2$, these give exactly the coefficient of $M_e/N^2$ in line 200. In a split, a nonempty pair of lengths $j,j'$ costs at most $\eta(4/\min(j,j'))^q$. For each fixed marked occurrence there are at most four partners with the same minimum. Summing gives $4^{1+q}\zeta(q)\eta$. Empty centred loops contribute zero.

Small $M_e$ controls this merger term at any total length. It does not secure homogeneity, pinning of a new factor, the mask, or the central part. At fixed short $h$, arbitrarily many short spectators on $e$ also produce a lost row. For $|s|\le L$ we have $M_e\le L^{q+1}$. Two equal powers $p^j,p^j$ have $|s|=8j$ and $M_e=j(4j)^q$. Thus the *first possible loss by this counting test* has length of order $(\eta^2N^2)^{1/(1+q)}$ for fixed constants. This does not say the actual response fails there.

**M2 — HOLDS as a conditional upper bound. PROVED.** Fix $1<q\le2$, $a>1$, $m>0$ and the stability constant $\kappa$ independently of $N$ and the region. Use the full $D^e$ from Theorem R and assume its unrestricted (PS-Lip$_q$). In particular no unproved winding inverse enters this implication. One sufficient pair of constants is
$$
 C_{\rm up}=4^{1+q}\zeta(q)+6\beta a^4 4^{-q}e^m,\qquad
 B_q=2^q+2^{-q}A_q^2+(1+A_q)+(1+A_q)^2 .
$$
Indeed the quadratic action term adds a plaquette of length four. For the two scalar $N^{-2}$ terms, replacing a raw parent by its constant costs at most $A_q/\eta$. Their coefficient sums before the factor $N^{-2}$ are each at most $L$. This gives $L(1+A_q/\eta)+L(1+A_q/\eta)^2$. Adding the merger bound gives $B_q L^{1+q}/\eta^2$. These scalar terms must be paid if one runs the full $D^e$ proof.

Choose $\eta=(4\kappa C_{\rm up})^{-1}\le1$ (enlarge $\kappa$ if needed), $b=(\eta^2/(4\kappa B_q))^{1/(1+q)}$, and $L=\lfloor bN^{2/(1+q)}\rfloor\ge4$. Take $K\ge4$ with $2h^qa^{-h/2}\le\eta$ for $h>K$. Require $\epsilon\sup_{h\ge2}h^qa^{-h/2}\le\eta$, $Q\ge L/2+1$, and (AP) on the retained list. Every short homogeneous row and its outputs then lie in the mask. Its residual costs at most $\Psi_q/(2\kappa)$ in the weighted norm. For a remaining row use the pinned product bound and bound the marked slot by two. The coefficient sum of $I-D^e$ is at most $1+2(n-1)+18\beta$. As in check 1729 §4 this gives a residual at most
$$
 C_A(q)\,\tau a^{-|s|/2}e^{-m\lambda(s)},\qquad
 C_A(q)=\sup_{h\ge2}(4h+36\beta)h^qa^{-h/2}.
$$
Such a row either has $|s|>L$ or touches the source or boundary set. Apply the assumed inverse on each spectator slice with the common shifted spatial weight. Absorption gives Theorem R's upper bound with $\max(e^{-mR},a^{-L/2})$. The floor lies between $e^{-cN^{2/(1+q)}}$ and $\sqrt a$ times this quantity, $c=b\log(a)/2$. The specified exponent range is $[2/3,1)$, with constants depending on $q$. There is no proved weak-coupling inverse or uniform limit as $q\downarrow1$. Replacing the full operator by a proposed winding operator would require a new inversion.

## 7. What product weights and pinning exclude (lines 214–249, 267–281)

**M3 — HOLDS AFTER CORRECTION to the product-weight obstruction. PROVED.** The averaging inequality in line 216 holds. Its cheapest split need not have two long, realizable legs. Moreover a single lower bound of order $h^2/N^2$ does not exclude a sufficiently small fixed fraction of $N$. The following argument tests actual unreduced plaquette powers. Fix a positive, rank-independent per-length weight and a fixed $\eta>0$. Write $b_j$ for the one-loop length factor of $p^j$, including its exponential. Take the spatial weight constant.

* On $p^r$ every passage of the selected edge has the same sign. After division by $r$, the absolute split row contains each ordered split $p^j,p^{r-j}$ once. Uniform split counting requires $\sum_{j=1}^{r-1}b_jb_{r-j}\le K b_r$ with fixed $K$. Hence $b_{i+j}\ge b_i b_j/K$. The sequence $(b_r/K)^{1/r}$ has a limit $\lambda>0$, possibly infinite: apply superadditivity to its logarithm, or write $r$ as blocks of a fixed size plus a remainder.
* In the row $(p^j,p^j)$ all merged words are $p^{2j}$ with the same sign. The centred merger costs $j b_{2j}/(\eta N^2 b_j^2)$. One can test just this coordinate in the unrestricted sequence norm. If the absolute merger estimate were uniformly bounded for **all** lengths up to $cN$ at all sufficiently large ranks, choosing $N=\lceil8j/c\rceil$ would give $b_{2j}\le Cj b_j^2$ for all $j$ (enlarge $C$ for finitely many small $j$). Iteration starting at $j=1$ bounds the dyadic roots, so $\lambda<\infty$.
* Set $v_j=b_j/\lambda^j$. Then $v_r^{1/r}\to1$. For $0<x<1$, the split bound summed in $r$ gives $(\sum v_jx^j)^2\le K\sum v_jx^j$. Taking $x\uparrow1$ yields $\sum v_j\le K$. But $v_{2j}\le Cj v_j^2$ implies $1=\lim_{k\to\infty}v_{2^kj}^{1/2^k}\le 2Cj v_j$, by iteration using $\sum_{i\ge0}i/2^{i+1}=1$. This contradicts summability.

Thus fixed product weights and absolute coefficient bounds cannot cover any fixed positive fraction of $N$ uniformly in rank. Power weights give every fixed cutoff exponent in $[2/3,1)$ on the indicated hypotheses. This obstruction is for the unrestricted norm. It leaves cancellation or constraints on physical responses untested.

**M4 — HOLDS for the positive-law moment bound. The universal pinning claim FAILS. PROVED.** On an integrated link belonging once to $p$, the Wilson density is at least $e^{-12\beta N^2}$ times Haar. With the other links fixed the Haar holonomy of $p$ is Haar, and $\int |q_p|^2=1/N^2$ by orthogonality. Put $u=|W(p)|$ and assume $Nu\ge3$, $0<\epsilon<u/2$. The Haar probability of $|q_p|<u/2$ is at least $1-4/(N^2u^2)\ge5/9$. There $|q_p-W(p)|>u/2$. Multiplying by the density bound proves lines 224–226, including the stated threshold
$$
 Q > (12\beta N^2+\log2)/\log(u/(2\epsilon)).
$$
At fixed $\beta$ and with the log denominator bounded below this is an $O(N^2)$ **upper** ceiling for that way of supplying pinning. A lower bound of order $N^2$ for attainable $Q$ needs a separate concentration estimate around $W$. The threshold need not be below the particular value $Q=N^2$. Full support rules out all positive-law moments when $|x_p|>\epsilon$ on an open set. The signed assumption (AP) is weaker: for example the difference of a law with itself satisfies (AP) at every order. Thus the degenerate row is not excluded by every pinned scheme.

**(T2-N*) and floor removal — HOLDS AFTER CORRECTION as an open program.** A high-merger bound can pay $E^0_N$ on rows where it applies. One must also handle the other operator terms and the mask at its endpoint: a split may create one more pinned factor. If the other rows are paid and $Q_N$ orders really are available, the tail from more than $Q_N$ short factors starts at length $2Q_N$ or later. This explains the proposed $a^{-Q_N}$ scale up to a constant for the adjacent masked rows. M4 supplies no such lower bound on $Q_N$. These are limits of a proof based on length cutoff and full-law moment pinning. None gives a lower floor for Wilson correlations, or proves a general impossibility of floor-free clustering.

## 8. Conversion to total variation (lines 251–261, 282–288)

**(CONV) — FAILS for unrestricted raw-link laws. HOLDS AFTER CORRECTION only as an open inverse estimate for a specified gauge-invariant Wilson block.** The theorem measures closed traces. A gauge transformation of a fixed exterior preserves the values of every closed word under the induced change of variables. It can change the law of a raw link. For example, integrate one link with all exterior links equal to the identity. Its density is proportional to $\exp(6N\beta\Re\mathrm{Tr}\,U)$ for $N\ge2$. Apply a nonidentity centre transformation at one endpoint to the whole configuration and use the transformed exterior. The new link density is a translate of the first. Their continuous densities differ on an open set for $\beta>0$, so their TV distance is positive. All closed-word responses, of every degree, are zero. The same example works on $U(N)$ and on $U(1)$ with a nontrivial scalar phase. At a link with a free interior gauge action at one endpoint, the unconditional marginal is instead exactly Haar by that action. These are two reasons to specify the observed variable and boundary class.

**PROVED finite-data obstruction.** Fix a block with a single plaquette variable and a finite length cutoff $L$. Products of short trace words span a finite-dimensional test space. Include the constant and take real and imaginary parts. With class Haar measure, project a continuous real class function outside that space off its span in $L^2$. Such functions exist because the powers of $\Re q$ are linearly independent on the continuous range of $\Re q$. Normalize the nonzero remainder $f$ by $\|f\|_\infty=1$. The two densities $1\pm f/2$ give identical short tests and strictly positive TV distance, $\int|f|/2$. This works on $SU(N)$ and $U(N)$. On $U(1)$ use $f(e^{it})=\cos((L+1)t)$. Thus TV can require arbitrarily high degrees even at fixed rank. The two densities need not be Wilson laws induced by exteriors. This example identifies the missing restriction on the inverse, and does not settle that Wilson-specific problem.

A usable open version fixes the gauge-invariant block map, size and position, the admissible pair of exterior specifications, the local short tests and weight, and constants $C,d$ independent of rank, region and exteriors in that class. It must bound the TV of the two block pushforwards by $CN^d$ times the stated supremum for **those** laws. Extension from good exteriors to the boundary supremum is another input. The proposed entropy route is GUESSED. Pinsker's inequality would require an **upper** bound on the finite-rank relative entropy by a constant times $N^2$ times the square of the short response. A strictly convex limiting rate function does not give that estimate.

**One-scale implication — FAILS from the stated marginal data. PROVED.** With the Hamming cost, the sum of sitewise TV distances is a lower bound on the optimal expected number of disagreements in a coupling of two block laws. Line 253 uses it as an upper bound. For two bits take the equal mixture of $00,11$ against the equal mixture of $01,10$. Both marginal distances vanish. Every coupled pair has one disagreement. A finite-size argument needs a joint coupling with the requisite cost, or another verified contraction for the actual specification. A polynomial prefactor in $N$ also needs to be paid when choosing the block size. Row 1730 cites the Dobrushin–Shlosman criterion from memory. Verifying its hypotheses for this Wilson specification is open. (ALL-BC), a usable regional inverse, passage to a planar derivative, and a fixed-rank gap remain open. (CONV) is a proposed route, with no necessity theorem.

## Reproducible kernel check

The scratch directory is `/tmp/sa-gap-largen-t1c-fable-check-astra62.hf41nH`. The runner hashes (SHA-256) are `8e11b044fbd3698c122915d985243c537a2ba76a34ad51cec24b45100381c9da` for Python and `25e6c5d5b57bdc01190f298c0cd0ea635d0b5bda0f24b45eb95d9b6ecb3ad772` for Lean. The appendix reproduces **Ward.lean** verbatim. A single reduction combining all tested orders exceeded the chosen memory cap. Splitting it by order and clearing rational denominators gave 23 successful checks. For the code below, **ds** stores the coefficient list multiplied by 46080, **av** integrates the binomial expansion, and **ward** uses the common normalization $2N\,r!(2/N)^r$ on the unnormalized coefficient of $\beta^r$. The final comparison clears the remaining denominators.

<details>
<summary>Lean source and replay</summary>

With Lean 4.33.1 run `lean -j 1 -M 720 Ward.lean`.

```lean
import Std

set_option maxRecDepth 100000
set_option maxHeartbeats 0

def fac : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*fac n

def parts : Nat → Nat → Nat → List (List Nat)
  | 0, s, _ => if s == 0 then [[]] else []
  | n+1, s, cap => (List.range (min s cap + 1)).flatMap fun j =>
      (parts n (s-j) j).map (j :: ·)

def hooks : List Nat → Nat
  | [] => 1
  | w :: ws => hooks ws * ((List.range w).map fun j =>
      w - j + (ws.filter (· > j)).length).prod

def tab (p : List Nat) := fac p.sum / hooks p

def su (n a b : Nat) : Int := Id.run do
  let lo := min a b
  let diff := max a b - lo
  if diff % n != 0 then return 0
  return ((parts n lo lo).map fun p => tab p * tab (p.map (· + diff/n))).sum

def un (n a b : Nat) : Int := if a == b then su n a b else 0
def charge (n a b : Nat) : Int := ((a : Int) - b) / n * su n a b
def av (r : Nat) (f : Nat → Nat → Int) : Int :=
  ((List.range (r+1)).map fun a => (fac r / (fac a * fac (r-a)) : Nat) * f a (r-a)).sum

def ward (r : Nat) (f : Nat → Nat → Int) : Int :=
  av r (fun a b => f (a+1) b + f a (b+1)) +
  r * av (r-1) (fun a b => f (a+2) b - 2*f (a+1) (b+1) + f a (b+2))

def test (n : Nat) (ds : List Int) (r : Nat) : Bool := Id.run do
  let moment := n * av r fun a b => charge n (a+1) b - charge n a (b+1)
  let series := 2*n*((List.range (r+1)).map fun j => ds[j]! *
    ((fac r / fac (r-j) * 2^j * n^(r-j) : Nat) : Int) * av (r-j) (su n)).sum
  let direct := ward r (su n)
  return direct == moment && 46080*(n : Int)^r*moment == series && ward r (un n) == 0

def d2 : List Int := [0,46080,0,-30720,0,30720,0,-32768]
def d3 : List Int := [0,0,51840,0,-29160,-29160,6561,39366]
def d4 : List Int := [0,0,0,61440,0,-49152,0]
theorem rank2order0 : test 2 d2 0 = true := by decide +kernel
#print axioms rank2order0
theorem rank2order1 : test 2 d2 1 = true := by decide +kernel
#print axioms rank2order1
theorem rank2order2 : test 2 d2 2 = true := by decide +kernel
#print axioms rank2order2
theorem rank2order3 : test 2 d2 3 = true := by decide +kernel
#print axioms rank2order3
theorem rank2order4 : test 2 d2 4 = true := by decide +kernel
#print axioms rank2order4
theorem rank2order5 : test 2 d2 5 = true := by decide +kernel
#print axioms rank2order5
theorem rank2order6 : test 2 d2 6 = true := by decide +kernel
#print axioms rank2order6
theorem rank2order7 : test 2 d2 7 = true := by decide +kernel
#print axioms rank2order7
theorem rank3order0 : test 3 d3 0 = true := by decide +kernel
#print axioms rank3order0
theorem rank3order1 : test 3 d3 1 = true := by decide +kernel
#print axioms rank3order1
theorem rank3order2 : test 3 d3 2 = true := by decide +kernel
#print axioms rank3order2
theorem rank3order3 : test 3 d3 3 = true := by decide +kernel
#print axioms rank3order3
theorem rank3order4 : test 3 d3 4 = true := by decide +kernel
#print axioms rank3order4
theorem rank3order5 : test 3 d3 5 = true := by decide +kernel
#print axioms rank3order5
theorem rank3order6 : test 3 d3 6 = true := by decide +kernel
#print axioms rank3order6
theorem rank3order7 : test 3 d3 7 = true := by decide +kernel
#print axioms rank3order7
theorem rank4order0 : test 4 d4 0 = true := by decide +kernel
#print axioms rank4order0
theorem rank4order1 : test 4 d4 1 = true := by decide +kernel
#print axioms rank4order1
theorem rank4order2 : test 4 d4 2 = true := by decide +kernel
#print axioms rank4order2
theorem rank4order3 : test 4 d4 3 = true := by decide +kernel
#print axioms rank4order3
theorem rank4order4 : test 4 d4 4 = true := by decide +kernel
#print axioms rank4order4
theorem rank4order5 : test 4 d4 5 = true := by decide +kernel
#print axioms rank4order5
theorem rank4order6 : test 4 d4 6 = true := by decide +kernel
#print axioms rank4order6
```

</details>

RESULT: The homogeneous Ward decomposition and the finite-rank odd-source Maxwell counterexample hold with the stated centring and source corrections. The twin does not refute (T1-C). Unrestricted (VORT), the homogeneous (RESP-Q) row and raw-link (CONV) fail. The merger floor holds conditionally. Fixed product weights cannot reach a fixed fraction of N by absolute counting. Positive-law pinning has an order-N² upper ceiling under M4, with no corresponding lower bound or fixed-rank gap.

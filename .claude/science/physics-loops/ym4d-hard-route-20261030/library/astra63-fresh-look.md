# What to try next: a fresh look, four sessions (row 2752, end)

*gpt-6.3-astra max, ended 29 December 2026, 17:26 UTC, at its limit of four sessions, with a next step named. Written by the author, NOT CHECKED by another model, Lean drafts not run. Decision and sections 34 to 38 with the sources. Whole file: library/astra63-fresh-look-full.md.gz.*

## Current decision

**ARGUED · Order.** Follow a nonconstant transverse mode through an actual Wilson redraw at fixed physical spacing (§§34–37). Next estimate how much of that prediction survives deleting a positive fraction of observed wall patches. Stop making gap tests. Keep the two assignments. Continue 2753 only for a neutral estimate or the ordinary exchange cost. No jobs were changed.

**PROVED on paper · finite Wilson law (129).** Weight a time section by the square of a prediction from that section and its antipode, integrating out the antipode. A mixture of ordinary strips redrawn with pinned ends dominates this measure. Its limiting excess mass is the increase of the prediction square on moving the cut to the nearer strip end. A matrix version covers all linear combinations of a finite family. The mixing law remains unidentified.

**PROVED on paper, conditional on §§7.1, 16.1, 21.1, 22.2 and 23.** Sum calibrated shear readings at fixed heights with real weights of squared sum one and maximum tending to zero. Let Y be the prediction from the two cuts and V its reflected squared norm in a character. The ordinary second moment equals the phase mean of V. The fourth is between the mean of \(V^2\) and **32 times that mean plus a vanishing error**, (125). This controls four independent redraws at the same wall. A signed filter measures the loss over one step, (134). The upper fourth bound requires spread weights.

**PROVED on paper under the same inputs.** The fourth-order time sum (101) costs \(O(b^{-12})\) at large spacing in one phase. At fixed spacing a unitary conjugation controls the full reflected product in operator norm, (121). The normalized cost of a constant row vanishes exponentially as its grid gets dense after the spread limit. A modulation leaves a positive term at momentum of order \(1/b\), (124).

**FAILED · scope.** No suppression of that term beyond the light-cone rate. For slowly changing signals well recovered by L patches, (140) controls deletion of order \(\sqrt L\). No gap, independent review, release verification or kernel check. The four Lean companions in [work](work) are unrun.

**ARGUED · allocation based on the [running summaries](drafts/push/now-running.md) and [updates](drafts/push/README.md).**

| Row | Decision |
|---|---|
| 2749 | Continue the redraw calculation. |
| 2738 | Continue the ordinary exchange costs in §6. |
| 2735 | Stop until there is invariant-mass control. The [shell calculation](drafts/push/2735.md#L631) leaves a deficit exceeding 1.3. |
| 2731 | Bank the small-box spectrum. Reopen with a larger physical box and the full trace. |
| 2737 | Finish checking the example as measures, then stop. A pair leaves the higher correlations undetermined. |
| 2746 | Bank item 87. The slow conditional response remains. |
| 2739 | Bank the magnetic comparison. It still allows exponential suppression and leaves neutral scalars. |

### Assigned starts

**GUESS · 2749.** Prove (15) for k equal to two at one physical b. The square becomes a linear observable of independent redraws. Split the projection across nested time shells at fixed lateral boundary by §6. Include the invariant terms of the row's (43). Stop the worst-pin approach if realizable one-copy means exceed \(c_*/b^4\) throughout the proposed widths.

**GUESS · 2738.** Prove that (16) times \(b^4\) is below \(c_*\) at one b and even repeat count. More repeats help if the excess grows like spatial volume. Integrate ordinary exchange costs over doublings, keeping neighboring signs together. Stop increasing the count when a moment lower bound alone exceeds the target for all larger powers.

---

## 34. An actual four-redraw bound on Wilson's law

**PROVED on paper with the compatibility assumptions above.** Here is a use of the calculation that does not just bound separated correlators. Take a site-reflection section \(\mathcal S\) in the ordinary matched Wilson torus, including the antipodal section, so the two open halves are independent with reflected laws given \(\mathcal S\). Use even time periods as in §16.3. Keep any fixed finite number of distinct **positive physical heights** and a fixed positive spatial grid pitch. For a real unit list c on those rows put
\[
     F_N=\sum_i c_i f_N(x_i),\qquad
     Y=\mathbb E_{\rm Wilson}[F_N\mid\mathcal S],\qquad
     V_\omega=\left\|\left[\sum_i c_i f(x_i)\right]\right\|_\omega^2 .
\]
Here the brackets are the word vector cut at the section, so \(V_\omega=\sum c_i c_j\langle\Theta f(x_i) f(x_j)\rangle_\omega\). In particular on one row at height t it is the spatial quadratic form for \(S(2t,\cdot)\), including the diagonal. For any sequence of such lists with \(\max|c_i|\to0\),
\[
 \boxed{\quad
   \lim_*\mathbb E Y^2=\int V_\omega\,d\pi,\qquad
   \int V_\omega^2\,d\pi
       \ \le\ \liminf_*\mathbb E Y^4
       \ \le\ \limsup_*\mathbb E Y^4
       \ \le\ 32\int V_\omega^2\,d\pi+o(1).
   \quad}                                                          \tag{125}
\]
In this display the little o is only in the spatial lists, after the two limits on each list. The first identity and the lower bound need no such error, even at fixed list. The same Y is obtained by conditioning on the whole reflected half including the two sections. The fourth moment is the expectation of the product of the signed F readings on **four independent complete Wilson redraws of the positive half** given these sections. It is not a separated four-point table with four unrelated walls. The estimates include positive physical spacings of order one. The constants implicit in taking the limits can depend on those spacings.

### 34.1 Ordinary positive tilts and the phases of a wall

**PROVED.** Use \(D_i\) from little disjoint cubes in the positive half, with common deterministic bound \(M_0\) for the given pitches by §7.1. Use smaller cubes than in §17 when necessary. Put
\[
 X_N(z)=\prod_i(1+z c_i D_i),\qquad
 L_N(z)=\mathbb E[X_N(z)\mid\mathcal S] .
\]
This polynomial is nonnegative on \(|z|\le1/(M_0\eta)\) for real z, with \(\eta=\max|c_i|\), and \(L_N(0)=1,\ L_N'(0)=Y\). Conditional integration makes this derivative exactly the original reading after prediction. For two independent formal variables s,z, conditional independence and reflection give
\[
 \mathbb E L_N(s)L_N(z)=
             \mathbb E\,(\Theta X_N(s))X_N(z)
\]
with real coefficients reflected, treating s as a formal scalar. The right side has a separated table limit coefficientwise because the small cubes are disjoint also from their images. At degrees one and one this proves the first assertion of (125).

For the rest we need to normalize one-row or several-row costs **inside the character** while using ordinary positivity. The following construction realizes the needed two scalar labels on the actual conditioning surface in a limit. For the current list write
\[
            J_\omega=\sum_{i<j} c_i c_j\langle f(x_i) f(x_j)\rangle_\omega .
\]
Both J and V are finite linear combinations of separated pair readings. Translate a whole copy of each such combination far into the positive half. Use the real D proxies at these points with the reflection signs included in V. Denote the two resulting bounded statistics by \(R_1,R_2\). For fixed list each has a common bound before either limit, possibly depending on the list. They can use separate translated pairs even when a point is repeated across terms. Their phase means are J and V by disjoint integration and translation. There is no assertion about the same-point squares of the proxies.

Average n copies of each statistic at heights going successively far from the original list and from each other, keeping the negative half empty. Denote the averages by \(\bar R\), and use \(\widehat R=\mathbb E[\bar R\mid\mathcal S]\) component by component. Take the ordered limits first, then let all the intervening gaps increase at fixed n, then n increase. In this order
\[
                    \mathbb E|\bar R-\widehat R|^2\longrightarrow0.
                                                                    \tag{126}
\]
Indeed \(\mathbb E\widehat R_l^2=\mathbb E(\Theta\bar R_l)\bar R_l\) has limit the mean square of the corresponding phase mean by the strong heat limit and the fixed-list bounds. In \(\mathbb E\bar R_l^2\) the distinct-copy terms have that same limit, and the equal-copy terms together cost at most \(C(c)/n\). Subtract the squared projection. This proves (126) with upper limits if the latter diagonal moments do not converge.

To make the order of limits precise, pass to any subsequential limiting law of the finitely many coefficients of \(L_N\), all bounded for fixed list by the little-cube bound. Along further subsequences adjoin the two wall variables above, for fixed n and gaps first, then use compactness of the bounded joint laws as the gaps and finally n increase. These limits do not change the law of the coefficients of L. For any polynomial g in the two scalar labels and any coefficients k,l, the law so obtained satisfies
\[
 \mathbb E\, g(\widehat R)L_k L_l
       =\int g(J_\omega,V_\omega)\,
                    \langle\Theta X_k X_l\rangle_\omega\,d\pi .    \tag{127}
\]
Indeed prior to projection multiply the positive word and the reflected word by \(g(\widehat R)\), which is on the section. By (126) replace \(\widehat R\) by \(\bar R\), at vanishing cost by boundedness for this fixed list. In the expansion of the polynomial, collisions of any two copy indices cost \(O_g(1/n)\) with constants allowed to depend on the list. The rest are separated products after integrating the disjoint cubes. Separate the far words by blank heat in each character and use the same vacuum limit as before. This proves (127). Here \(X_k\) on the right is the ordinary degree-k elementary sum of separate f readings. Taking \(k=l=0\) identifies the law of the two labels. Polynomial approximation on their compact rectangle gives the identity with continuous tests and then with bounded measurable tests by equality of finite measures. We now call these wall variables J,V. In particular \(\mathbb E[Y^2\mid J,V]=V\), and the lower fourth bound follows by conditional Jensen. The argument did not assume a reconstructed classical probability for a chosen character.

### 34.2 A relative fourth moment from the signed table

**PROVED.** Put \(Z(z)=e^{-Jz^2} L(z)=\sum_{k\ge0}Z_k z^k\) on the limiting ordinary probability just constructed. It is still nonnegative on the real interval above, with \(Z_0=1,\ Z_1=Y\). For each fixed k,
\[
          \mathbb E[Z_k^2\mid J,V]=\frac{V^k}{k!}+o(1)              \tag{128}
\]
with a uniform **absolute** error as \(\eta\to0\), and \(|J|+V\le C\) uniformly for the fixed pitches. Here is the calculation. Apply §§31.2–32.2 to the two groups at the reflected heights with variables s and z. The proof applies to any fixed finite number of rows: keep within-row exclusion, separate the different row heights, and color and perturb within each tied group independently. Order the slots by their heights. Inclusion-exclusion uses only equalities within the same group. At strict heights all transferred singleton sums are of second norm at most one. The proof of (116) for two different lists uses the product of their coefficients at a fixed offset, of first norm at most one and second norm at most \(\eta\). In the vacuum the unpaired terms vanish as proved in §32.2. Thus for each fixed coefficient the resulting mixed Gram polynomial agrees up to \(o(1)\) with
\[
                    e^{J_\omega(s^2+z^2)+V_\omega s z}.
\]
The opposite groups are separated, so even an identical **spatial** site contributes to V. The two-slot estimates bound J and V. Insert the two scalar normalizations in (127) and compare the coefficient of \(s^k z^k\). This proves (128) conditionally on the two labels, using the uniformity in the characters. For any fixed R there is also a uniform bound
\[
                     \|Z_k\|_2\le C_R R^{-k}.
\]
Indeed the squared second norm of \(L(z)\) is read at \(\bar z,z\) in (127) with test one. The powers argument of (104), or (82) directly on the finitely many rows separated by ordinary Hölder, bounds this on the circle of radius R uniformly in the list. The bounded scalar normalization does not spoil that bound. Take the Cauchy integral in second norm. This tail estimate concerns any **fixed** R, not radii that diverge with the lists.

Here is the use of positivity. Take \(d=(V+\epsilon)^{1/2}\) at fixed \(\epsilon>0\). On \(|Y|\le4d\) one has \(Y^4\le16d^2 Y^2\). Otherwise the value \(z=-2/Y\) belongs to the positivity interval for all sufficiently small \(\eta\). Since the constant plus the linear term there is \(-1\),
\[
         Y^2\le 4\sum_{k\ge2}(2d)^{2-k}|Z_k|.
\]
In second norm the sum on the right without 4 costs at most
\[
        \|V+\epsilon\|_2
                    \sum_{k\ge2}\frac{2^{2-k}}{\sqrt{k!}}+o(1).
\]
For fixed k square the k-th norm and use (128) with bounded weight \(d^{4-2k}\), then \(V\le d^2\). For the tail use the circle estimate with \(R>1/\sqrt\epsilon+1\), then send the cutoff to infinity. This proves the bound with a limsup interpretation for varying V. Since
\[
  \sum_{k\ge2}\frac{2^{2-k}}{\sqrt{k!}}
       \le \frac{1}{\sqrt2(1-1/(2\sqrt3))}\le1 ,
\]
by the successive ratio and \(\sqrt3\ge 12/7\), the fourth moment is at most
\[
                16\,\mathbb E[(V+\epsilon)V]
                   +16\,\mathbb E[(V+\epsilon)^2]+o(1).
\]
For the displayed numerical inequality one may square \(1-1/(2\sqrt3)\ge1/\sqrt2\), obtaining \(7/12\ge1/\sqrt3\). Let \(\epsilon\downarrow0\) after the spatial-list limit. This proves (125), since the subsequential limiting law was arbitrary. A rare large derivative of a nonnegative tilt would have to be paid for by the higher coefficients of that same tilt. It is crucial here that their **conditional** squares, not their absolute pointwise sizes, were calculated.

## 35. Ordinary pinned redraws reproduce a whole family of wall laws

**PROVED · finite SU(2) Wilson measure, without a continuum premise.** There is a different gain which works also for a **single local reading**, without spreading out its weights. It gives one common representation for all superpositions of any finite number of preparations. This matters for a momentum filter or for choosing a polarization after the estimate. The error is relative to the **loss over the strip**, even if the unconditioned prediction square itself is tiny.

Use a periodic time direction of length \(2D\) lattice steps with site reflections. Denote the section of tangential links at time zero by \(\sigma\) and include the opposite section at D in \(\mathcal S\). Let F be a real column of k bounded readings in the open positive half supported between times \(s\) and l, \(0<s<l<D\), strictly beyond s. Write
\[
 Y=\mathbb E[F\mid\mathcal S],\quad
 M(d\sigma)=\mathbb E[YY^{\mathsf T}1_{\{\sigma\in d\sigma\}}],
 \qquad \Gamma_r=\mathbb E[(\Theta_r F)F^{\mathsf T}],\quad r=0,s .
\]
Reflection of each real variable is as a function of links, including its actual sign. Thus \(\Gamma_r\) is symmetric positive semidefinite, \(\Gamma_0=M(1)\). The near-wall matrix M **integrates over** the opposite cut. Let \(K_z(d\sigma)\) be the ordinary Wilson law at the center of the strip \([-s,s]\) given its two end sections z. Use the whole spatial cross-section. Let \(m=2^p\ge2\) with \(l+4ms<D\), and take \(|F|^2\le B_F\). There is a positive semidefinite matrix measure R on the two pins such that
\[
 \boxed{\quad
  M(d\sigma)\ \preceq\ \int K_z(d\sigma)\,R(dz),\qquad
        \int R(dz)=D_m=(1-1/m)\Gamma_s+(B_F/m) I_k .
 \quad}                                                            \tag{129}
\]
The inequality is for matrix measures on **all** Borel sets. No matrix entries are required to be nonnegative, only the quadratic forms. This is a single choice of R valid simultaneously for all wall measurements and all real linear combinations. R need not be the law of the actual pins. A direct test of k diagonal predictions separately would not give this statement.

### 35.1 Reflect a string of matrices

**PROVED.** Let \(B(\sigma)\succeq0\) be continuous symmetric, with \(\int B\,dK_z\preceq I\) for every z. Claim
\[
              \int\operatorname{tr}(B\,dM)
       \le (\operatorname{tr}\Gamma_s)^{1-1/m} B_F^{1/m}.          \tag{130}
\]
At zero the left side is \(\mathbb E[(\Theta_0 F)^{\mathsf T}B(\sigma)F]\) by conditional independence. For j copies of B at \(0,2s,\ldots,2(j-1)s\) in this order, leave the left word at its reflected position and translate the right word forward by \(2(j-1)s\). Call this scalar \(H_j\). Reflect through \((2j-1)s\), using the diametrically opposite section as the other cut. All the B's and the left word are in one half, the right word alone in the other, by the slack above. Apply Cauchy on the conditional vector means on these two cuts. The right square is \(\operatorname{tr}\Gamma_s\) by translation. The other square is \(H_{2j}\): the adjoint reverses the order of the matrices, each of which is symmetric. The reflected old left word is exactly the new translated right word. Hence \(H_j^2\le\operatorname{tr}(\Gamma_s)H_{2j}\). There is no factor k per reflection.

At j equal to m, condition on the complement of the m open strips centered on their respective B's. The end words are outside, and by the actual plaquette factorization the m strip interiors are independent with their own two-section laws. Integrating the ordered product gives a product of m matrices of norm at most one. They need not commute. Thus \(|H_m|\le B_F\). Iteration proves (130).

For a constant symmetric H with \(\int B\,dK_z\preceq H\) for all z, first assume H positive definite. Use \(H^{-1/2}BH^{-1/2}\) and \(H^{1/2}F\) in (130), bounding the final squared norm by \(B_F\operatorname{tr}H\). The weighted arithmetic-geometric inequality gives
\[
                \int\operatorname{tr}(B\,dM)
                           \le \operatorname{tr}(H D_m).
                                                                    \tag{131}
\]
For singular H add \(\epsilon I\) and pass down. Positivity of B forces \(H\succeq0\). Taking constant B already gives \(D_m\succeq\Gamma_0\).

### 35.2 Why a single mixing measure works

**PROVED.** In the space of symmetric matrix measures on the near wall with the weak topology against continuous functions, times the symmetric matrices, consider the convex cone
\[
        (K R-P,\ \int R+Q),\qquad R,P,Q\succeq0 .
\]
Here \(KR=\int K_z R(dz)\), P is a matrix measure on the wall and Q a constant matrix. The cone is closed. In a converging family the second-coordinate traces bound the total traces of R and Q, and the total first-coordinate traces then bound that of P. Positivity bounds the variation of every entry by the trace measure. On these bounded sets one has weak compactness on the compact link spaces, for instance by extracting on a countable dense set of continuous tests and extending the resulting bounded positive functionals. Also \(z\mapsto\int B\,dK_z\) is continuous by finite Haar integration of the strictly positive Wilson density and its normalization. This gives the closedness, equivalently by testing closure inside a neighborhood imposing the indicated trace bounds.

If \((M,D_m)\) were outside, linear separation from this closed cone would give a continuous symmetric B and a symmetric H with the pairing of \((B,-H)\) nonpositive on the cone and strictly positive on \((M,D_m)\). Testing rank-one P and Q and then a point mass R gives exactly \(B\succeq0,\ H\succeq0,\ \int B\,dK_z\preceq H\). This contradicts (131). The resulting R can have the leftover Q added at any one pin to make the second coordinate exact. This proves (129). Positivity of the difference extends the comparison to arbitrary measurable tests by positivity of the representing measures. The argument uses only compact positive Wilson integrals and site reflections.

### 35.3 Physical price and actual restrictions

**PROVED.** For the matched time-odd readings of the preceding sections take F to be the corresponding linear combinations of the little-cube predictions, with the cubes strictly beyond s. Their predictions given either pair of cutting sections are unchanged, and \(B_F\) can be fixed along refinement for every finite list. In the prescribed order the periods admit \(m\to\infty\) after each fixed list, so the total error matrix in (129) tends to \(\Gamma_s-\Gamma_0\) in the separated table, in physical units. This passage concerns the **price matrix**; the pin measure need not converge. One may always work at the cutoff.

For example, for one preparation at time t and physical \(0<s<t\), write \(V_t=\mathbb E Y^2\) in the limiting notation. At finite cutoff the probability law on the near wall tilted by \(Y^2/\mathbb E Y^2\) is dominated by a mixture of ordinary pinned-strip redraws times \(D_m/\Gamma_0\) when \(\Gamma_0>0\). In particular its total variation distance from that mixture is at most \(1-\Gamma_0/D_m\) (supremum over events), and its relative entropy at most \(\log(D_m/\Gamma_0)\) by the pointwise density ratio. The limiting allowances when \(V_t>0\) are
\[
             1-V_t/V_{t-s},\qquad \log(V_{t-s}/V_t).
\]
Here \(V_t\) is the **unselected** vacuum return at separation \(2t\). If a filter gives \(\Gamma_s\preceq (1+\epsilon)\Gamma_0\) on a fixed finite span after passing to the limits, the excess mass in (129) is at most \(\epsilon\Gamma_0\) there in those limits. Testing against any measurable \(0\preceq B\preceq I\) costs at most the trace of that excess in the chosen basis. In an orthonormal basis the average error per direction is at most \(\epsilon\). No variation of an eigenvector with coupling or phase is used.

One consequence with no unknown pin distribution is a **relative** exclusion on the wall. If an event in the near-wall data has probability at most p for every centered strip redraw, then
\[
             \mathbb E[YY^{\mathsf T}1_{\rm event}]\preceq p D_m . \tag{132}
\]
The same holds for a probability-valued wall test, including fresh randomization based on the wall. Forward maps generally use off-section links. An indicator of their failure cannot simply be used as B. For a direct example avoiding this issue take k specified **spatial bare plaquettes on the section itself**, with \(E_p\ge v_p\ge H_N^{1/4}\) in the notation of §7. Apply (41) on the pinned strip to get
\[
       p=\exp(-(1-\epsilon)g_0\sum_p v_p)
\]
in (132). This is valid for any positions, without a spatial multiplicity or a factor inverse in the small signal. More generally, an observable of links **strictly within** a fixed collar, not necessarily a section observable, has a signed estimate by the very same reflection argument if it is symmetric under central reflection. It bounds \(\mathbb E[(\Theta_0 F)^{\mathsf T} B F]\), not an expectation weighted by \(YY^{\mathsf T}\). The distinction is important for using (40). Below we give a way to keep a positive law in a collar.

### 35.4 Two positive uses in the collar

**PROVED.** First, (129) itself extends to a positive measure on the whole open strip by a choice of conditional filling. For a given polarization take the dominating mixture on the full strip with the same pins as in (129). Given its central section, keep the mixture's conditional distribution of all remaining links and pins. Feed in the actual \(Y^2\)-tilted near wall instead. Domination and the same total-variation and entropy bounds hold for these two full laws since the kernel is shared. This filling can depend on the polarization. Thus (40), (43) and (44) hold for this positive extension with the scalar domination factor \(D_m/\Gamma_0\) on the exceptional probabilities, provided the whole read stays buffered inside the strip. This is an existence statement about a filling; it gives no right to substitute the actual original conditional law of the off-section links in this assertion.

**PROVED · an ordinary conditional channel.** Here is a version in which the filling used for observation is specified independently of (129). Take L disjoint buffered physical boxes centered along the near wall, inner radii \(r\le1/4\), outer radii \(2r<s\), with disjoint closed outer boxes and rounding slack. On each inner box observe any list of bare wall links contained strictly inside. Let Z be the combined list. Given Z use the **ordinary conditional law given only Z** to sample any desired collar statistics, including original forward seeds. For any event A on that output, use the test \(B(\sigma)=\Pr_{\rm ordinary}(A\mid Z)\) on the tilted near wall. Then
\[
       \mathbb E[B(\sigma) YY^{\mathsf T}]
                   \preceq e^{2K_r L}\Pr_{\rm ordinary}(A)\,D_m .   \tag{133}
\]
Indeed under every pair of strip pins the law of Z is dominated by \(e^{K_r L}\) times the product of its ordinary box marginals. Condition on the complement of the disjoint outer boxes, then use (32) and the identical interior law in each box. Under the ordinary measure the reverse domination costs another \(e^{K_r L}\) by the lower half of (32). Apply (132) and the tower identity. For k specified defects at level i in (40), L at most k and fixed r, the coefficient is at most \(\exp(-k H_i^{1/10}/2)\) for all sufficiently late i. The statistics may involve all the observed patches jointly. Unlike a comparison using only the bare probability of a defect, this estimates its cost relative to a transmitted signed signal. Observing the full exterior between patches as well would invalidate this proof.

## 36. Put the change with distance under the same estimate

**PROVED on paper under §34.** A very small **loss** of prediction can be carried by rare configurations even when neither endpoint is so carried. Subtracting two separately truncated squares could cost more than that loss. For the actual ordinary wall one can instead bound a fourth moment relative to the loss itself.

Take a fixed positive physical step s, a spatial grid pattern as in §34 at fixed height t, and in each character write \(v_t\) for its single word vector, \(V_t=\|v_t\|^2\). In this section \(V_t\) is phase dependent. Let \(Y_r\) denote the signed prediction at the **same wall** of this list translated to height r. Use
\[
 a_1=\tfrac12,\qquad a_{n+1}=a_n\frac{2n-1}{2n+2},\qquad
 Z^{(l)}=Y_t-\sum_{n=1}^l a_n Y_{t+2ns},\qquad
                  \Delta_\omega=V_t-V_{t+s}.
\]
These are linear combinations of ordinary Wilson integrals before taking any limit, with alternating contributions kept inside each redraw. Then
\[
\begin{split}
 \lim_{l\to\infty}\lim_* \mathbb E |Z^{(l)}|^2
                      &=\int\Delta_\omega\,d\pi,\\
 \limsup_{l\to\infty}\limsup_{\eta\to0}
 \left(\limsup_*\mathbb E |Z^{(l)}|^4
                          -32\int\Delta_\omega^2\,d\pi\right)&\le0 .
\end{split}                                                        \tag{134}
\]
Here \(\eta\to0\) denotes the given sequence of spread lists. The first equality holds even for fixed list.

Indeed the series \(1-\sum_{n\ge1}a_n x^n\) solves \(2(1-x)f'=-f,\ f(0)=1\) by the recurrence, so equals \(\sqrt{1-x}\) on \([0,1)\). All \(a_n\) are positive and sum to one by monotone convergence at 1. Thus the convergence is uniform on \([0,1]\). The phase vector for the combined prediction converges to \((1-e^{-2sH_{\rm time}})^{1/2}v_t\), whose square norm is \(\Delta_\omega\). The error in the squared norm is bounded by \(2V_t\sum_{n>l}a_n\). The \(V_t\)'s are uniformly bounded at the fixed pitch and height. Apply (125) at fixed l after normalizing the combined second norm of coefficients, which lies between one and two. Then take l large. No moment is taken on a torus after fitting an infinite train into it.

For any event A of ordinary probability at most p, even if chosen from the actual fields and auxiliary randomization at each cutoff, the corresponding upper bound for \(\mathbb E[1_A |Z^{(l)}|^2]\) is
\[
                    \sqrt{32p}\left(\int\Delta_\omega^2 d\pi\right)^{1/2}
                                                                    \tag{135}
\]
with errors tending to zero in the second order of limits of (134). This is Cauchy using the joint law, with no independence condition on A. For instance if the root mean square of \(\Delta_\omega\) is at most twice its mean and that mean stays positive in the spread limit, events of probability at most \(1/512\) can carry at most half the loss in those limits. The size of the mean does not enter that fraction. If the response lives on rare phases one must retain the phase second moment. The actual fourth estimate cannot replace it by the square of the mean. Also (135) concerns this square-root-filtered observable. It gives no such bound on a two-time sample path increment by equality of second moments alone.

**PROVED · the surviving physical channel.** For the modulated lists of (124), the loss has a particularly simple value at nonzero spatial transfer. With \(a_*\) the spatial pitch and \(\mathbf k_m=(\theta_0+2\pi m)/a_*\), its limit is
\[
 \Delta_\omega=
 (2\pi/a_*)^3\sum_{m\in\mathbb Z^3}
 \int e^{-2tE_m}(1-e^{-2s E_m})
      \frac{d\mu_{j,\omega}}{d^3\mathbf p}(\mathbf k_m,ds'),\quad
 E_m=(|\mathbf k_m|^2+s')^{1/2}.                                   \tag{136}
\]
The density is the shell expression in §30 with \(s'\) the invariant mass squared. Apply the same periodization and cosine calculation to the new positive multiplier. In particular, at transverse momentum (component j zero), the central term per spatial momentum cell is exactly
\[
  \frac{|\mathbf k_0|^2}{4}
       \int_{(0,\infty)}\frac{s'}{E_0}\,
            e^{-2tE_0}(1-e^{-2sE_0})\,d\rho_{2,\omega}(s').
\]
The longitudinal scalar and the null term vanish here. At fixed transverse \(\mathbf k_0\ne0\) and \(a_*\downarrow0\) all other terms after removing the cell factor vanish exponentially, by the bound in §30. This calculation, including (134), takes the spatial limit at each pitch **before** decreasing the pitch. If \(\mathbf k_0\) is of order \(1/t\) and \(s/t\) is fixed, the positive factor \(1-e^{-2sE_0}\) can be of order one even without a gap. I have not shown the required smallness of the spin-two weight on this band.

**FAILED · a shortcut to the sign.** The fourth-moment argument does not give a positive lower bound on the extra decay above the light-cone rate. At the level of (136), weights concentrated at \(0<s'\ll|\mathbf k_0|^2\) have the extra multiplier \(s'\), but the ratio of transmitted squared signal over a step s to the initial squared signal tends to \(e^{-2s|\mathbf k_0|}\) as \(s'/|\mathbf k_0|^2\to0\) for \(s|\mathbf k_0|\) fixed. This follows by cancellation of the same positive prefactor. The law of a centered scalar Gaussian Y of variance V also has the positive tilts \(e^{zY-z^2V/2}\) with the Gram kernel in (128), by completing the square, and fourth moment \(3V^2\). Hence positivity of the tilts and the relative fourth bound alone supply no such extra rate. Neither example describes a constructed Yang–Mills phase.

## 37. What a collection of separated wall patches loses on the actual field

**PROVED under (32), in the physical geometry of §35.4.** Here one can use the actual outside law. Use the same L disjoint boxes, with \(2r<s\), and let \(U_i\) be the full list of the bare wall links in the ith inner patch, \(\nu_i\) its ordinary marginal. Put
\[
                  \epsilon=e^{-K_r}>0 .
\]
One can decrease \(\epsilon\) to any smaller fixed positive number. No claim about its numerical size is needed. Let h be a square-integrable real function of the patches. Suppose averaging h in the product law \(\prod_i\nu_i\) with **any fewer than d coordinates kept** gives zero, as a function of the kept coordinates. Then, for a scalar F as in §35 and its signed prediction Y,
\[
 \boxed{\quad
     |\mathbb E h Y|^2\le
      \Pr\{\operatorname{Bin}(L,1-\epsilon)\ge d\}
                   \ \mathbb E h^2\ \Gamma_s .
 \quad}                                                            \tag{137}
\]
All expectations on the right outside the binomial probability are from the **actual ordinary law**. In particular separately zero mean in each coordinate, with every other coordinate fixed, gives \((1-\epsilon)^L\). This exponential suppression survives refinement for physical patches. It applies to any such function, not just a pure product. It is an estimate on correlation with a distant reading. It is not an estimate on the variance of h itself.

Indeed condition on all the links outside the open outer boxes. The true patch laws are independent there and each dominates \(\epsilon\nu_i\) by (32) and the unchanged inner specification. They are also absolutely continuous with respect to \(\nu_i\). Thus they admit independent Bernoulli choices, drawing from \(\nu_i\) with probability \(\epsilon\) and from the positive normalized remainder otherwise. Conditional on the choices, if fewer than d remainders occur, integration gives zero by the assumed cancellation and absolute continuity. Cauchy in the choices and draws therefore bounds the square of the conditional mean of h by the binomial factor times its actual conditional second moment.

Now \(\mathbb E hY=\mathbb E h F\). Reflect about s. The other cut is at \(s+D\), and h and F are on opposite sides. Cauchy on the two conditional means costs \(\Gamma_s\) for F and \(\mathbb E|\mathbb E[h\mid\mathcal S_s]|^2\) for h, where \(\mathcal S_s\) contains these two cutting sections. Both sections are exterior to the boxes. Conditional Jensen and the preceding bound prove (137). For a single patch this bounds the **entire** squared prediction from its links for a centered F by \((1-\epsilon)\Gamma_s\), by duality with the ordinary centered h. The same argument tests a vector F in any direction and has no cost for the number of independent test coefficients.

**PROVED · opposite end of the degree range.** For an additive test \(h=\sum_i h_i(U_i)\), with each \(h_i\) centered in \(\nu_i\), there is a bound without an exponentially weak binomial correction at \(d=1\):
\[
  |\mathbb E hY|^2
      \le \Gamma_s\left(\mathbb E h^2
                        -\epsilon\sum_i\mathbb E h_i^2\right).
                                                                    \tag{138}
\]
Indeed the conditional variance given the outer complement is the sum of the conditional variances. Each is at least \(\epsilon\operatorname{Var}_{\nu_i} h_i\) by minimizing the mean square over constants and using the same lower domination. Use the preceding reflection and total variance. In particular, if \(\Gamma_0>0\), the exact bound on the quality of any such approximation to the prediction is
\[
         \mathbb E|Y-h|^2
              \ge \epsilon\sum_i\mathbb E h_i^2-(\Gamma_s-\Gamma_0).
                                                                    \tag{139}
\]
This follows by bounding \(2\mathbb E hY\) by the sum of the two nonnegative factors in (138). A very slowly changing unit signal represented by such a sum therefore needs a large ratio of the actual variance to the sum of the individual variances, or a substantial approximation error.

**FAILED · extension to all wall functions.** Between the separately centered and the additive cases the two measurements of size differ. Even if a function has a small norm under the actual law, expanding it in the product patch law and taking absolute values can lose a factor exponential in L by (32). The binomial upper tail in (137) tends to one for fixed d as L increases. Nothing here guarantees that a filtered wall signal has most of its actual norm in the range where (137) contracts. Even perfectly spread predictions from §34 could be sums with a diverging variance ratio in (139).

### 37.1 Delete many observed patches with no product expansion

**PROVED.** There is a partial solution to that problem using the fourth moment on the ordinary law. Let \(h=\mathbb E[Y\mid U_1,\ldots,U_L]\) and \(v=\mathbb E h^2\). Choose J uniformly among subsets of m patches to erase, independently of the field. Denote by \(v_{-J}\) the squared second norm of the best prediction from the remaining patches in the ordinary law. When \(\Gamma_s>0\),
\[
 \boxed{\quad
   0\le v-\mathbb E_J v_{-J}
     \le 2\alpha+4\exp(C_\epsilon m^2/L)
                    \sqrt\alpha\,(\mathbb E Y^4)^{1/2},\qquad
                 \alpha=v-v^2/\Gamma_s .
 \quad}                                                            \tag{140}
\]
The square root multiplying the fourth-moment factor is a square root of a variance. All the quantities on the right besides the fixed comparison constant are actual moments. The formula works for arbitrary h of the stated form, without expanding in the reference law. The mean loss is a prediction variance difference, not its square root.

**Proof.** Write W for the outer complement and \(g=\mathbb E[h\mid W]\). The reflection proof of (137) before the erasure estimate gives \(v^2\le\Gamma_s\mathbb E g^2\), so \(\mathbb E|h-g|^2\le\alpha\). Redraw the erased patch inputs independently from their \(\nu_i\), leaving the rest alone. Call the resulting list \(U'\). The conditional law given W of the original list is a product of laws \(p_i\). For \(r_i=d\nu_i/dp_i\le1/\epsilon\), the new law, averaging over J, has density
\[
                         D=\mathbb E_J\prod_{i\in J}r_i
\]
against that product. It obeys \(\mathbb E[D^4\mid W]\le e^{C_\epsilon m^2/L}\). Indeed expand in four independent subsets. A site chosen q times costs at most \(\epsilon^{-(q-1)}\) for \(q\ge1\), since the first factor has mean one. Add the subsets successively. Conditional on the union of the previous ones of size \(l\le3m\), the extra price is \(\epsilon^{-|J\cap{\rm union}|}\). Its mean is at most
\((1+(\epsilon^{-1}-1)l/L)^m\): expand over subsets of the m draw positions, using that any k specified draws without replacement all hit the union with probability at most \((l/L)^k\). Multiplication proves the bound.

By Hölder with exponents 4, 2, 4 and conditional Jensen,
\[
 \mathbb E|h(U')-g(W)|^2=\mathbb E D|h-g|^2
       \le e^{C_\epsilon m^2/L}\sqrt\alpha\,2\|Y\|_4 .
\]
Given the retained inputs and J, averaging the replacement values in \(h(U')\) gives an admissible predictor for h. The best such predictor is also the projection of Y there. Its mean square error for h is \(v-\mathbb E_J v_{-J}\). Bound it by \(\mathbb E|h(U)-h(U')|^2\), subtracting g from each term and using the square inequality. This proves (140).

**PROVED · scale of the gain.** For example, when \(\mathbb E Y^4\le K\Gamma_0^2,\ v\ge(1-\delta)\Gamma_0,\ \Gamma_s\le(1+\delta)\Gamma_0\) with \(0<\delta<1\), one has \(\alpha\le2\delta\Gamma_0\). Erasing \(\lfloor\sqrt L\rfloor\) uniformly chosen readings then loses at most \((4\delta+4e^{C_\epsilon}\sqrt{2K\delta})\Gamma_0\). Equation (125) supplies a bounded K, for example in the spread limit when the phase second moment of V is bounded by a fixed multiple of its squared mean and the latter stays positive at the fixed pitches. A fixed positive fraction of the readings would instead cost an exponential in L here. The bound does not prove that the selected patch data recover most of the original wall signal. It quantifies what that recovery would have to survive.

## 38. Current checkpoint

**ARGUED · session four.** Incoming attack SHA-256 180f3a8f93e7ec89d5f5d8bb1bef5659e8c9911a289265e2a03a994498abdd90. All entries of the [third source list](work/sources-3.sha256) matched on entry. Sessions one and two used the [first](work/sources.sha256) and [second](work/sources-2.sha256) lists. The [fourth](work/sources-4.sha256) pins the principal additional reads. New work is §§24–37 and [WallReturn.lean](work/WallReturn.lean), finite scalar steps only, unrun like [Prices](work/Prices.lean), [AngularPrice](work/AngularPrice.lean) and [Rows](work/Rows.lean). No numerical process or kernel was used for these proofs. The calendar, reconstruction data, common phase estimates, and even tori for (125) are explicit premises. A and B stay assigned.

**GUESS · next decision.** Work directly on (140) with a nonzero transverse modulation as in (136). Use a fixed physical patch pitch and corridor at each scale. Measure how much of Y the patches actually capture before interpreting the estimate. For the next calculation keep the original law and retain each patch with probability p. Put \(h_J=\mathbb E[Y\mid U_J]\) for the true joint marginal, \(v(p)=\mathbb E_J\|h_J\|_2^2\). Differentiating the finite Bernoulli polynomial gives
\[
 v'(p)=\sum_i\mathbb E_{J\subset[L]\setminus i}
                       \|h_{J\cup i}-h_J\|_2^2 .
\]
Indeed each derivative subtracts the omitted-coordinate expectation from the included one and the projections are nested. For a fixed retained set sum the variance terms using the independent outer-box redraws conditional on W in §37.1. The unresolved term is the change of the posterior of W on revealing one more patch. Keep that signed term. The leverage is that the approximant is an actual conditional mean, whereas the likelihood comparison of (140) works for any function with the fourth bound. Test first for \(1/2\le p\le1\). Stop if the method still requires an exponential change of measure in the number of erasures. An observation on the entire near wall may use links between patches; (133) does not permit revealing those links for free.

**ARGUED · other open direction.** Try to identify the mixing measure in (129) by including observations near the strip ends in the reflected matrix string. The immediate problem is that an off-center insertion is not generally symmetric under the central reflection and the reflected pair is a matrix product in reverse order. Test one pair of mirrored thin layers before repeating. Do not infer control of the joint near and antipodal law from the marginal M. The uniform-in-height and constant-row routes already have their physical cost in (122)–(124); a further Gaussian calculation at zero momentum alone cannot settle the question.

## Sources and extent of reading

**CITED · outside the supplied record.**

* Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), §§3–4, pp. 5–6 and footnote 1. Read the target passage directly.
* Edwin Boston III, [The mass gap of four-dimensional Yang–Mills theory from the Wilson lattice](https://raw.githubusercontent.com/edwinboston1-svg/Clay-Complete-Yang-Mills-III/ecfd02bb316d5c9abec0ad3da2c6ea2a5952bf52b9373dbe080f7411e0563957/The%20mass%20gap%20of%20four-dimensional%20Yang-Mills%20theory%20from%20the%20Wilson%20lattice%20-%20Edwin%20Boston%20III%20-%202026-12-12.md), §§2.3 and 10.2–10.4, the half-shift idea only, through the record [scan §15](drafts/arxiv-scan-2026-12-25.md#L284) and [new-tools §4](drafts/new-tools.md#L157). I did not read that manuscript directly or rely on its claimed conclusion. The proof and table used in §2.5 are the local version.
* The expert prompt is my own. I used no statement by David Brydges. The elementary character, spectral, interpolation and conditioning calculations are given in the text.

**CITED · supplied material read at the indicated places.** These are written inputs or leads. A file reporting a check is evidence of its report only here. Sessions two through four used no additional outside source. The local analytic continuation and spatial commutator arguments have been given explicitly.

* For §§24–37 I used the preceding calculations, Claude Opus 5.6, [VT §§3.1–3.3, Lemmas 1, 2, 4–6](record/library/opus56-free-e.md#L136), Astra, [Check of VT §§2–4, inverse, variation, energy cuts and chamber identifications](drafts/push/2745.md#L53), and Astra, [Transfer CXXV.1 (839)–(840), including the null orbit](record/ym4d-method-transfer-astra63/transfer.md#L15506). Read those arguments directly. I also consulted the findings index through item 88 and the opening examples and conclusions of [2744](drafts/push/2744.md#L27) and [2753](drafts/push/2753.md#L512) for scope. No new theorem from those reports is used.

* OpenAI, [November release, public definitions](_releases/OpenAI-YM-20261104/lean/YangMills), the declarations named in §16.1 in Existence, FiniteVolume, CorrelationHierarchy, LatticeFields and StressTensor, the WilsonLattice conventions and [Euclidean stress](_releases/OpenAI-YM-20261104/lean/YM/Euclid/Stress.lean) on the real tensor and signed transformations. For reconstruction I used Astra, [Check of the vacuum threshold theorem VT](drafts/push/2745.md#L204) §§4.1–4.4, especially (4)–(8), and §2 Lemma 6 together with Claude Opus 5.6, [VT §3.3 Lemma 6](record/library/opus56-free-e.md#L312). The Wightman and VacuumReconstruction declarations were located in the release. The detailed chamber bridge is used through 2745. I did not audit the internal proof trees.
* Codex, [LG1. Lattice Gibbs states and all mirrors](record/library/lg1.md#L206), Lemma 7 on alternating adjoints. Astra, [What can a preparation bound tell us about a Yang–Mills vacuum?](drafts/push/2677.md#L3966), §§53.3–54 and 57 on odd probes and ordinary second moments, and [2744](drafts/push/2744.md#L348) §18.2 (B84) on reflected powers. These motivated the row calculation. For orientation I also read the indicated summaries of Astra [2717](drafts/push/2717.md), [2720](drafts/push/2720.md), [2733](drafts/push/2733.md) and [2746](drafts/push/2746.md), and Claude Opus 5.6 [2732](drafts/push/2732.md) §§4.6–4.8. No theorem about an active job was inferred from these leads.
* For §§18–23 I used also Astra [Build §§71–72](record/ym4d-fresh-attack-astra63/build.md#L8602) Theorem 191, Corollary 192 and Theorem 193, Claude Opus 5.6 [Unwinding D.8](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L1612) D8.1 and D15–D16 with D3 and R2, and Astra [Transfer](record/ym4d-method-transfer-astra63/transfer.md#L15506) CXXV.1 (839)–(840), the endpoint (845) for comparison and CXXXIX.1 (938)–(942) on the common space. These passages were read directly.

* Claude Opus 5.6, [Unwinding, (K-unif) and the mass gap](record/ym4d-opus56-free/snapshots/unwind-20261224.md), row 2615. I used §§4.4–4.5, (I0)–(I7), S′ and S1 for the shell comparison. For the erasure and diagrams I read Appendix C.1–C.5, Appendix D.1 (R1)–(R5), D.2 Lemma D1, D.3 D2–D4, D.4 D5 and the related estimates in D.5–D.8, especially D15–D19. For scope see the remarks on S″ in §4.5 and Appendix F.1 on unobserved outputs. I take the compatible calendar and comparison premises as stated in §7.1, without claiming an independent proof of Appendix E or of the release.
* Astra, [When a gap in the energy density detects the full spectrum](record/ym4d-fresh-attack-astra63/build.md), §§64–65, (501), Lemma 181 and Theorem 183 for the coordinates and lists, §71 Theorem 191 and proof of (517) for unrestricted periods, also the collar calculation around (670). I read these passages. The auxiliary construction in §§69–70 is an input to that theorem. Astra, [A reader's audit of S3](drafts/push/2685-check.md#L105), §§6–7 including (E1), and [Which low energies survive the continuum limit?](drafts/push/2710.md#L449), §5.4 (21). I used the latter for comparison of norms only.
* OpenAI, November release. Read the [construction](_releases/OpenAI-YM-20261104/lean/YM/Source/Construction.lean) and [insertion](_releases/OpenAI-YM-20261104/lean/YM/Source/Insertion.lean) interfaces at the places detailed in §7.2, [Reference](_releases/OpenAI-YM-20261104/lean/YM/Labels/Reference.lean) on letters, [History](_releases/OpenAI-YM-20261104/lean/YM/RG/History.lean) on schedules and transfer, [Masks](_releases/OpenAI-YM-20261104/lean/YM/RG/Masks.lean) on support mass, [Activities](_releases/OpenAI-YM-20261104/lean/YM/RG/Activities.lean) on forced labels and gas, and [Accent](_releases/OpenAI-YM-20261104/lean/YM/MergeProof/Accent.lean) on the marked density. These were source reads only.
* Astra, [One sign](drafts/push/2735.md#L631), §§63–64 and conclusion, and the updated findings index through item 85 for the status of that job. For the angular direction I used the seven summaries linked below, especially 2749 §§5–8 as described by its author, and read the related color propagation comparison in [Astra row 1283](record/library/gap-solve32-astra62.md#L87), (8)–(9). The latter is not a premise for (51)–(63). No missing formula from the live sessions was inferred from a summary.

* Owner, [findings index](drafts/push/README.md), items 1–83, and the seven authors' [running summaries](drafts/push/now-running.md), 29 December, 14:25 UTC. The active jobs' claims and numbering in this note come from these summaries. Item 83 is used at index resolution. The [diagonal argument](drafts/push/diagonal-pair.md) and the index's items 77–82 informed the choice of test.
* OpenAI, [November release description](_releases/OpenAI-YM-20261104/README.md), existence and matching sections and the challenge and solution entries linked in §1. I did not audit the proof trees.
* Astra, [2730](drafts/push/2730.md) §2, [2740](drafts/push/2740.md) opening split, [2745](drafts/push/2745.md) §§3–5, [2675](drafts/push/2675.md) (4). Claude Opus 5.6, [2732](drafts/push/2732.md) §§4.9, 5.4, [One coupling is enough](drafts/one-coupling.md) §0 and Appendix A, [2594](record/library/opus56-free-e.md) §§4.4–4.5. For the slope issue see also the local authors' [no-gap account](drafts/no-gap-account.md) §9.1 Theorem 5, [Carbon slope](drafts/carbon-slope.md) §3, and [2670](drafts/astra-2670.md) §§1, 2, 6.
* Astra, [2446](record/library/cmtex-slice.md#L58) lines 58–86, [2456](record/ym4d-method-transfer-astra63/transfer.md) CXXXII.1–2, CXXXVII.2, CXXXIX.3, CCVIII (1430), CCLXXXVI–CCXC (1960), (1968), (1983)–(1984), CCXCV–CCXCVI.2 (2014) and following estimate. The local [SeedTotal](record/ym4d-method-transfer-astra63/SeedTotal.lean) supplied a Lean syntax example. The turn table and geometry came from the local [new-tools](drafts/new-tools.md#L157) §§4.1–4.3. All the cited numerical lattice inputs are conditional as specified in §2.



# XR174i. Longer scales for the rate obstruction and the time components

22 December 2026 UTC. OpenAI Codex. Working proof, independent review open. Use [DS174i](stencils174i.md) with the new $K$ throughout the corrected motion of [JM173i](adapt173i.md) and [FH173i](four173i.md). Below $\sqrt\beta$ the original results still suffice. We separate two ranges. No long-distance matching assumption is used.

## 1. Statements

Put $\epsilon=\beta^{-1/2}$, $K=\lfloor\epsilon^{-1/18}\rfloor$ and
$$
 L_f=\epsilon^{-1}K^{1/16}/\sqrt{\log(2K)}
                 \asymp \beta^{1/2+1/576}/\sqrt{\log\beta},
 \qquad L_v=\beta^{1/2+1/300}.                                               \tag{1}
$$

* On the ordinary periodic tori with even sides at least $64J$, for dyadic $\epsilon^{-1}\le J\le L_f$ the bounds JM (1), FH (1), [LM173i (1)–(2)](motion173i.md), [PE173i (1)–(7)](edge173i.md), [DM173i (1)](mixture173i.md), [NL173i (1)](noise173i.md) and [JT173i (1)–(3)](joint173i.md) hold with their respective remaining hypotheses. In particular every proposed exponential per period in endpoint-rate, FR62 (7) or CI62 (3) satisfies
$$
                        \gamma_\beta\le C/L_f .                              \tag{2}
$$
The same ceiling holds for $(3-\delta_\beta)/C_\beta$ in CR62 (2). No dependence on the spatial volume is allowed in $C$ here. The simultaneous time conclusion [PH174i (2)](phase174i.md) holds for $m=o(L_f)$.
* On the fixed-coupling thermodynamic limits of [PA174i](path174i.md), the four-coordinate conclusions of [SP174i](space174i.md), PH and [BD174i (1)–(6)](bands174i.md) apply to every sequence
$$
                            m\to\infty,\qquad m=O(L_v).                     \tag{3}
$$
In particular the spatially continuous system they generate has no gap above zero even after selecting almost any time-ergodic component. On the full law there is joint weight in the energy and momentum windows of BD (6). This conclusion concerns systems retaining the specified observations. The rate bound (2) has only been deduced at $L_f$.

## 2. Gradients of the corrected field

Here are the power checks and estimates needed for this change of lengths. For the finite assertion allow $J$ through $L_f$. For the volume-first assertion allow $J\le C_* L_v$ for any **fixed** $C_*$, after taking the thermodynamic limit for each $\beta$. Use $\epsilon^{-1}\le J$ for both. In particular
$$
 J\le C K^{18+0.12},\qquad
 \epsilon J\le C K^{0.12},\qquad
 \epsilon^2 J=o(1).
$$
Constants in intermediate errors for the second range may depend on $C_*$. In the first range use the fourth-norm rectangle bound of FH (4) with exponent $\nu=3/4$ and multiplier $l(b)=\sqrt{\log(2b)}$ at length $b$ up to $16J$. The proof uses $\epsilon^2 J=O(1)$ in the crossing series. For the second range use PA (1) with $\nu=51/100$ and $l=1$, applicable since $16J\le\beta$. The corner interpolation of JM §2 and FH §3 then gives fourth-norm errors $C\epsilon b^\nu l(b)$ for comparisons along distance $b$ on one plane, $C\epsilon J^\nu l(J)$ for a coordinate column, and $C\epsilon$ for the unit differences. Indeed the dyadic sums of $a^{\nu-1}l(a)$ for $a\ge b$ cost $C b^{\nu-1} l(b)$, and sorting dyadic paths costs the sum over the smaller scales of $C\epsilon a^\nu l(a)$. The same bounds with fraction-dependent constants apply on the self-contained slabs of JM for a fixed dyadic fraction of $J$.

Write $H=K^4$ as in DS. The fourth-norm discrepancy when comparing columns in one such block to one coordinate unit column at the block base is bounded by
$$
 \eta=C(\epsilon J^\nu l(J)+\epsilon H^2)
 \le\begin{cases}
 C K^{-4.4}&\text{finite},\\
 C_*' K^{-8.6}&\text{volume first}.
 \end{cases}                                                               \tag{4}
$$
For the first line use $J\le C K^{18+1/16}$, and for the second use $18.12(0.51)<9.4$. Compare the coordinate paths by boundedly many rectangular interchanges and the local path error $O_4(\epsilon H^2)$ as in FH §4.

Use JM (5) with $r\ge\epsilon^{-1}$, $r\le J$, and $d_r=1/(\epsilon r)$. In the bulk, in place of FH (5) we have
$$
 \|d_Lu^K/\epsilon+2 V a_K\|_4
 \le C\left[K^{-(1-\nu)/2}l(K)+\epsilon^{1/2}K^4
                         +K(\epsilon K^2+\eta^{1/2})\right]=:e_K.             \tag{5}
$$
First do (5) in coordinate frames of radius $O(K)$ about each output site. Rotate this comparison intact to the block frame of radius $O(H)$ only afterwards, using (4) on the retained column and comparing the face transports in §3 below. In particular no change at radius $H$ is charged against the eighth norm of $c^0$. The covariant walk identity of JM §3 is exact. Replacing the shifts in a common frame costs $C\epsilon^{1/2}K^4$ by FH §3, using $\|c^0\|_8\le C\epsilon^{-1/2}$. The ordinary curl term costs $C K(\epsilon K^2+\eta^{1/2})$ by the cube or single-face product and bounded columns multiplying a face. For the remaining walk applied to $c^0$, each length-$b$ line sum through $2K+1$ has fourth norm at most $C(b^\nu l(b)+b\epsilon^{1/2}K^2)$ by telescoping the transported difference and changing the transports in the common frame. On intervals of length $\lfloor\sqrt K\rfloor$ multiply the maximal prefix norm bound by the walk variation plus endpoint weights, summing to $C/\sqrt K$ as in JM (6). This proves (5). Boundary gradients are $O_4(K)$ also across a change of prescription. The cap in FH §1 can be used or omitted in estimates at zero since all relevant counts are polynomial in $K$ and the scaled face tails have all fixed moments.

## 3. Second derivative including the determinant

Let $T$ have the one-sided convention of FH §1. We compare $-T/\theta^2$, $\theta=\epsilon/J$, to the **one-sided** sum of the squared mask differences in [MS174i §2](mask174i.md) divided by $\epsilon^2$, counting half of the spatial weight at zero. Work in second norm with errors divided by $J^3r$. For $r\ge\epsilon^{-1}$ we claim the error is at most
$$
 C\left[e_K\sqrt{\log(2K)}+K^2\eta^{1/2}
                    + K^{-1/2}\sqrt{\log(2K)} + K^{-1}\right]=:b_K .         \tag{6}
$$
We give the cost details because the old crude $K^4$ times a column error need not suffice.

Use the exact expansion and trace signs in JM (2), (7). In the parallel difference retain the mask difference times the common unit column as in MS. Its coefficient is bounded by $C d_r\le C$. This term has zero inner product with $c$ and $(T_1-I)W$, and $V$ kills it in the signed face term. The discrepancy of the column on this mask term is $O_4(\eta+\epsilon K)$. The other gradient error (5) pairs with $a_K,U_K,F$ and this mask term at cost $C e_K\sqrt{\log(2K)}$ by DS (2). Its square also fits. The scalar holonomy error costs $C\epsilon K^2$ by the eighth-norm argument of FH §4.

In all other local quadratic face replacements there are at most **two** scalar filters, each of coefficient first norm at most $C K$ by DS §2, also with fixed first differences. This includes the local derivative row of the transverse correction after removing $\theta$, where a face is replaced by its signed incidence. A forward row paired with its reverse in the trace costs at most $C K^2$ in absolute coefficient sums. To use these counts first expand in the individual transported face inputs. An error in a bounded column or rotation of fourth norm $\eta$ has eighth norm $O(\eta^{1/2})$, so against two face factors in eighth norm it costs at most $C\eta^{1/2}$ in second norm. Changes of the mask in an incident or reverse stencil cost $C K/r$ and the local path and incidence errors cost $O_q(\epsilon H^2)$ in every fixed norm. This gives $C K^2(\eta^{1/2}+K/r+\epsilon H^2)$ for the local substitutions, including comparing the columns throughout a block. In the mixed term one may first replace the parallel difference using (5). The transverse factors against that error have fourth norms $O(\sqrt{\log(2K)})$ by DS after their individual transport and column comparisons. The same order holds without these comparisons by taking their individual costs $C K(\eta^{1/2}+K/r+\epsilon H^2)$.

For the other estimates the old crude bounds suffice. Put $R_0=\sqrt{J\log(2J)}\le C K^{9.1}$. By JM §4 and FH §4 the nonlocal derivative remainders cost $C\epsilon K^3 R_0$ for the mixed trace and $C\epsilon K^2(K+R_0)$ for the transverse remainder in fourth norm per row. The latter times $C K^2$ or itself is $O(K^{-1})$. The on-site commutator trace costs $C\epsilon K^4$ and the time boundary rows cost $C K^5/r$. Each fits (6). This accounts for all terms outside the three unaveraged quadratic lines and local trace of JM (7).

For those lines use the blocks of FH §4 at side $H=K^4$. Substitute the common unit column **only after bounding** the quadratic tensor entries with the columns removed. For their block averages centered at the free means, the second moment replacing FH (6) is at most
$$
                         C(K^{-1}\log(2K)+K^4 H^{-4}).
$$
Indeed each term involves a bounded number of the filtered variables DS (1) and their unit translates. Apply DS (2) before expanding their scalar coefficients. This gives the first summand for the two- and four-factor comparisons, including multiplication by a free pair of size at most $C\log(2K)$ when centering. The two cross pairings in the free expression are bounded as in FH (6), expanding now and using the square-summable projection columns for each fixed set of offsets, with total absolute coefficients $O(K^4)$. Divide partial blocks by full block volume. The covering still costs $O(J^3r)$. The trace stays inside the free mean and the free calculation JM §5 gives $O(K^{-1/2})$ uniformly over the unit column. Summing in second norm proves (6).

## 4. Return to the scores

On the finite range (6) gives $b_K=O(K^{-1/8}\log(2K))=O(d_r^2)$. The mask square itself costs $O(d_r^2)$ before rescaling. Restore $\theta^2 J^3r$ to obtain $C J/r$. For $r<\epsilon^{-1}$ use the frozen estimate as in JM §2 and FH §4. The full second-derivative identity JM (2) and the two reflected halves therefore give JM (1), including its short-slab version with fixed fraction. The velocity errors are the original $O_2(\epsilon K)$ and $O_2(\epsilon K^2)$ in units $\theta$ by the walk formula and the coefficient bound. This proves the required score estimate for both capped and uncapped corrections at zero.

For the fourth moment on full-height frames check the finite map as well. In the block notation of FH (7) we have
$$
  \|D\|_{\rm HS}\|E\|_{\rm HS}\le C(\epsilon J)^2 R_0\epsilon K^4
          \le C K^{-4.6},\quad
  \|F\|_{\rm op}\le C K^{-5.7},\quad
  \|F\|_{\rm HS}\le C K^{2.13}.
$$
Here $F$ is the transverse derivative block in that formula. Indeed the large term in the operator bound is $\epsilon J\,\epsilon K^3 R_0$. The bounds also cover the wider powers in §2. Thus the Schur perturbation with $ED$ inside has trace norm $O(K^{-4.6})$ including the bounded differential matrices. Its operator norm plus the linear operator bound, times the square of the Hilbert–Schmidt bound, is $O(K^{-0.34})$. Invertibility, the degree argument and the analytic log expansion on the disk in FH §5 still hold. The first trace change due to the exponential differential is at most $C J^2\theta\epsilon K^3 K^{2.13}$, the second at most $C\theta\epsilon K^3 K^{4.26}$. Here the trace estimate pairs the Hilbert–Schmidt norm of $F$ (already scaled) with that of $B_w-I$, bounded by $C J^2\theta\epsilon K^3$. The first bound is $O(K^{-12.75})$ and both vanish. The third and fourth action derivatives cost at most $C\beta J^4(\theta^3\epsilon(1+K^3)+\theta^4)$ in second norm as in FH §5, which stays bounded. Therefore FH §6 with the same partition derivatives gives FH (1).

On the volume-first range at $r=J$,
$$
        b_K\le C\{K^{-0.245}\sqrt{\log(2K)}+K^{-1/2}\sqrt{\log(2K)}\},
        \qquad d_J^{-2}\le C K^{0.24}.
$$
Thus $b_K/d_J^2=o(1)$. This is the reason for the different exponents in (1). All estimates using PA here are taken in the thermodynamic limit, using local identities at fixed $\beta,J$ first. In particular we have MS (2)–(3) for this longer range by retaining the deterministic square in §3, including the half weights. Its leading constant is independent of $C_*$. For $J<\sqrt\beta$ use MS itself with its original choice of stencil. At the two heights of PH one only needs unconditional score control for the weaker statement there. For the stronger BD lower one height $J$ at lag $R$ suffices.

## 5. Transfer and translations

We spell out the other thresholds in applying these estimates.

* For LM173i the averaging width $h=\lfloor J^{1/20}\rfloor$ still works. For example $\epsilon^2 J^{3/2} h^2$ and $\epsilon^2 J h^2$ vanish. Its final outer-path estimate needs $\epsilon^2 J^{2-1/20}=O(1)$ and the higher derivatives need $\epsilon^2 J^{3/2}=O(1)$. The insertion error $C(\epsilon J^{3/4}+\epsilon K^2)$ tends to zero. This uses only $\epsilon\le C J^{-150/151}$ in either range.
* PE uses JM and LM at full height, a fixed dyadic fraction and $r=\min(k,J)$ as applicable. Its score Cauchy, disjoint-support and spectral extrapolation steps have no other power loss. The same is true for the two substitutions in DM and the observation cost in NL with FH (1). In particular at $n=4d=2B$, $k=d$, the endpoint has lower $c\beta J^{-4}\exp(-CB/J)$, and either integrated noise cost in NL (1) has lower $c J^{-3}\min(1,\beta T/J)\exp(-CB/J)$. Choose $J$ the dyadic floor of $L_f$ and then take the late-period limit at fixed $\beta$ to get (2), since fixed factors and a division by $aB$ do not change the exponential. PE (7) and NL's last paragraph give the subcubic assertion. JT uses just the single-reading increments and transfer. For simultaneous limits with $m=o(L_f)$ each fixed $R$ eventually has $J_R\le L_f$, so the distant-test proof of PH applies including its rational time version.
* For the volume-first result the sharper powers require a small adjustment to [AV174i](planar174i.md) and SP. Here $\epsilon\le C J^{-150/151}$. At the end of AV the largest new exponent after extracting $\epsilon$ is $51/100+5/6-150/151<7/20$. The coefficient in this term can depend on $C_*$, but there is strict slack. The exponent $7/20$ therefore suffices, also at every fixed moment by SP §1. In SP (5) the two relative errors after factoring out $\sqrt{h/J}$ are $O(\epsilon(J^{0.85}+J^{0.75}))=O(J^{-0.14})$. In SP (6) replace $J^{-139/1000}$ by $J^{-13/100}$, since $0.86-150/151<-0.13$. This proves SP (2) with the same final exponents. Likewise the errors in BD (2) remain $o(1/J)$.
* At fixed $R$ in (3) take $C_*$ large enough for $J_R\le C_* L_v$. Constants depending on $C_*$ in the vanished errors disappear before increasing $R$. The leading inner-word cost, mask energy, response and support separation are unchanged and uniform in $R$. Thus PH §§2–3 and BD apply without shrinking the mass in the bands as $R$ increases.

No passage from a finite-period estimate using PA to a uniform periodic estimate has been made. The larger obstruction in (3) uses the specified order of limits. Neither range reaches an arbitrary physical calibration or proves the positive rate.

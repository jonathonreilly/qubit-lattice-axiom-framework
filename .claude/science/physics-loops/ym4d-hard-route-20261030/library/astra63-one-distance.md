*Row 2749, gpt-6.3-astra max, ended 30 December 2026, 04:31 UTC, after twelve sessions. Extract: the summary, sections 47, 52 to 55 and 130 to 136; the whole file is 2749-full.md.gz. Written by the author, NOT CHECKED by another model, the Lean drafts were not run.*

**Expert prompt, imagined for Jürg Fröhlich**

> Use reflection positivity to identify exactly which exterior fluctuations a normalized physical state can select. Compute that selection cost for the Wilson measure. A worst pin loses its probability, an ordinary moment loses the state's bias, and a new threshold alone leaves the dynamics untouched. Exploit the freedom to move the sides, keep the heat times fixed, and prove the strongest estimate that survives the continuum and phase limits.

# One physical spacing • job 2749

## Current summary

**ARGUED.** Keep the Jaffe–Witten goal. For defining \(SU(2)\) I would ask which part of an actual Wilson observation can still affect the two-slice shear after a normalized state selects the exterior. The ordinary probability of a pin alone misses this selection. No owner action, payment or account is needed.

**FAILED for the gap.** No estimate here puts the physical return below the vacuum threshold at the crossover. The finite-p implication for the full heat operator in §47.3, (231)–(232), retains a shell cost and a two-slot cost. Its \(c_*>1/2600\) is different from the constant of [2745 §3](drafts/push/2745.md#L165). New work is §§130–136. The following are written proofs relative to §130.1's November step estimates and the paper inputs on one slowed calendar (§18.2, §§29–32). They are **not kernel-checked**. The native identification, cap (142) and nonzero reference return are explicit extra inputs where used.

**PROVED on those inputs, directly in the pinned experiment (44).** Use one real equivariant native shear F, off-diagonal or a diagonal difference, at the center of the cube. Let D be a fixed lattice box containing its stencil, \(n\) the inverse spacing. Choose a reflected reference copy \(F'\) at a separate fixed physical distance with \(|E FF'|\) bounded away from zero. For *every* cap-one reading q of D of the same signed lattice symmetry,
\[
 \sup_\eta\mathfrak r_\eta
       \left(q-\frac{E[qF']}{E[FF']} F\right)\le n^{-4-3/8+o(1)} .
\]
Here the two cuts are at their original times. Both preparations may depend on the pin and the mesh. The ratio uses only the ordinary torus. In particular one threshold of F selected by the reference pair suffices for the entire leading response. Use \(q_s={\bf1}_{F>s}-{\bf1}_{F<-s}\), with a fair sign on zero if a binary output is wanted. After division by its measured ratio the operator error is \(n^{-3/8+o(1)}\), (636).

**PROVED, local exceptional sets.** Even adversarial changes \(FW\), \(|W|\le1\), with the same shear symmetry and confined to D, cost less than every fixed inverse power of the bare coupling in (44) if supported on an ordinary event of probability at most \(\exp(-C_D H^2)\), \(H=\exp((\log\log b_N)^2)\), \(b_N\asymp\log n\). This includes every polynomially small probability in n. The large-plaquette part above the calendar threshold satisfies this estimate directly, (637). The proof cancels the terminal normalization on a one-dimensional symmetry space. D is microscopic. This does not discard a rare event selected on the macroscopic exterior.

**PROVED, strength and limits of the calculation.** The change in the full raw density of a patch of radius up to \((\log n)^{1/5}\) under an arbitrary fixed-physical-distance wall is at most \(n^{-4+o(1)}\). At leading order at most 21 calibrated fields suffice, (614). For two such patches the joint-density deviation from independence is \(n^{-8+o(1)}\) in the sharp exponent sense on a nonzero return, (618)–(620). The proof integrates the bare Wilson links, represents all flagged products hitting the patch by one insertion, and subtracts the calibrated columns at each step. The power four per patch is exactly spent on the physical normalization.

**PROVED, growing observations.** With physically separated bounded target, even the best normalized sum of local polynomials of degree \(o(\log n/\log\log n)\) per link in all fixed-radius boxes of a bounded physical volume has correlation at most \(n^{-2+o(1)}\), (621). For the noisy force measurements (547), (551), the complete list can recover the ordinary signal on the assumptions of (527), (535), (555). With orthonormal rows and columns \(a_i\) of A, an arbitrary decoder of \(AT\) sees squared prediction at most \(2B^2n^{o(1)}(\sum_i |a_i|^4)^{1/2}\) for a target of cap B off the private links. This vanishes even at \(n^{3/2-\delta}\) evenly spread sums on one logarithmic-width shell or \(n^{2-\delta}\) in the full collar. See §§133–134 for precise conditions, two exact variants and the unrestricted cubic bound.

**First unproved step.** Bound the leading shear coefficient transmitted by the joint nonlinear reading of a whole macroscopic region at one physical spacing. The single-patch calculation preserves that coefficient. The first missing term in the polynomial approach has two pairs of scores at intermediate separation (§134). A point estimate would still have to pay the weighted vacuum test or the full heat-operator test.

## Working conventions and checkpoint

Written proofs are marked PROVED with their inputs. CITED does not certify the construction or replay Lean. Source revisions (SHA-256, job copy, 2026-12-29) are

| File | Digest |
| --- | --- |
| drafts/push/2745.md | 0f5087b3b914e7876e1e474a9704b37fd3197c920bbc40c272624911d2e5ca46 |
| record/library/opus56-free-e.md | dbc70df144846f4842d5eaaa2a26f14e11adfb636a313734e83794407c83d72d |
| record/ym4d-method-transfer-astra63/transfer.md | ea9143383f505a1f74821c1b6e811bfa6132429757731ced0a0d015dfcff0bdd |

[Local source digests](work/inputs.sha256) include the cited release files, the common-calendar sources and the rotation bridge. The earlier certificate has an [integer check log](work/verify_certificate.log) and [merge transcript](work/angles.log). [Angular.lean](work/Angular.lean), [ChosenCalendar.lean](work/ChosenCalendar.lean) and [Orientation.lean](work/Orientation.lean) are all **unrun**. The latter two are extraction and finite algebra drafts. They do not formalize the analytic arguments. No numerical data are evidence of the infrared bound.

Source revisions are in the digest file above. [Marked.lean](work/Marked.lean) covers finite identities in §§29–33. [Ordinary.lean](work/Ordinary.lean) covers the finite score split, the scalar improvement in (171), the radius sum, the arithmetic margin in (174) and (180). Both are **unrun** drafts. They do not establish the analytic or Wilson inputs. The full §8.5 behind the 2691 excerpt was unavailable, see §33.3. I consulted the local cards [conditional cut](_math-tools/tools/conditional-cut.md), [slab switch](_math-tools/tools/slab-switch-product.md) and [retained slab](_math-tools/tools/retained-slab-trace.md). I have not assumed estimates from them for the overlapping cube.

The failed routes include a single-preparation bound on an overlapping pin, removal of every remote component at volume-independent cost, and inference of a small response from report size. In §35 the forward half of F.2 keeps the tower. I did **not** obtain the reverse inequality on that enlarged history. In particular I could not justify multiplying cross-ratio estimates for interlaced surfaces conditionally on the entire record, or improve (169) to a power that way. The finite example in §38 is a check on which norm is actually being bounded.

[Skew.lean](work/Skew.lean) is an **unrun** finite algebra draft for the disk, matrix weight, product trace, and orbit and odds bounds. It does not formalize the spectral or field analysis. The three further local cards [skew insertions](_math-tools/tools/skew-insertion.md), [odd edges](_math-tools/tools/odd-edge-lift.md) and [signed reflection](_math-tools/tools/sorting-folds.md) are included in the source digests. They motivated the use of odd marks. No bound on a one-link generator was imported.

**Earlier work through §60.** Added §§47–60, [Column.lean](work/Column.lean) for (225)–(226), the restart induction and pair algebra, [Wall.lean](work/Wall.lean) for finite algebra in §§49–55, [Side.lean](work/Side.lean) for scalar steps in §§56–58, [Buffer.lean](work/Buffer.lean) for the sum in (299) and the spectral arithmetic in (306), and additional source revisions to [inputs.sha256](work/inputs.sha256). Lean is unavailable, so the drafts are **unrun**. They cover neither spatial conditioning in Hilbert space nor continuum limits. [2752 §§35–38](drafts/push/2752.md#L129) supplied the patch question and the reflection argument used in (290). The complete local copy of its cited earlier sections was not at the indicated library location. I used the visible geometry and proved the estimates needed here directly. The local erasure and projection cards were prompts for investigating the problem. No claim from their external papers is an input. I left the library and the historical record unchanged.

**Earlier work through §67.** Incoming attack SHA-256 44a3566334768fc31aaac49ad552895a0fb93e1179b3d86248d5c1f69b05f189. This continues the earlier Fröhlich-style prompt on rare boundary events and transfer. The additional source digests are in the same [list](work/inputs.sha256). I consulted the [midpoint](_math-tools/tools/midpoint-tilt.md), [conditional copies](_math-tools/tools/shifted-copy-gram.md), [separator overlap](_math-tools/tools/separator-overlap.md) and [prefix](_math-tools/tools/prefix-hellinger.md) cards as leads. No assertion from their external sources is needed. I used the local [skew insertion](_math-tools/tools/skew-insertion.md) direction via §44's own estimate, and [2615 §4.1 and S0](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L449) for (328). [FixedCuts.lean](work/FixedCuts.lean) is **unrun**, finite scalar and table algebra only. No formal check of the transfer examples, the Wilson inputs, the analytic bounds or the release was made.

**Earlier work through §78.** Incoming attack SHA-256 bcd55549ad49319ac58177063d3da1809a1abe6584e1550c034ae0ba398c098e. This continuation added §§68–78, [Grid.lean](work/Grid.lean) and entries to [inputs.sha256](work/inputs.sha256). I used the local [block prediction](_math-tools/tools/block-prediction.md), [amplitude patches](_math-tools/tools/amplitude-patches.md), [projected seam](_math-tools/tools/projected-seam.md), [padded energy](_math-tools/tools/padded-energy.md), [moving strip](_math-tools/tools/moving-strip.md), [skew area](_math-tools/tools/skew-area.md) and [spectral erasure](_math-tools/tools/spectral-erasure.md) directions as leads. No claim from an external paper behind a card is an input. [2754 §33](drafts/push/2754.md#L337) records the diagonal obstruction. I did not identify its alternative state with this trajectory or use all-mirror positivity from 2753. Grid.lean is **unrun**. It covers scalar steps, including the fourth-order recurrence and the nonfixed opposite diagonal. No Lean kernel, release verification or independent check of the matching was run. No numerical estimate supplies a proof step.

**Earlier work through §89.** Incoming attack SHA-256 f3c12dc14190877dd0c1866ae5ba157709555e20e4869442115be51bc06d68f2. This continuation added §§79–89, [Moments.lean](work/Moments.lean) and the [three lines card](_math-tools/tools/three-line-moment.md) to the digest list. The previous index digest for [the ledger](drafts/push/README.md) was 820f835feddeb12212a5fbcc39956f30c38278c6277b650b4d60a4ca6d194ecc. The current digest is in the list, and item 81 still reports the cited comparison. The other 100 earlier digests matched. No release check, Lean run or independent verification of the construction was performed. The Lean draft is **unrun**, scalar algebra only. The applicable analytic conditions are stated with each proof.

**Earlier work through §114.** Incoming attack SHA-256 a8cb761e62c1dfd7c2bf6d0a92d05997d4ff51394da8621580a1132825349c09. Added §§90–114, [Transport.lean](work/Transport.lean), [Wall.lean](work/Wall.lean) and reference revisions in [inputs.sha256](work/inputs.sha256). The previous digest of the evolving findings index was c858a458f83f7382b713aba6ae291a2ef849d4f436170674af6a41c689a30e06. I used the local [renewal](_math-tools/tools/renewal-ramp.md), [spin](_math-tools/tools/spin-memory.md) and [line](_math-tools/tools/line-holonomy.md) cards as leads and give the arguments used here. I read the kernel definitions in the two release files in §98 as text. No release verification or independent check of §32.5, the matching or VT was run. Lean is unavailable. Transport.lean is an **unrun** draft of finite algebra, including the binary mask, the squared prices and orientation identities. Wall.lean is an **unrun** draft for scalar steps in §§111–113. Neither formalizes the field, spectral, integration or probabilistic arguments. No simulation or floating-point evidence was used.

**Earlier work through §129.** Incoming attack SHA-256 5a449be00cce1264a3d36c3386de85ee9bbd51c98c8697c7761f296a5a8f5380. This continuation added §§115–129, [Force.lean](work/Force.lean) and source entries in [inputs.sha256](work/inputs.sha256). Force.lean is an **unrun** draft for scalar steps including (549), (554), (559), (562), (567) and (573). It does not prove the analytic, local-limit or gauge arguments. No Lean run, simulation or independent verification of earlier inputs. The finite estimates use (454), (496), the sphere representation of the defining Wilson law and the one-face moment via §§4.2, 5.2, 24.1. For the returning applications (142) and (535) are hypotheses. I used [2759 §§3.1–3.3](drafts/push/2759.md#L83) for the local frame and reflection ideas, [2746 §27](drafts/push/2746.md#L676) for the ordered-response question, and the [invariant localization](_math-tools/tools/invariant-localization.md), [noisy conditioning](_math-tools/tools/noisy-conditioning.md), [stopping](_math-tools/tools/stopped-square-tilt.md) and [covariance](_math-tools/tools/stopped-covariance.md) cards as leads. Other source-list additions record context consulted, not a full reading of the index or of other jobs. No theorem from an external article behind a card was assumed. The evolving index and the two source digests for 2745 and VT matched the entries used. I did not work on the two-surface split.

**Current checkpoint.** Incoming attack SHA-256 c53cb398ca3cc9d216a883d31084ebbc0ce4f7459e8f8fae95b529262d44590e. The two displayed digests for 2745 and VT still match. Added §§130–136, [LocalResponse.lean](work/LocalResponse.lean) and 25 new source digests to [inputs.sha256](work/inputs.sha256). The Lean file is an **unrun** draft for the removal of all coordinates on the same history in (616), the price iteration and finite identities including (619), (631), (635)–(636) and (639)–(640). For the removal step see also Extra/SOURCE_HISTORIES/Replay.lean, Heard.currents, and Beside.lean, presentation and plus, used also in Counter.lean, originate. No Lean run, release replay, numerical experiment or independent verification of the inherited estimates. Single-mark multiplication across two different supports has no justified push identity. Next decision is whether to carry two separated marks down to their meeting scale in the fourth-degree calculation of §134. The other open obligation is the magnitude of the leading pinned response at physical b, including the ordinary costs of (231). No two-surface split was attempted.

## 47. A power of the ordinary pin probability at the original heat times

**PROVED, finite Wilson estimate.** I get a stronger answer for the preparations that propagate a long signed column. A bad part of a pin distribution now costs its **first** moment, with a fixed coefficient. Both projected conditional squares are allowed to read the pin, at its prescribed radius. There is no claim of this type for arbitrary unit balls. The useful change is to estimate a conditional second norm starting **two slots back**, then restart the same estimate at each new slot. This gives a sup bound on just the two functions needed in the second norm calculation. Charging the bare supremum on the entire remaining column would give a loss growing with the power.

Here are the quantities, all on one ordinary Wilson torus. Use the sites, cube, rounding and both lifts in (44), put the \(b^4\) into each mark \(F_j\), and use \(R=R_0\). One can equally take arbitrary bounded interior marks, with the corresponding \(R\). The finite argument only needs a finite bound at each mesh. One may fix a polarization and include only that mark and its conjugate reflection, taking alternating products. In that case just two consecutive ordered pairs have to be considered. All pins and conditional expectations below refer to the **blank** law.

* Let \(C=\exp K\) for the shell from the pin of radius \(3l/2\) to radius \(2l\), in mesh units. This bounds the density of the pin given anything on or outside the second wall, relative to the **original** marginal, by (75). Smaller valid density bounds work. With \(d\ge0\), write \(S(d)=C E_{\rm W}(R-d)_+\). We can reduce \(S(d)\) to the supremum of the conditional mean of \((R-d)_+\) at the second wall. The same conventions apply to moments.
* Let \(B\) bound the magnitude of the signed prediction of any one mark on an inner wall at radius \(r<b/2\), with fixed positive clearance from the cuts and enclosing the stencil. Integrating the interior gives both \(R\le B\) and the bound \(B\) on the one-step operator on bounded functions. It also gives the second norm bound \(B\) in any bridge with both endpoints outside this interior. For a uniform \(B\) for the native family I use precisely (142) on its hypotheses. For bounded replacements the ordinary sup bound works without that result.
* Let \(D\) bound the following **two-slot** experiment. Fix the whole spatial slice at the left cut \(x\) and another whole slice \(S\) far beyond the right cut. With \(z\) the right cut two slots later, take
\[
 \left(E\left[\left|E[F_jF_{j+1}\mid x,z,S]\right|^2
                                              \mid x,S\right]\right)^{1/2}
       \le D.                                                       \tag{220}
\]
Use a common bound over these endpoints and over the pairs used. Always \(D=B^2\) is admissible, by integrating the two disjoint inner cubes, including when \(z\) is fixed. A smaller value using signed ordinary integrals is given in §48. The extra slice is only a bridge endpoint. No supremum over the right cut occurs in (220).

**Claim.** If \(\rho>0\) and \(0\le d\le\rho\) satisfy
\[
                  d+\frac{D^2}{\rho^4} S(d)\le\rho,                \tag{221}
\]
then any column of \(m\) such marks, between bounded end words \(U,V\), satisfies
\[
 \boxed{\displaystyle
  |E_{\rm W}\, U F_1\cdots F_m V|
     \le K\|U\|_\infty\|V\|_\infty\,\rho^m,\qquad
                 K=\max(1,B/\rho,(B/\rho)^2).}                    \tag{222}
\]
Here take \(0<D\le B^2\). The prefactor can be reduced to \(\max(1,B/\rho,D/\rho^2)\).
In fact for any \(D\) one has rate \(\sqrt D\) just by grouping adjacent pairs and using (220) with Schwarz. If \(D=0\), two adjacent marks give zero against any bounded continuation. The column and its end words fit in a proper arc with the remote seam outside and room for the shells at the two ends. For instance take their extent less than a half period, the seam in the middle of the remaining arc and more than \(6l\) of spare length on each side. The end words need only be on the correct sides of the column cuts. They need not miss the end pins. All applications take a fixed finite number of letters before either limit. No integer divisor of the period is needed.

### 47.1. Starting the second norm earlier

**Proof.** Scale the two end bounds to one. Index full spatial cuts \(x_j\) by the slot starting there. The center of \(F_j\) is half a slot past \(x_j\). Thus \(x_{m+1}\) is the final cut. Keep a common remote plane \(S\) in the complement as in §12.2. In the direction of the column put
\[
 u_{m+1}(x_{m+1},S)=E[V\mid x_{m+1},S],\qquad
 u_j(x_j,S)=E[F_j u_{j+1}(x_{j+1},S)\mid x_j,S].
\]
The variables in \(V\) are on the arc from the final cut to \(S\), those in \(U\) on the arc from \(S\) to the first cut. The local Markov property gives these formulae for the actual continuation, so it suffices to bound \(a_1=\|u_1\|_\infty\). In addition to \(a_j=\|u_j\|_\infty\) use
\[
 L_j=\sup_{w,S}
       \left(E[|u_j(x_j,S)|^2\mid x_{j-2}=w,S]\right)^{1/2},
                            \quad 1\le j\le m+1.                  \tag{223}
\]
These are essential suprema, with ordinary conditional kernels. Extend the indexing of blank cuts two steps back. If this intersects an end word, that word has already been bounded or is treated at the end. It is **not** in the conditioning measure.

The first estimate is
\[
                  a_j\le D L_{j+2}\quad(j\le m-1).                \tag{224}
\]
Indeed condition the first two marks of this continuation on \(x_j,z=x_{j+2},S\), then use Schwarz with the function \(u_{j+2}(z,S)\), in the very law of (220). The second factor is bounded by (223) with \(w=x_j\). In particular the sup norm is recovered without any pointwise estimate on a two-cut transition density. Also \(a_m\le B\), \(L_m\le B\), \(a_{m+1},L_{m+1}\le1\).

For the second estimate fix \(x_{j-2}=w,S\) and denote expectation given these by \(E_0\). By the separation at \(x_j,S\),
\[
               E_0 |u_j|^2=E_0[\overline{u_j}F_j u_{j+1}].
\]
The distance of \(w\) from this center is \(5l/2\), strictly more than \(2l\). Hence in this bridge the conditional law inside the **unchanged** \(3l\) cube given its exterior is precisely (44). Freeze the exterior and write \(c_-,c_+\) for the separate conditional second norms of \(u_j,u_{j+1}\). The parameters in the full cuts outside the cube are frozen as well. Then
\[
 \begin{split}
 E_0 |u_j|^2
   &\le E_0[R c_-c_+]\\
   &\le d\,(E_0|u_j|^2)^{1/2}(E_0|u_{j+1}|^2)^{1/2}
                     +a_j a_{j+1} S(d).
 \end{split}                                                       \tag{225}
\]
The excess uses \(c_-\le a_j,\ c_+\le a_{j+1}\) and the direct comparison from the two exterior planes. In the first term condition additionally on \(x_{j-1}\) to bound the second factor by \(L_{j+1}\). Indeed the remaining arc from \(x_{j-1}\) to \(S\) forgets \(w\). Consequently
\[
             L_j^2\le d L_j L_{j+1}+S(d)a_j a_{j+1}.              \tag{226}
\]
We have never conditioned two draws separately on any hidden interior list. In particular one cannot obtain (225) for a general unit preparation by pushing its projected square through the earlier marks. The uniform estimate in (224) **precedes** use of the event.

For \(n_j=m+1-j\) prove simultaneously \(L_j\le H\rho^{n_j}\) and \(a_j\le H D\rho^{n_j-2}\), taking
\(H=\max(1,\rho^2/D,B\rho/D)\).
The terminal bounds at \(m+1\) start this induction. At \(j=m\) use \(a_m\le B\) for the sup bound and at every earlier step use (224). At **all** steps including \(m\), if \(y=L_j/(H\rho^{n_j})\), (226) gives
\[
                    y^2\le (d/\rho)y+S(d)D^2/\rho^5 .
\]
The coefficients are nonnegative and sum to at most one by (221). Hence \(y\le1\), since \(y>1\) would give \(y^2\le y\). This proves (222) with \(HD/\rho^2=\max(D/\rho^2,1,B/\rho)\).


### 47.2. Ordinary moments and the actual amount of concentration

**PROVED.** Put \(0<\rho\le\sqrt D\) and \(W_\rho=CD^2/\rho^4\). Equation (221) holds for some \(d\) if
\[
  \inf_{d\ge0}\{d+W_\rho E(R-d)_+\}\le\rho .
                                                                    \tag{227}
\]
The infimum is attained by continuity, and a successful \(d\) is automatically at most \(\rho\). This is the mean of the largest mass \(1/W_\rho\) in the ordinary pin distribution, with fractional use of an atom at the cutoff. Indeed for any density bounded by \(W_\rho\) the integral of \(R\) is bounded by the braces. A density \(W_\rho\) above that quantile, zero below, and the appropriate fraction on equality attains it.

At a single step there is a literal density estimate. In (225), divide the two conditional norms by \(H\rho^{n_j}\) and \(H\rho^{n_j-1}\), respectively. Their product integrated on **any** pin event \(E\), in the bridge used for that step, is at most
\[
                \min\{1, W_\rho P_{\rm W}(E)\}.                    \tag{228}
\]
This follows from the two bounds just proved, first by Schwarz and then by the sup bounds and (75). It holds even if the products have large cancellations. If their two unconditioned bridge norms are each at least \(\zeta>0\) times the corresponding budgets, normalization to actual unit second norms costs at most \(\zeta^{-2}\). Thus the original fixed-radius separate-norm question has a positive answer for these **propagated** preparations at nonvanishing relative size. Equation (228) bounds the projection to the pin. It is not a bound on the density on the entire unbounded exterior. Nor does it settle §37's question for arbitrary preparations unrelated to the column.

For every real \(p\ge1\), the following is sufficient for (222), using the shortened prefactor above, or the trivial pair bound if \(\rho>\sqrt D\):
\[
              \boxed{\quad C D^2 E R^p\le \rho^{p+4}.\quad}        \tag{229}
\]
This follows by Hölder in (227). Equivalently, for \(p>1\) use \(d=(1-1/p)\rho\) and \((x-d)_+\le x^p/(p\rho^{p-1})\) by the tangent inequality at \(\rho\). For \(p=1\) take \(d=0\). These choices work also with the conditional moments at radius \(2l\) in place of \(C E R^p\). At \(D=B^2\) the fourth power is the cost of a total of four additional marks **once in the moment inequality**, not four per ordinary slot in the physical normalization.

There is a second proof of the power in (229). In (225) take Schwarz with \(c_-\) first. For \(p\ge2\), applying Hölder to \(R^2 c_+^2\) gives
\[
      L_j\le (C E R^p)^{1/p} L_{j+1}^{1-2/p}a_{j+1}^{2/p}.
\]
The endpoints at \(p=2\) use just the sup norm. Inserting (224) gives the same power \(p+4\) in the induction. This method alone misses the linear pin estimate \(p=1\) and the upper quantile in (227).

**Scope and power of the result.** At a fixed \(d,\rho\) with \(0<d<\rho\le B\), any events on which \(R>d\) of total probability at most
\[
                \frac{(\rho-d)\rho^4}{C B^4(B-d)}
                                                                    \tag{230}
\]
are affordable. This comes from (221) and \(D=B^2\), with no shared-list estimates from Appendix F. At a fixed relative cost this is a power of \(1/B\). It concerns the growth of the actual signed Wilson column, not a bound on the whole one-step bridge norm. A particularly large bridge norm can occur once without sustaining repeated growth. This is why the proof can avoid the loss in (169).

### 47.3. Return to the heat operator

**PROVED on the stated inputs.** Assume \(B\) is uniformly finite on the returning diagonal, as in (142), and the matching and transfer hypotheses of §1. Let \(h_{\max}(b)=\sup_i h_i(b)\). For example
\[
       \boxed{\displaystyle h_{\max}(b)^{p+4}
                      \le \liminf_P\liminf_n C D^2 E R^p .}        \tag{231}
\]
For a single \(X\) use the left side restricted to that label, its reflected partner in the powers and just those costs on the right. Also \(h_{\max}(b)\le\rho\) if the ordered lower limit of \(d+D^2 S(d)/\rho^4\) is at most \(\rho\), for some fixed \(d\in[0,\rho]\). In either statement all prelimit factors on the right are taken **together**. As usual if an upper bound holds for all polarizations (even with different diagonals), one can take the supremum afterwards.

Here are the limiting steps. For a finite right side in (231) fix a strictly larger positive candidate for its \((p+4)\)-th root. Choose a returning diagonal on which (229) holds with that candidate. For the excess test enlarge \(\rho\) by an arbitrarily small positive amount. On that diagonal (222) holds with prefactor bounded independently of \(m\). Only sufficiently large periods at each fixed \(m\) are needed. For each bounded end approximation from (61) on the two sides, the reflected moments of order \(2q\) of the alternating letter have bound \(K\|U\|_\infty\|V\|_\infty\rho^{2q}\) there. Take the field limits first, extracting the bounded end readings at all fixed orders as in §17.2. Iterating \(s_j^2\le s_0 s_{2j}\) eliminates the prefactor and gives \(s_1\le\rho^2 s_0\), also for \(s_0=0\). In this last inequality the ends can be approximated by native words with (61)–(63), since only zero or two central marks remain. Apply the inequality repeatedly on native words, now using the separated returns. A strictly larger norm in a phase would give a positive integrated spectral weight above a strictly larger threshold on one such word, by continuity and full support as in §12.3. This contradicts the resulting powers. Lower the strict candidate. This proof uses no convergence of finite conditional measures to conditional measures of a continuum phase. With bounded replacements in the central slots, one must also pay the operator error in (65) before raising to the power on the left.

In particular at the original \(c_*\) of §1, take any uniform bounds \(C_0\ge1,\ B_0>0\) for \(C,B\), respectively. For
\[
           p\ge\max\!\left(1,\,
        \frac{\log(C_0(B_0/c_*)^4)}{\log(403/400)}-4\right)         \tag{232}
\]
a lower limit \(\|R\|_p\le c_*\) implies \(h_{\max}\le(403/400)c_*\) by (231). This gives (173) and the interval there by (174). If \(B_0=0\) all the marks return zero in these words. The only special Wilson estimates needed for uniformity here are the fixed shell comparison at the target coupling and the signed cap, both on §18.2's choice of run. For (232) with \(b\ge1\), \(\log C_0=O_\epsilon((1+b)^{3+\epsilon})\) by S1(b) with a fixed enlargement as in (182), and \(B_0\) can be taken proportional to \(b^4\) as in §39.2. These are existence estimates. No number for \(C_0\) or \(B_0\) follows from this calculation.

**FAILED shortcut.** Without the two earlier blank steps in the definition of \(L_j\), the conditional probability of an exceptional pin could be one even for an event of arbitrarily small ordinary probability. A single earlier step puts the starting plane right on the cap. Conversely, padding every physical operator with two blank steps would change the quantity being bounded. In (223) the two steps belong to the probability defining a norm. The next step reuses one of them. There is no blank in the product in (222).


## 52. A strict loss for actual Wilson patches, also at full sampling along the momentum axis

**PROVED.** There is a favorable nonconstant transverse mode in (245) for which the variance ratio left open in [2752 (139)](drafts/push/2752.md#L287) is **at most one**, at every coupling. The proof does not require that a patch function be a low-degree function of links. In particular it applies when the patch data are entirely uncompressed. For two nonzero transverse frequencies away from the alternating mode there is a version with explicit losses.

Use a periodic rectangular spatial grid of identical patches at time zero. In direction \(j\) the pitch is \(q\delta\) as in §49. In the two remaining spatial directions \(a,b'\) let the pitches be \(l_a,l_{b'}\), with integer numbers \(n_a,n_{b'}\ge2\) of periods. Put the origin at a patch center. Use symmetric patch shapes, with disjoint comparison boxes also after filling the \(q\) offsets in (240). Take a real momentum \(0j\) row summed over the *filled* grid with coefficient
\[
                         (-1)^{i_a+i_{b'}}                         \tag{251}
\]
and any common normalization. The two transverse counts are even. This has longitudinal momentum zero on the sampling grid. Neither transverse frequency vanishes. One may use any combination of such rows at allowed heights. The optimal additive prediction \(H\) of \(Y\) using just the original patches satisfies
\[
 \boxed{\displaystyle
           \|H\|_2^2\le q^{-1}\min\{\Gamma_0,(1-\epsilon)\Gamma_s\}.}
                                                                    \tag{252}
\]
In particular for \(q=1\) a signal with \(\Gamma_s-\Gamma_0\le\epsilon\Gamma_0/2\) loses at least \(\epsilon/2\) of its squared norm on this projection. Arbitrary correlations among patch inputs are included in both squared norms. The bound is quantitative in the **blank** comparison constant and independent of the number of patches. If the physical pitch is enlarged one can keep fixed patch sizes and a fixed \(s\) to keep \(\epsilon\) fixed. The fraction of wall covered then changes. Enlarging the observed patches proportionally need not preserve that \(\epsilon\).

### 52.1. Variance on the actual joint law

**Proof.** Translation averaging with the signs of (251), followed by reflection projection in each spatial coordinate, gives approximants to \(H\) of the form
\[
             H'=\sum_{\mathbf i}(-1)^{i_a+i_{b'}}\tau_{\mathbf i}h
\]
on the original grid. Here \(\tau_{\mathbf i}\) translates to the indicated patch, and \(h\) is one function on the origin patch, odd in \(j\) and even in both transverse directions. Indeed these are the symmetries of \(Y\) and hence of its orthogonal projection. The signs are unchanged under index negation. The finite averaging operators leave that projection fixed. One can also work directly with the closed sum: on centered patch functions the lower bound in (244) and conditional independence give
\[
      E\operatorname{Var}\left(\sum_i h_i(U_i)\mid W\right)
                           \ge\epsilon\sum_i E|h_i|^2.             \tag{253}
\]
Minimize the squared displacement over constants at each coordinate to see this. It makes the map summing the centered patch functions bounded below, so its image is closed for each finite grid. The functions in the displayed approximation are centered by oddness.

I claim that on the ordinary Wilson law
\[
                      E|H'|^2\le L E|h|^2                         \tag{254}
\]
where \(L\) is the number of patches in this grid. First sum along \(j\), using (241). For a transverse axis use the following scalar observation. Take a function \(G\) even under reflection about its layer center, supported strictly within a layer of pitch \(l\). The sum in previous axes is allowed for \(G\). The correlations
\(c_i=E[\bar G\,\tau^{il}G]\), \(1\le i\le n-1\), are real, nonnegative, symmetric under \(i\mapsto n-i\) and nonincreasing up to \(n/2\). To verify this, enclose the support in a symmetric slab of even width \(w\le l\), using site cuts, with strict interior support. Insert the real and imaginary parts separately in the transfer of §4.2. Their decorated kernels are real symmetric, so the decorated matrix \(A\) is complex symmetric in a real orthonormal eigenbasis of the blank one-step operator. Then, up to the same positive partition function,
\[
            c_i=\sum_{\alpha,\beta}|A_{\alpha\beta}|^2
                  \lambda_\alpha^{il-w}\lambda_\beta^{(n-i)l-w}.
\]
Here \(\lambda\ge0\), and one uses \(0^0=1\). Pair the two orders of the indices. Each pair has, up to a nonnegative prefactor, shape \(x^{i-1}+x^{n-i-1}\) with \(0\le x\le1\). If both eigenvalues vanish, only the case \(n=2,\ w=l\) can contribute and the monotonicity assertion is empty. This proves the properties. Bounded approximation covers square integrable layer readings. Centered layers of fixed physical width with strict clearance admit such site cuts eventually.

It follows that \(\sum_{i=1}^{n-1}(-1)^i c_i\le0\) for even \(n\). Pair early odd terms with the next even ones up to the midpoint and reflect, counting the middle only once. The squared norm of the alternating sum is therefore at most \(n E|G|^2\). Apply this successively in the two transverse directions. Reflections in the remaining axes preserve the required parity throughout. This proves (254). It is an upper bound on a variance, not diagonal dominance of the full covariance matrix for arbitrary spatial weights.

Finally apply (245) to \(\widetilde H=\sum_{i=0}^{q-1}\tau^{i\delta}H'\) using the **filled** grid for \(W\). Its norm squared is at most \(q\|H'\|_2^2\) by (241), and (253) subtracts at least \(\epsilon q L E|h|^2\ge\epsilon q\|H'\|_2^2\) from it. Since \(\langle Y,\widetilde H\rangle=q\langle Y,H'\rangle\), pass to the projection and divide, using also (240). This proves (252).

### 52.2. Other nonzero transverse frequencies

**PROVED.** Let \(\theta_a,\theta_{b'}\) be nonzero grid frequencies modulo \(2\pi\), with \(e^{in_k\theta_k}=1\). A complex exponential modulation in place of (251) gives (252) with \(\epsilon\) in that formula replaced by
\[
            \frac{\epsilon}{C(\theta_a)C(\theta_{b'})},\qquad
 C(\theta)=
 \begin{cases}
    1 & \theta=\pi\bmod 2\pi,\\
    3 & \cos\theta\le0,\quad \theta\ne\pi\bmod 2\pi,\\
    3+1/|\sin\theta| & \cos\theta>0 .
 \end{cases}                                                       \tag{255}
\]
For cosine or sine take the corresponding real parts via the two orthogonal translation characters, when distinct. This requires a common transverse profile for the corresponding rows as above.

Indeed project onto the given spatial character and retain oddness in \(j\). In a transverse axis split the current reading orthogonally into even and odd layer parts; at \(\pi\) only the even part is needed by reflection symmetry of that target. For the odd part, the \(c_i\)'s are nonpositive by (241), and \(\sum_{i\ne0}|c_i|\le c_0\) by the squared norm at zero frequency. Its variance multiplier is at most two. For the even part use the paired shapes above. The Fourier coefficient of such a shape, normalized to value one at \(i=1\), off the diagonal, is
\[
 \sum_{i=1}^{n-1} e^{\mathrm i i\theta}
       \frac{x^{i-1}+x^{n-i-1}}{1+x^{n-2}}
 =\frac{2(\cos\theta-x+x^{n-1}(x\cos\theta-1))}
              {(1+x^{n-2})(1-2x\cos\theta+x^2)} .
\]
Here the first \(i\) in the exponential denotes the imaginary unit. This is the sum of two geometric series. The result is nonpositive for \(\cos\theta\le0\), otherwise at most \(1/|\sin\theta|\), since the positive numerator is bounded by \(2(\cos\theta-x)\) and the denominator below by \((\cos\theta-x)^2+\sin^2\theta\). Use \(c_1\le c_0\). The even variance multiplier is at most \(1\) or \(1+1/|\sin\theta|\). By triangle and Schwarz the even and odd bounds on squared norms add as multipliers on the initial squared norm. Iterate on the transverse axes. Thus (254) holds with the stated product cost, which proves (255) by the same conditional variance argument.

**Orders and limit.** At fixed physical positions the strict loss in (252) is uniform in cutoff and period on the stated S′ input. A complete periodic grid can grow with the torus, and no phase limit for such a reading has been used here. For a rectangular *finite* sum of translates of the same sensor with parities as in §52.1 and alternating transverse signs, (254) still holds if its extents fit within half the corresponding periods. In one transverse direction the off-diagonal sum is then \(2\sum_{i=1}^{m-1}(-1)^i(m-i)c_i\le0\) by the same monotonicity, with \(m\) the list length. Thus the proof of (252) applies to the correlation of this sensor with the finite-list target, using the additive error of (242) in the **unsquared** bound. In detail its right side becomes
\(\sqrt{(1-\epsilon)\Gamma_s/q}+q^{-1}\sum_{a<q}\|\tau^{a\delta}Y-Y\|_2\).
The end-strip estimate in §49.2 removes this error in the prescribed order. Without exact periodic symmetry this last assertion concerns the specified translated sums. It does not project an arbitrary finite-window additive optimizer onto a periodic character.

**FAILED as a bound on the full prediction.** The strict loss concerns the component in a sum of spaces. A function of two separated layers, antisymmetric in the two layer readings, already need not satisfy (241) against a translate whose layers interlace its own. And even a thin set of observations can transmit information in their joint dependence. Neither (246) nor (252) makes that remaining part of the Wilson signal small. An exponential iteration of (252) in time would require showing that the next prediction is again well represented in the tested space. This is not supplied by the Markov property of the full spatial slice.


## 53. Including all joint interactions of bounded spatial range

**PROVED for the actual Wilson law.** One need not stop at additive functions in (252). The following includes every nonlinear function of the patches in a window, summed over arbitrarily many overlapping windows with arbitrary coefficients. It also works when no fixed expansion of the optimizer was chosen in advance. The issue is to control cancellations among all the overlapping terms **in the actual marginal**, since their separate squared norms could be artificially large.

Use the full grid of (251), \(q=1\). For an integer \(k\ge0\) let \(\mathcal V_{k,d}\) be the closed span of functions of any \(d\) or fewer patch inputs of pairwise periodic grid distance at most \(k\) in the maximum norm. Include constants. Write
\[
 A=2k+1,\qquad M=A^3,\qquad 1\le d\le M,\qquad
 N_d=\sum_{l=0}^{d-1}\binom{M-1}{l}.
\]
The case \(d=M\) includes arbitrary joint functions on windows of side \(k+1\) in grid sites. All distances here count patch pitches. For the cleanest constant suppose the numbers of sites on the three periodic axes are multiples of the odd number \(A\). The two transverse counts are even as before. Then with
\[
       \lambda_{k,d}=\frac1{M d}
               \max\{\epsilon^M,\epsilon^d/N_d\}
\]
there is a strict loss
\[
 \boxed{\displaystyle
      \|\operatorname{proj}_{\mathcal V_{k,d}}Y\|_2^2
               \le (1-\lambda_{k,d})\Gamma_s .}                   \tag{256}
\]
The factor stays strictly below one for **every fixed window size** on the physical shell input. For fixed interaction order the price of increasing the diameter is only polynomial. The coefficient for \(k=0\) is \(\epsilon\). There is no dependence on the transverse area or on the number of independent variables within a single patch.

### 53.1. Allocate each term once using a local operation

**Proof.** Take a finite sum \(h\) in the specified space with the translation character of \(Y\), odd under \(j\)-reflection, even under the other two. Such sums approximate the projection by group averaging as in §52. Decompose temporarily into a product-marginal expansion using \(P_i,D_i\) of (247). A term on \(S\) is
\(\prod_{i\in S}D_i\prod_{i\notin S}P_i h\).
This is an identity of functions, meaningful almost everywhere since the finite ordinary and product laws are equivalent by (244). Its empty term vanishes by oddness and invariance of product marginals. Every nonzero term uses an allowed set, since a centering on a missing argument kills a summand.

For each site \(i\) give it \(1/|S|\) of each term containing it, and denote the result by \(g_i\). Thus \(h=\sum_i g_i\). An important formula using only the neighborhood \(B_i\) of all sites within \(k\) of \(i\) is
\[
       g_i=\int_0^1
             \prod_{j\in B_i\setminus\{i\}}
                  [t I+(1-t)P_j]\,D_i h\,dt.                     \tag{257}
\]
Indeed \(D_i h\) depends only on \(B_i\) since all more distant summands drop out. The factor on a term containing \(i\) is \(t^{|S|-1}\). Integrate this power. The allocation commutes with translations and reflections of the whole grid, carrying \(i\) with the operation. Each \(g_i\) is therefore a translate of one centered-window function with the character sign, and that function has the three required parities about its own center. No ordering of the shared arguments breaks these parities.

Split the centers into their \(A^3\) classes modulo \(A\) in the three axes. In each class supports fit strictly inside the corresponding spatial layers of pitches \(A\) times the original ones, since the farthest patch center is \(k\) pitches away and the patches have clearance. The transverse signs still alternate because \(A\) is odd. Apply (254) in each class and Schwarz on the class sum:
\[
                         E|h|^2\le M\sum_i E|g_i|^2 .              \tag{258}
\]
This is the only spatial multiplicity used in reassembling the overlapping observations.

### 53.2. Control the allocation by the actual fluctuation in the boxes

At fixed \(W\), write \(Q_i\) and \(h_S^W\) as in §50. Since \(D_i\) kills constants in \(i\), only the components with \(i\in S\) contribute to (257), and for those \(S\subset B_i,\ |S|\le d\). There are at most \(N_d\) such components. On this conditional product \(\|P_j\|,\|D_j\|\le\epsilon^{-1/2}\) by Schwarz and the calculation before (249), so each convex combination in (257) has the same bound. The operation on \(h_S^W\) costs at most \(\epsilon^{-|S|/2}\) since all factors not in \(S\) are identity there. Schwarz on the component sum gives one estimate. Applying the operation instead to \((I-Q_i)h\) as a whole with at most \(M\) factors gives the other. Thus
\[
   \|g_i\|_W^2\le
       \min(\epsilon^{-M}, N_d\epsilon^{-d})
                         \sum_{S\ni i}\|h_S^W\|_W^2 .
\]
The operator estimate is conditional only for the proof of its size. The actual \(g_i\) in (258) uses no observations of \(W\). Centering (257) at the conditional marginals would instead leave a random empty term depending on the unobserved field.

Sum over \(i\), then integrate. Each nonempty term is counted at most \(d\) times. By (258),
\[
              E\operatorname{Var}(h\mid W)
                         \ge\lambda_{k,d} E|h|^2 .                 \tag{259}
\]
Use (245) and take the limit of the approximating sums to get (256). This argument controls the entire sum, including lower-order contractions hidden inside an individual term. No factor exponential in the total number of sites occurs.

The divisibility by \(A\) can be omitted for grid counts at least \(4A\) at the cost of replacing \(M\) in the denominator of \(\lambda_{k,d}\) by \(64 M\). Partition each coordinate's index interval into four consecutive intervals of sizes differing by at most one. In each rectangular part group centers by residues modulo \(A\) in that chart. The separations in one row are integer multiples of \(A\) at most half the period, and the sign in that row alternates transversely. The finite-list argument after (255) gives (258) with at most \(4^3 M\) classes. Translation and parity averaging still use the original full grid.

### 53.3. Consequence for a slow modulated signal

**PROVED.** Suppose on any such finite Wilson experiment \(0<\Gamma_0,\ \Gamma_s\le(1+\delta)\Gamma_0\). If a sum of functions of the allowed sets predicts \(Y\) with mean squared error at most \(\eta\Gamma_0\), necessarily
\[
             \lambda_{k,d}\le\frac{\delta+\eta}{1+\delta}.
                                                                    \tag{260}
\]
This follows by the minimizing property of the projection. Thus for a sequence with fixed patch and collar geometry and \(\eta+\delta\to0\), a successful sum has to use growing spatial range even if all orders within each fixed range are admitted. Quantitatively \(M^{-2}\epsilon^M\le\delta+\eta\) with the divisible geometry, since \(d\le M\). For a fixed order use \(N_d\le d M^{d-1}\) to obtain
\[
                (2k+1)^{3d}\ \ge\
                    \frac{\epsilon^d}{d^2(\delta+\eta)}
                                                                    \tag{261}
\]
when \(\delta+\eta>0\). At zero there is no such finite representation. These are necessary sizes for high accuracy. There is no deduction that the interacting theory must have a good representation of this kind.

**Limit of the progress.** This is an actual strict upper estimate on the ordinary Wilson signal carried by *all bounded-range sums*, conditional only on the blank shell estimate for uniformity. Nonzero transverse modulation matters. In the transverse constant channel, even a single nearly constant spatial mode could invalidate (254). At physical pitch growing with the wavelength the window in (260) counts pitches, not links. The cost is uniform only for fixed patch size and clearance. Observation of links between the patches is not included. Neither the marker-weighted column of §47 nor the physical two-point function is known to be exhausted by these window predictions.


## 54. A bound without periodic modes, including a single physical momentum

**PROVED.** It is possible to remove the global grid and all parity requirements on the observation, and to test the actual finite-list physical predictions before any growing-row limit. The price can be placed on spatial differences of the **signal**. The difficult sign in this step is handled by using positivity of the Wilson transfer in each of the three spatial directions, even though the signal itself is projected in time.

Use any finite rectangular portion of the grid in §53, or a subset of it. Write \(l_\alpha\) for its pitches in steps, \(\alpha=1,2,3\), and take \(A=2k+1\). Leave enough room for any supports and their shifts to fit in half the periods in the relevant coordinates. This holds eventually at every fixed finite physical list. In the ordinary second norm define the contraction
\[
        \mathcal D=\prod_{\alpha=1}^3\frac{1-\tau_\alpha^{A l_\alpha}}2 ,
       \qquad \lambda=\lambda_{k,d}/64 .                            \tag{262}
\]
For any \(h\in\mathcal V_{k,d}\),
\[
        \boxed{\displaystyle E\operatorname{Var}(h\mid W)
                        \ \ge\ \lambda\,\|\mathcal D h\|_2^2 .}     \tag{263}
\]
Here and below for complex data the variance uses absolute squares. The size of the observation set and the volume do not enter \(\lambda\). In particular the observation may be chosen by arbitrary optimization on the actual joint distribution. We use the original \(W\) in (244), with no new data from the shifted tests.

### 54.1. A one-dimensional Wilson estimate

Take observations \(G_i\) supported strictly within spatial layers of pitch \(l\) at positions \(il\) in one axis, in a list of span at most half that period \(N\). Each reading may involve all transverse coordinates, and the choice may vary with \(i\). Write \(D_l=(1-\tau^l)/2\) in this direction. I claim
\[
                \left\|D_l\sum_i G_i\right\|_2^2
                              \le 4\sum_i\|G_i\|_2^2.              \tag{264}
\]
No covariance centering is needed. In particular one does not pay for a possible growing zero-frequency susceptibility.

**Proof.** Begin with bounded functions and a common enclosing slab of even width \(w\le l\) with site cuts and the functions strictly inside, as in §52. In a real eigenbasis for the one-step transfer write \(B_i\) for the matrix of the translated-back decorated slab and \(Z\) for the full partition function. There is no symmetry assumption on \(B_i\). For any matrix \(B_i\), both sums
\[
   \frac1Z\sum_{\alpha,\beta}|(B_i)_{\alpha\beta}|^2
             \lambda_\beta^{l-w}\lambda_\alpha^{N-l-w},
       \qquad
   \frac1Z\sum_{\alpha,\beta}|(B_i)_{\alpha\beta}|^2
             \lambda_\alpha^{l-w}\lambda_\beta^{N-l-w}
                                                                    \tag{265}
\]
are at most \(\|G_i\|_2^2\). Each closes the slab against its conjugate reflection with center displacement \(l\) in one of the two directions. Apply ordinary Schwarz. This is the use of the Wilson law with the same partition function, for both orders.

The diagonal terms in (264) cost at most \(\sum_i\|G_i\|_2^2\), the two nearest-neighbor terms together at most twice that sum, by contraction and \(2ab\le a^2+b^2\). Consider \(j=i+n,\ n\ge2\). In the correlation of the two differences the coefficient of
\(\overline{(B_i)_{\alpha\beta}}(B_j)_{\beta\alpha}/Z\)
is
\[
  \tfrac14(2b_n-b_{n-1}-b_{n+1}),\qquad
       b_m=\lambda_\beta^{ml-w}\lambda_\alpha^{N-ml-w}.
\]
Indeed translate one slab at a time in the two differences. The crucial estimate at each eigenvalue pair is
\[
  \sum_{\substack{n\ge2\\ nl\le N/2}}
        |2b_n-b_{n-1}-b_{n+1}|
     \ \le\ b_1+
                   \lambda_\alpha^{l-w}\lambda_\beta^{N-l-w}.     \tag{266}
\]
For \(0<\lambda_\beta\le\lambda_\alpha\) divide by \(b_1\). The terms are \((1-x)^2 x^{n-2}\) with \(x=(\lambda_\beta/\lambda_\alpha)^l\in(0,1]\), of sum at most one. With the order reversed use the other weight. With \(x=(\lambda_\alpha/\lambda_\beta)^l\) the powers are then \(N/l-n-2\), consecutive with smallest nonnegative exponent because \(N/l\ge2n\ge4\). No divisibility is required. Take continuity for zero eigenvalues.

Use \(2|(B_i)_{\alpha\beta}(B_j)_{\beta\alpha}|
 \le |(B_i)_{\alpha\beta}|^2+|(B_j)_{\beta\alpha}|^2\)
for the two conjugate contributions of the pair. For each fixed \(i\) the larger-index partners together therefore cost at most \(1/4\) times the sum of (265), and the smaller-index partners the same with the orders interchanged. Thus all terms at distance at least two cost at most \(\sum_i\|G_i\|_2^2\). This proves (264). Empty layers can be filled with zero, and truncation gives the result for all second-integrable readings.

### 54.2. Local sums and the signed target

For a finite sum \(h\) use the allocation (257) on this finite set. The empty product term is a scalar, now possibly nonzero, annihilated by \(\mathcal D\). The bound of §53.2 on the sum of the \(E|g_i|^2\) did not require any symmetries. In each of the \(M\) residue classes use (264) successively in all three axes on the \(g_i\)'s with pitches \(A l_\alpha\). For example first group into layers normal to axis one, allowing the other two differences inside the layer functions. Apply (264) to those functions and proceed with the sums on the remaining two axes. Shifting in one axis does not change any of the transverse support constraints. Thus
\[
 \|\mathcal D h\|_2^2\le 4^3 M\sum_i E|g_i|^2
       \le 64 M d\min(\epsilon^{-M},N_d\epsilon^{-d})
                                      E\operatorname{Var}(h\mid W).
\]
Take closures. This proves (263). There is no need to symmetrize a finite-window optimizer by translations that would take it out of its window.

Put \(h=\operatorname{proj}_{\mathcal V_{k,d}}Y,\ v=E|h|^2,\ e=\Gamma_0-v\). By (245), (263) and the contraction in (262), for \(\Gamma_s>0\),
\[
 \boxed{\displaystyle
   \|\mathcal D Y\|_2
     \le \sqrt e+\sqrt{\frac{v-v^2/\Gamma_s}{\lambda}},
 \qquad
 e\ge \frac{\lambda\|\mathcal D Y\|_2^2}
                  {(1+\sqrt\lambda)^2}
             -\frac{(\Gamma_s-\Gamma_0)_+}{1+\sqrt\lambda}.        \tag{267}
\]


For the second inequality use \(v\le\Gamma_s\) from (245), hence \(v-v^2/\Gamma_s\le e+(\Gamma_s-\Gamma_0)_+\). In squaring the first inequality use \(\sqrt{e(e+x)}\le e+x/2\). In particular no small denominator involving the signal remains in the second inequality.

A useful feature of (267) is that every quantity other than the error \(e\) on its right is now a **separated two-point reading** for a linear combination of marks at positive heights. The spatial differences of \(Y\) are the conditional expectation of exactly the same differences of \(F\). The two halves can be integrated independently at the time cut. This places an upper bound on the performance of a large class of nonlinear estimators of the interacting field from the target's own two-point table. It requires alignment neither with the period nor with a spatial Fourier character. It does not lower-bound the performance of those estimators.

### 54.3. A necessary delocalization of the actual momentum prediction

**PROVED on the returning inputs.** For one momentum component use the *unscaled* letter at height \(t>s>0\). Write \(S(u)\) here for the phase-averaged reflected momentum two-point function at time separation \(u\) as in (6), using the same fixed matching run. Then the first two returns are \(\Gamma_0\to S(2t)\), \(\Gamma_s\to S(2t-2s)\). Put equal grid pitches of physical length \(a\) in (262). Take the two field limits first with \(t,a\) fixed. In the resulting table
\[
              \lim_{a\to\infty}\|\mathcal D Y\|_2^2
                                =\tfrac18 S(2t).                  \tag{268}
\]
Indeed there are eight mutually translated terms of magnitude \(1/8\). In each cross term the Euclidean distance tends to infinity. Rotate the separation to the time direction. Both rotated shears are finite linear combinations of a fixed basis of traceless polarizations with bounded coefficients. Their one-point readings vanish, so the time heat limit kills each fixed pair in each phase by vacuum uniqueness. To take the phase average, reserve a fixed positive heat on each insertion and use Schwarz and the finite integrated reflected pairs at those buffers. This also covers varying rotations. The eight diagonal terms give (268). No independence of the unobserved parts of the wall has been used.

For clarity let \(e_{k,d}(t,a)\) be the ordered lower limit of the least error over the tested sums. The finite patch list can be enlarged arbitrarily after the limits, or be chosen anew at the cutoff within the half-period constraint. The lower bound is uniform over such lists since (267) uses just the target and its eight translations. Fix the physical patch and its outer box once, so that \(\lambda>0\) below does not vary with \(a\) for all sufficiently large pitches. If the averaged vacuum momentum spectral measure reaches arbitrarily close to zero, then
\[
 \boxed{\displaystyle
 \liminf_{t\to\infty}\liminf_{a\to\infty}
             \frac{e_{k,d}(t,a)}{S(2t)}
      \ \ge\ \frac{\lambda}{8(1+\sqrt\lambda)^2}>0 .}              \tag{269}
\]
To see this, tilt the positive spectral measure by \(e^{-2tE}\) and normalize. For fixed \(s\), \(S(2t-2s)/S(2t)\to1\). On \(E\le u\) the extra factor is at most \(e^{2su}\), and the remaining numerator divided by the whole denominator goes to zero by bounding the latter below on \(E\le u/2\) and reserving one fixed finite Laplace integral in the numerator. Send \(u\downarrow0\). Now apply (267) and (268). If desired, a single gapless phase under §1's full-support inputs implies this hypothesis: a positive lower end of the averaged momentum measure would give exponential decay, hence zero phase-averaged \(t^8S_i(t)\) in the limit. More precisely an averaged spectral gap gives zero individual spectral measure below that gap almost everywhere by positivity, and in every phase by continuity of the Laplace readings. For the last assertion approximate a continuous nonnegative bump of compact energy support below the gap, multiplied by \(e^{-E}\), by polynomials in \(e^{-E}\) times \(e^{-E}\). Their integrals converge locally uniformly in phase by the bounded continuous pair at time one. Full support therefore excludes an exceptional phase. Spatial rotation gives all momentum components, and VT then excludes a gapless phase.

**What (269) rules out.** A slowly surviving single momentum cannot be recovered to arbitrarily high relative accuracy by such sparse sums, even with interactions of every order inside a fixed window and even with arbitrarily many optimally chosen terms. For \(k,d\) fixed one can also just use any finite pitch for which the eight-point difference in (267) has a sufficiently large squared norm. Equation (269) does not assert such a bound uniformly down to a dense pitch. For fixed pitch the difference can itself become small at large \(t\). In particular this argument has not bounded the variance of the part of the prediction living on the intervening links or in joint interactions of increasing range.


## 55. Vanishing capture along a sequence of slow signals

**PROVED on the same field inputs.** The loss in (269) can be strengthened substantially. I obtain a summable bound on the **fraction recovered**, for widely spaced heat times and all fixed interaction ranges. The proof needs a common experiment at those times. Supremizing separately over subsequences would not be justified.

Take the setting of §54.3, with \(S\) reaching zero energy as there (no atom at zero), \(s>0\) fixed, and fixed physical patches in boxes with \(2r<s\). Use the grid \(a\mathbb Z^3\) centered at the target's spatial point, with an integer pitch rounded once, inside a centered spatial region of radius less than a quarter period. Include as many sites as desired in this region. For fixed \(k,d\) write
\[
       v(t,a)=\|\operatorname{proj}_{\mathcal V_{k,d}}Y_t\|_2^2,
          \qquad Y_t=E[F_t\mid\mathcal S],
\]
at the cutoff. In particular the estimator at one time may differ arbitrarily from that at another. There are arbitrarily late increasing physical times \(t_j\) such that, for **all** \(J\),
\[
 \boxed{\displaystyle
 \limsup_{a\to\infty}\ \limsup_P\limsup_n
              \sum_{j=1}^J\frac{v(t_j,a)}{S(2t_j)}
                     \le C(k,d,\epsilon)<\infty .}                \tag{270}
\]
The two field limits use the actual returning family. The bound is uniform in the size of the grid within the stated region, including growth at the cutoff. The outer pitch limit is used after fixing the entire finite list of times. In particular on any common successive subsequence where the fractions converge their sum over all \(j\) is bounded. Also the sum of their individual **lower** limits is bounded. For any fixed accuracy the number of times among the first \(J\) admitting that fraction of recovery in one sufficiently late common experiment is bounded independently of \(J\). There is no assertion here for pitches kept small while increasing time. Both a spectral argument for the near observations and a spatial estimate for the others are needed.

### 55.1. A finite set cannot serve arbitrarily many orthogonal signals

Write \(Z\) for the two complete time sections of \(\mathcal S_s\), and let \(U\) comprise at most \(N_0\) of the patches. Denote \(\Psi_j=E[F_{t_j}\mid Z]/\sqrt{S(2t_j)}\) and let \(G\) be their ordinary Gram matrix. The conditional law of \(U\) given \(Z\), against its own joint marginal, has density \(k(Z,U)\le\epsilon^{-2N_0}\) by (244), integrating the common product upper and lower comparisons separately. This is where the price for a *fixed* number of patches is harmless. For every finite list,
\[
  \sum_{j=1}^J
    \frac{\|E[Y_{t_j}\mid U]\|_2^2}{S(2t_j)}
        \le (\epsilon^{-2N_0}-1)\,\|G\|_{\rm op}.                  \tag{271}
\]
Indeed \(U\) and \(F_{t_j}\) are conditionally independent given \(Z\), and the means of all the marks vanish. The conditional predictions after normalization are the integrals of \(\Psi_j\) against \(k(\cdot,u)-1\) on the \(Z\) marginal. At each \(u\) their squared sum is bounded by \(\|G\|_{\rm op}\) times the squared norm of that density difference, by the adjoint of the map with columns \(\Psi_j\). The latter squared norm is \(\int k^2-1\le\epsilon^{-2N_0}-1\). This calculation identifies a common map for all times; a scalar bound applied once per time would lose a factor \(J\).

In the two field limits \(G_{ij}\) tends to
\[
              \frac{S(t_i+t_j-2s)}{\sqrt{S(2t_i)S(2t_j)}} .
\]
Use independent reflected halves. This is the Gram matrix in the averaged positive spectral measure of the functions \(e^{-(t_j-s)E}/\sqrt{S(2t_j)}\). By the tilting argument after (269), the squared norms tend to one and their mass above every positive energy tends to zero. They converge weakly to zero: first discard the part of a fixed second-integrable test below a small positive energy, possible because there is no atom at zero. Thus one can choose \(t_j\) recursively with diagonal at most two and absolute cross terms at most \(2^{-i-j}\) for \(i<j\), exceeding any prescribed lower bound at each step. The limiting operator norm is at most three by row sums. Only fixed-size matrices are passed to the limit.

### 55.2. The tail over distant windows is square summable

**PROVED.** For a fixed \(t\) take the bounded representative \(f_t\) from a small cube of fixed physical radius strictly within the positive half beyond \(s\), centered at the mark. It is odd and has the same conditional prediction as \(F_t\) on \(\mathcal S\). Its sup bound \(B_t\) is uniform on (142). I claim that for each \(\xi>0\), after taking the pitch large enough and the field limits, the contribution of all anchor terms \(g_i\) of (257) with
\(\|i\|_\infty\ge m_0=4(k+1)\) to the pairing with \(Y_t\) is at most \(\xi\) for every unit \(h\) in the tested space, **after a small modification of the target**. The modification itself costs at most \(\xi\) against the whole unit vector. The projection onto nearby patches will also absorb it.

Here are details. Use physical offsets \(R,2R,\ldots,LR\) in each spatial direction with \(R\) rounded once in lattice units. In this paragraph \(L\) counts shifts. Let \(A_\alpha\) be the average of those translations in direction \(\alpha\), and put
\[
                     T=\prod_{\alpha=1}^3(I-A_\alpha)^2 .
\]
The notation \(T\) here denotes a spatial filter. For each direction \(\lim_{R\to\infty}\lim_* \|A_\alpha Y_t\|_2^2=S(2t)/L\) by the same separated-clustering argument as (268), where \(\lim_*\) is the ordered field return. Since \(\|A_\alpha\|\le1\), replacing \(Y_t\) by \(T Y_t\) costs arbitrarily little in second norm by first choosing \(L\), then \(R\), both finite. Indeed \(\|(I-(I-A_\alpha)^2)Y_t\|\le3\|A_\alpha Y_t\|\) and the other factors have norm at most four. We do not require the unprojected stencil to be small in second norm. Since the \(g_i\)'s are wall functions, the modified pairing is exactly with \(T f_t\).

At \(\|i\|_\infty=m\ge m_0\) choose an axis attaining the maximum. All shifts in the two other axes can be made first and cost at most \(16B_t\) in sup norm. In the chosen axis the two remaining factors are an average of second differences with two individual translation lengths at most \(LR\). For \(a\) sufficiently large at fixed \(L,R,t\) the following estimate holds with an absolute numerical constant:
\[
            |\langle T f_t,g_i\rangle|
                    \le C B_t (LR/(ma))^2\,\|g_i\|_2 .              \tag{272}
\]
The power two here is important in three spatial dimensions.

To prove (272), use the blank spectral representation as in (264). In lattice units let \(D\) be the center separation along the chosen axis (at least \(ma n/2\) eventually), with nearest orientation chosen positive, and \(w_1,w_2\) the even enclosing widths of the two supports before these last two shifts. The second support is contained in the layer of radius \(k\) pitches plus one small box. Thus eventually \(w_i<3D/4\) and \(N\ge 4D\) up to rounding, where \(N\) is the period in this direction. Let \(b(D)\) denote the pair weight
\[
 \lambda_\beta^{D-(w_1+w_2)/2}
                       \lambda_\alpha^{N-D-(w_1+w_2)/2}.
\]
A shift of the first support by \(u\) multiplies it by \(e^{ux}\) for \(x=\pm\log(\lambda_\alpha/\lambda_\beta)\). Temporarily use positive eigenvalues. Take \(d_0=\lfloor D/4\rfloor\), with \(2\max|u|\le d_0/2\) by choosing \(a\) large. The absolute second difference is at most
\[
 b(D)\, |uv|\,x^2 e^{(|u|+|v|)|x|}
       \le C\frac{|uv|}{d_0^2}
                            \{b(D-d_0)+b(D+d_0)\}.
\]
This follows by integrating each first difference and bounding \(y^2 e^{-y/2}\) for \(y\ge0\). The widths leave both shifted comparison distances admissible. Each of the two sums with absolute matrix entries and the new weight is at most the product of the ordinary second norms. In fact split its powers evenly between the two matrices, allocating widths \(w_1,w_2\) respectively: the square weights have exponents \(D\pm d_0-w_i,N-D\mp d_0-w_i\). They are the reflected squares in (265) with that center separation, with the order reversed for the other slab. Use Schwarz. This also treats zero eigenvalues by continuity of the individual coefficient bounds. All constants in (272) are independent of the size of the observation list. Unbounded \(g_i\) follow by second norm approximation.

By §53.2 on the finite list,
\[
          \sum_i E|g_i|^2\le C_0\|h\|_2^2,\qquad
          C_0=d\min(\epsilon^{-M}, N_d\epsilon^{-d}) .             \tag{273}
\]
There are at most \(26 m^2\) sites at distance \(m\ge1\). Hence Schwarz in (272) gives a total cost at most \(C'\sqrt{C_0} B_t(LR/a)^2\) for \(\|h\|\le1\), since \(\sum_{m\ge1}m^{-2}<\infty\). This proves the assertion. It uses spatial transfer for actual fields, without an assumed decay rate of the stress pair or a mass gap. A bare clustering statement at each fixed translate would not control the growing sum.

### 55.3. Combination

Put \(M_0=(2m_0+1)^3,\ N_0=(2(m_0+k)+1)^3\), and let \(U\) include all available patches in this latter neighborhood. The sum of the near \(g_i\)'s reads only \(U\) and has second norm at most \(\sqrt{M_0 C_0}\) by (273). The empty product term drops out of the signed pairing. Consequently for a unit \(h\), first a finite sum and then by closure,
\[
 |\langle Y_t,h\rangle|\le
 \sqrt{M_0 C_0}\,\|E[Y_t\mid U]\|_2+
 (1+\sqrt{M_0 C_0})\|Y_t-TY_t\|_2+
                   C'\sqrt{C_0} B_t(LR/a)^2 .                    \tag{274}
\]
No orthogonality between different near anchors is assumed. Use the supremum over \(h\) and then the Euclidean norm over \(j\) after dividing by \(\sqrt{S(2t_j)}\). At each fixed \(J\) the filter errors can be arbitrarily small even after division, by taking sufficiently large fixed \(L,R\), then \(a\) sufficiently large, with the field limits innermost. Apply (271) to the same \(U\) at all those heights. This proves (270), with
\[
                        C(k,d,\epsilon)
                =3 M_0 C_0(\epsilon^{-2N_0}-1).
\]
An empty near observation set causes no problem. For varying finite observation lists at these heights, enlarge each list to their common union inside the allowed grid before applying the estimate. In particular the conclusion includes \(d=M\), with the full freedom of joint readings inside every fixed-range window. This proof of loss does not require postulating successful recovery by sparse probes in the first place.


## 130. A local batch of *all* Wilson links against the whole exterior

**ARGUED.** The product in (550) removes the one-link cancellation. So the next calculation should allow every function of all the links in the patch, even a different function for every remote observation. There is a way to do this without an expansion of the function in Wilson walks. Use the Wilson conditional density as the observable, then enter the November proof *before* its final change of basis for a calibrated field. Gauge symmetry eliminates three powers one would otherwise lose.

**PROVED below on the specified inputs.** Use the defining \(SU(2)\) Wilson measure on the common run of §18.2, \(n=d_N\). Put \(\lambda=\log n\). Let \(D\) be any list of distinct positive links in a box of radius \(\lambda^{1/5}\) in lattice steps. Let \(\mathcal E_r\) be **all** links outside the concentric box of radius r in steps, with \(n^\epsilon\le r\le n\), \(\epsilon>0\) fixed. One step of slack at a boundary is immaterial. Write \(m(u)\) for the marginal density of \(U_D\) with respect to product Haar probability, and \(m_{\mathcal E_r}(u)\) for its random conditional density. Then
\[
 \boxed{\displaystyle
  \sup_u E|m_{\mathcal E_r}(u)-m(u)|
                  \ \le\ n^{o(1)} r^{-4}.}                         \tag{601}
\]
The estimate includes the ordinary total variation distance averaged over the exterior by integration in u. At fixed positive physical distance t with room on the torus, S′ gives
\[
  \sup_{u,y}|m_{Q_t}^{\,y}(u)-m(u)|\le n^{-4+o(1)},                \tag{602}
\]
for **all** outer tangential wall values y. Use the continuous versions of these finite densities. In particular the total variation estimate also holds uniformly there. These are absolute estimates. There is no division by the small marginal of an unlikely u. The \(o(1)\)'s can be uniform in the sets, the placements and, with §32, the finite periods allowing the geometry. Constants in (602) can depend on t. We will give a finite-dimensional refinement of (602).

### 130.1. Precise inputs

**CITED.** As in §§29–32 use (R1)–(R5), the true-law decoupling (I2) and the marked gas estimates there, and S′ only for the pointwise pin assertion. For the all-period version use §§32.3–32.5. For fixed P, §§30.2–30.3 and [D19](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L1669) at levels tending to infinity suffice. Include order, power and support exponent of the stage in the slowed prices in [R1](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L1215) at the outset. We only need these three numbers at N to be \((\log n)^{o(1)}\). They are stage data in [RG/History](_releases/OpenAI-YM-20261104/lean/YM/RG/History.lean#L38). Use the same run for the density, step estimates and any matching invoked. As in §18.2 the existence of the common slow choice with the paper inputs is an assumption.

Here are the particular additional inputs from the November source. Paths in this continuation start at [_releases/OpenAI-YM-20261104/lean/YM](_releases/OpenAI-YM-20261104/lean/YM).

* [FullVolume/Cross, Run](_releases/OpenAI-YM-20261104/lean/YM/FullVolume/Cross.lean#L30) supplies the factor, Bandage, Bolt, tuning.receipts and Makes. Apply [MergeProof/Escarp, Bandage.chorus](_releases/OpenAI-YM-20261104/lean/YM/MergeProof/Escarp.lean#L27) to these receipts at each \(i<N\) with \(7\le J(i)\), taking \(d=4\). The history in its conclusion is Issue.trail of that Bolt. We need only the existence part of [MergeProof/Largo, Tune.price](_releases/OpenAI-YM-20261104/lean/YM/MergeProof/Largo.lean#L15), including **all** stock tags, and the room bound of the same clock used in [MergeProof/Marco](_releases/OpenAI-YM-20261104/lean/YM/MergeProof/Marco.lean#L44). The auxiliary door need not agree between different uses. The push, vacuum and local section must agree.
* Use [MergeProof/Wallet, Stampede](_releases/OpenAI-YM-20261104/lean/YM/MergeProof/Wallet.lean#L23), [Chalet, Gig](_releases/OpenAI-YM-20261104/lean/YM/MergeProof/Chalet.lean#L30), [Stow, cart, reentry, rack_format, keeps](_releases/OpenAI-YM-20261104/lean/YM/MergeProof/Stow.lean#L14), [Planned/ATOM_GUARDED_LAYOUT/Orbit, rem_tabs](_releases/OpenAI-YM-20261104/lean/YM/Planned/ATOM_GUARDED_LAYOUT/Orbit.lean#L73), [Extra/SOURCE_HISTORIES/LocalDebt, RegFit, Heading](_releases/OpenAI-YM-20261104/lean/YM/Extra/SOURCE_HISTORIES/LocalDebt.lean#L50), [Replay, Buys](_releases/OpenAI-YM-20261104/lean/YM/Extra/SOURCE_HISTORIES/Replay.lean#L47) and [Bid/Loan, roomCost, vowel](_releases/OpenAI-YM-20261104/lean/YM/Bid/Loan.lean#L21). The quantifier in regular is over **any** fitting regular atom. The forced clause needs an allowed address.
* For labels and their placement use [Labels/Polynomial](_releases/OpenAI-YM-20261104/lean/YM/Labels/Polynomial.lean#L48), [Labels/Reference](_releases/OpenAI-YM-20261104/lean/YM/Labels/Reference.lean#L29), [Source/Local](_releases/OpenAI-YM-20261104/lean/YM/Source/Local.lean#L25), [Source/Construction, Makes](_releases/OpenAI-YM-20261104/lean/YM/Source/Construction.lean#L40) and [Source/Insertion](_releases/OpenAI-YM-20261104/lean/YM/Source/Insertion.lean#L36). We use the predicates on the actual inputs. I have not run the source or verified the construction.

### 130.2. Smooth a raw reading, including its very rare outcomes

**PROVED.** Work at the origin by translation. Integrate the links of D with all others held fixed. At value u their conditional density is
\[
 k_u(V)=\frac{\exp\{\beta_N \sum_{p\sim D}\Re U_p(u,V)\}}
 {\int\exp\{\beta_N \sum_{p\sim D}\Re U_p(v,V)\}\,dv}.             \tag{603}
\]
Here \(p\sim D\) means that p uses a link of D and V consists just of the other links in those faces. There are at most \(6|D|\) faces. With normalized Haar measure on the link spheres, uniformly in V and u,
\[
                   0<k_u(V)\le [C(1+\beta_N)]^{3|D|}.
\]
Indeed integrate over a product of balls of radius \(1/(1+\beta_N)\) about u. Each has mass at least \(c(1+\beta_N)^{-3}\) by the sphere area element, and the log of the numerator drops by at most \(6|D|\) by telescoping unitary products. Absorb this last exponential into C. The bound is \(n^{o(1)}\) since \(|D|=O(\lambda^{4/5})\).

Average \(k_u\) over all site gauges at the endpoints of D acting on V, **keeping u fixed**. Call the result \(h_u\). The Wilson law is invariant and these transformations fix the distant links. Changes of gauge at all remaining vertices leave (603) unchanged. Thus \(h_u\) is gauge invariant on the full configuration and for every bounded distant test G
\[
                  E[h_u G]=E[m_{\mathcal E_r}(u)G].                \tag{604}
\]
This works for raw link readings without imposing any gauge on a sample. The formula follows first as a density identity and also gives versions for every u by continuity.

Take a box Y containing the indicated faces, the origin and the fixed section stencil, of radius \(L=O(1+\lambda^{1/5})\). Write \(q,p,a\) for order, power and support exponent at level N. For every word of \(j\le q\) left derivatives with the direction bounds of [RG/Masks](_releases/OpenAI-YM-20261104/lean/YM/RG/Masks.lean#L137), the uniform cap on the derivative of \(h_u\) is at most
\[
   [C(1+\beta_N)]^{3|D|}
     j!\,[C(1+\beta_N)(1+|D|)(1+L)^p]^j=n^{o(1)}.                 \tag{605}
\]
For the estimate, differentiate a face along successive left increments. Each differentiation has four choices and costs at most \(C(1+L)^p\), also for inverse links. Derivatives of the log numerator at positive orders are bounded by \(6\beta_N |D|\) times these powers. For the exponential, distribute the j ordered derivatives among blocks of a partition by the product rule. Equivalently induct with the first derivative of the exponential equal to itself times that of its log. This costs at most \(j! M^j\) relative to the numerator, with M the bracket after increasing C. Integrating gives the same relative bound for the denominator Z. Differentiating \(Z(1/Z)=1\) gives the bound \(j!(2M)^j/Z\) for the reciprocal by the sum of the geometric series \(\sum_{s\ge1}2^{-s}\). Multiply and enlarge C. Gauge averaging just conjugates the directions isometrically. All differentiations under the integrals are valid by compactness and positivity at finite mesh. In particular no inverse minimum of the Wilson density enters (605).

### 130.3. The top coefficient including configurations with flags

**PROVED.** At \(d=4\) every non-unit grade of the reference frame is \((4,2)\). Indeed a jet of order j costs \(j+2\). A term with one factor is linear on one radial Taylor space, acted on just in color. Averaging the identity and the three half-turns about orthogonal color axes gives zero there. An invariant linear functional vanishes, including on the subspace with the Taylor symmetries. Jet coordinates are independent coordinates *on* those spaces, so the functional also vanishes as a polynomial. Two factors require weight at least four. The grade \((0,0)\) is one-dimensional.

Let \(h=h_u\). Its differential at the all-identity configuration is zero by the same global conjugations applied to individual tangent vectors. On the test links of Source/Local, in log coordinates the increment on each used edge e is \(z^2 A_e(J_0)+O_J(z^3)\) as \(z\to0\), where \(A_e\) is linear with norm \(O(1+L)\). Indeed substitute the homogeneous linear potential of \(J_0\) in partConnection and integrate along the unit edge. Higher potentials start at order three, and the second and later terms of the iterated integral of the link equation begin at four. These series are differentiable through order four since the matrix coefficient is polynomial in z and the ordered integrals on compact z-intervals have factorial denominators. Thus through order four
\[
        h(\operatorname{testLinks}(J,z))=h(1)+z^4 Q(J_0)+O_J(z^5),
 \qquad Q(J_0)=\tfrac12 D^2h(1)[A(J_0),A(J_0)].                   \tag{606}
\]
The Hessian is in log coordinates. The first derivative zero removes the coordinate correction. Q is invariant by covariance of A, hence belongs to the grade just determined. Its fixed finite coefficient norm is \(n^{o(1)}\) by (605), using the unscaled single-link derivative proof there, and at most a polynomial in \(|Y|,L\) for the sum over edges.

Let C be the level-four section, \(Y_C\subset Y\) its footprint, \(v=\operatorname{coords}Q\), and \(p_v=C.\mathrm{places}(v,0)\). Choose the primary coordinates \(\tau_N^2 v\) and scalar \(h(1)\). The primary before masking is exactly \(p_v\). Put the single regular remainder
\[
                           h-h(1)-p_v
\]
on Y. It vanishes at 1 and obeys PiVanish through four by (606) and Sound.projects. The stencil lifts without wrapping. Its derivatives on healthy Y are paid by (605) and Makes.priced. For \(\nu=\mathrm{coverNumber}\) of [Lattice/Support](_releases/OpenAI-YM-20261104/lean/YM/Lattice/Support.lean#L49), \(\nu(Y)\le |Y|\) by using Y as centers, so \(e^{a\nu(Y)}=n^{o(1)}\). This pays the regular mass. A mismatch of masks still needs to be paid.

Use [RG/Activities, Valid, admissible](_releases/OpenAI-YM-20261104/lean/YM/RG/Activities.lean#L76). Write \(S_j,I_j,K_j\) for ordinary support, inventory and factor. Let \(\omega=\mathrm{forcedAllowance}(N)\). The KBound caps \(c_j\) satisfy
\[
         \sum_{j:S_j\cap Y\ne\varnothing} e^{a\nu(S_j)}c_j
                   \le |Y|\omega .
\]
For each nonempty finite collection A of disjoint ordinary labels *each* meeting Y by support, take
\[
  S=Y\cup\bigcup_{j\in A}S_j,\qquad I=\bigcup_{j\in A}I_j.
\]
Require \(I\cap Y\ne\varnothing\). At the stock address \((S,I)\) add the forced entry
\[
  {\bf1}_{S\cap{\rm flags}=I}
     [h-h(1)-{\bf1}_{Y_C\ {\rm healthy}}p_v]\prod_{j\in A}K_j .    \tag{607}
\]
Use the Keeper's cart of Tune at the first step. The address permits exactly that inventory test. Each summand is invariant, Borel, reads links and flags on S, and has the origin in S. The same holds after summing. The bracket has cap \(n^{o(1)}\), by the fixed polynomial or the healthy bound. All covers can be joined through Y, giving \(\nu(S)\le\nu(Y)+\sum_{j\in A}\nu(S_j)\). After division by \(\sqrt\omega\) the total charge is bounded by
\[
 n^{o(1)} e^{a\nu(Y)}(\exp(|Y|\omega)-1)/\sqrt\omega
                       \ \le\ n^{o(1)} .                          \tag{608}
\]
In fact \(|Y|\omega\to0\) by [RG/History, monitor, forcedAllowance](_releases/OpenAI-YM-20261104/lean/YM/RG/History.lean#L72) since \(\omega=\exp(-\exp((\log\log b_N)^2/5))\).

To verify the density identity, in a nonzero admissible ordinary product with a flag on Y collect exactly the labels whose supports meet Y. This is A, and all remaining labels miss S. Conversely every nonzero summand from (607) and a remaining product outside S gives back this unique ordinary product by putting A in place of the mark. Inventory coverage and disjointness are preserved in both directions. An address used for the mark cannot occur among the remaining labels, since its support would meet S. This proves the identity also when many choices of A give the same address. If Y is healthy, the unforced piece already gives h. Otherwise (607) restores precisely the difference, including when \(Y_C\) is healthy. The sums are absolutely convergent, by (608) and the finite-volume product bound \(\exp(\sum_j c_j)<\infty\). Thus the density is exactly h times the vacuum density **everywhere** with coefficient charge \(n^{o(1)}\). This construction uses no width assumption on any individual vacuum label.


### 130.4. Propagate an arbitrary entry, modulo a constant

**PROVED.** For a formatted coefficient P at level i write \(x(P)\) for its primary coordinates including the constant. Use \(\ell^1\) for coefficient size, \(x^\circ\) for deletion of coordinate 0, and \(w(P)\) for any certified remBound budget. Thus \(w\) pays regular mass plus forced mass divided by \(\sqrt{\omega_i}\), \(\omega_i=\mathrm{forcedAllowance}(i)\). Let \(R_i\) be the vacuum presentation, and write
\[
            [P]_i=P.\mathrm{density}/R_i.\mathrm{eval}.
\]
Use equality almost everywhere for ratios and conditional expectations. The constant coordinate gives an additive constant exactly. All the estimates below concern actual densities, with the seed probabilities of the forward blocking kernels.

For the step \(i+1\to i\) let \(C_i,\eta_i\) be the two constants of Buys, \(c_i\) the level i column cost. There is a formatted output B with
\[
\begin{split}
 [B]_i &= l_i^4 E[[P]_{i+1}\mid U_i]\quad\bmod\ \text{constants},\\
 \|x(B)^\circ\|_1 &\le (C_i+\eta_i)\|x(P)^\circ\|_1+\eta_i w(P),\\
 w(B)&\le C_i\|x(P)^\circ\|_1+\eta_i w(P).                         \tag{609}
\end{split}
\]
Here and below a cap on \(w(B)\) means one can take a budget at most that large.

First drop the incoming constant. Use rack to put every forced entry on its allowed address by support and inventory. No extra charge is needed, by the triangle inequality. The remaining gas products only test disjointness from the support and coverage off the inventory. This explains reentry even when the vacuum factors at two such addresses differ. The cart test is sufficient by [Guards, Keeper.pass](_releases/OpenAI-YM-20261104/lean/YM/Planned/ATOM_GUARDED_LAYOUT/Guards.lean#L51). Apply Stampede to each non-unit axis, each regular atom and each nonzero forced atom. The axes have size one. On them vowel has factor \(l_i^{4-4}=1\), and the heading map has norm at most \(C_i\). Gig bounds the coordinate error by \(\eta_i\) and the remainder by \(C_i\), since orbitCost and turnCost are at least one. For an atom of remBound charge z the lead is zero and **each** output cost is at most \(\eta_i z\). The divisor is exactly [Push/LOCAL_SPLITTING/Step, kappa](_releases/OpenAI-YM-20261104/lean/YM/Push/LOCAL_SPLITTING/Step.lean#L29). The density equality is [blast](_releases/OpenAI-YM-20261104/lean/YM/Extra/SOURCE_HISTORIES/Play.lean#L44), divided by the ordinary vacuum transfer.

Add these outputs, concatenating countably many regular addresses and adding forced functions at fixed address. The sum of the individual sup budgets is finite. The regular addresses retain their original germs. Uniform absolute convergence of the forced sum preserves the reading, Borel and eligibility conditions. For the density equality at fixed finite volume the sum of absolute values of the other gas products is bounded by \(\exp(\sum_j\sup|K_j|)\), and the vacuum exponential and the finite section are bounded. Thus the sums commute with the pushes in first norm. The resulting estimates are (609). In particular this procedure needs no covariance of the chosen output as a function of P.

By Buys, roomCost and monotonicity of Worth, \(1\le C_i\le K(J(i+1))\le\sqrt{c_{i+1}}\), and \(\eta_i\le l_i^{-3/8}\). Consequently the product over any late interval ending at N of the factors \(2(C_i+\eta_i)\) is \(n^{o(1)}\). The column product is \(n^{o(1)}\) by [Work/D01, columnLogs_le](_releases/OpenAI-YM-20261104/lean/YM/Work/D01.lean#L32), and \(N=o(\log n)\) by \(l_i\to\infty\). Iterating (609) on the entry of §130.3 therefore gives, down to any sufficiently late \(m<N\),
\[
   E[h_u\mid U_m]=\text{constant}+(d_m/n)^4[P_m]_m,\qquad
   x(P_m)_0=0,\qquad \|x(P_m)\|_1+w(P_m)\le n^{o(1)} .            \tag{610}
\]
The tower identity uses \(U_N\to U_{i+1}\to U_i\). The discarded constants stay constant under each ordinary conditional expectation.

### 130.5. Return to probabilities

**PROVED.** The needed estimate at the stopping level, valid also at any other fixed degree d, is
\[
 E|[P]_m|\le n^{o(1)}(\|x(P)\|_1+w(P))\qquad(m<N).                 \tag{611}
\]
For the unforced part use the empty derivative, and for the primary the priced section with its threshold powers canceled. For a forced address j, multiply the ratio by the vacuum probability density. Its denominator cancels as in (133). Apply the marked version of (146)–(148) with the mark held fixed, rooted at the origin. The sum in \(k\ge1,M\ge0\) is bounded uniformly, times the marked weight \(e^{c_0\nu(S_j)}\sup|f_j|\), with \(c_0\) taken below the support exponent. This weight is summable by remBound. Equivalently for fixed period and late m use (135), (137) and the bound on the full integral of \(\Psi_{S_j}\) there. This use of the gas estimate is homogeneous in each forced cap. It does not require a calibrated coefficient.

To compare with arbitrary remote readings it suffices by the Wilson Markov property to test the whole tangential wall at radius \(\lfloor r/2\rfloor\). The conditional expectation of any exterior test of cap one, given that wall and everything strictly inside it, is a test of that wall with the same cap. Use the true chain on the given torus. In §29.2 take the A list to contain Y, the second list to be this wall, \(h_{\rm geom}=r/(200n)\) in (124), and \(\Lambda=(d+10)\log n\), initially \(d=4\). Stop at its least m above the fixed late level. For clarity,
\[
  m\longrightarrow\infty,\qquad m<N,\qquad
             d_m\le (n/r)(1+\log n)^{O_d(1)}.                    \tag{612}
\]
The tail beyond N in (124) is at most \(n^{-1}(1+\log n)^{O_d(1)}\) by the geometric ratio there, and even the tail beyond \(N-1\) works since \(l_{N-1}\le\log\log b_N\). At each fixed index the sum diverges with \(\Lambda\). Now use minimality as for (125) with \(b_m\le b_N\). These arguments also work for fixed positive multiples of n in place of the upper bound n, provided the wall fits. Endpoint block counts on both lists are at most \(C d_i^4\) by their physical locations, so (126), (127) hold with uniform errors by §32.5. For fixed P one may instead start sufficiently late that \(\log P\le b_i^2\) throughout the descent.

Explicitly, for a top-local bounded F on the A list and a wall test G of cap one, put \(G_m=K^Y G\), using the notation of §29.2. Then
\[
       |E[FG]-E[E[F\mid U_m]G_m]|
                     \le C\|F\|_\infty e^{-8\Lambda}.               \tag{613}
\]
First replace both readings by the independent reconstructions from the pair of true parents at m by (126). This gives \(E[(K^A F)G_m]\). Next apply (127) against this **already coarse** test to restore the actual F in the true-chain expectation. Now condition on \(U_m\). This order avoids a false conditional independence of a fine mark and a fine wall given just one parent. Also \(E G_m=E G\).

Use \(F=h_u\). Subtract the product of the means, apply (610)–(612), and pay at most twice the bound (611) for centering. This proves (601) by (604) and the dual characterization of first norm. For (602) first use (601) at an intermediate wall of radius \(s n\), \(0<s<\min(t,1)\). Its distribution under any outer pin is dominated by \(e^{K_{s,t}}\) times its ordinary law as in §31.2. Conditional on that wall the inner law is unchanged. This proves (602) by integration, for all pins since the positive finite Wilson kernels give continuous conditional densities. In particular neither the conditional density nor a signed test was bounded by deleting rare exterior samples.


## 131. The whole local response has a finite leading space

**PROVED on §130.1's inputs.** Fix an integer \(d\ge4\). Write \(O_j\) for the actual calibrated degree-d family (Source/Construction, Family.O) on the same run, on the non-unit coordinate axes j at the patch origin. These are the whole cutoff-d label space, including its lower weights. Set \(\dot X=X-EX\). There are Borel coefficients \(a_j(u)\), independent of the remote observation, with
\[
\begin{split}
  \sup_u\sum_j|a_j(u)|&\le n^{-4+o(1)},\\
  \sup_u E\left|m_{\mathcal E_r}(u)-m(u)
          -\sum_j a_j(u)E[\dot O_j\mid\mathcal E_r]\right|
                   &\le n^{o(1)}r^{-d-3/8}.                      \tag{614}
\end{split}
\]
One choice works for every \(n^\epsilon\le r\le n\) simultaneously, and for every pin y in (602) with \(E_{Q_t}^{y}\dot O_j\) in place of the conditional mean and bound \(n^{-d-3/8+o(1)}\) for fixed t. In particular for \(d=4\) the dimension at leading order is at most **21**. The estimate to any fixed higher accuracy uses its own larger family. It does not assert a convergent infinite operator expansion.

### 131.1. Subtraction at the output of every step

**PROVED.** The top construction of §§130.2–130.3 works through d. To see the only new point, [Taylor.value_hom and paint_value](_releases/OpenAI-YM-20261104/lean/YM/Labels/Jet.lean#L53) put one occurrence of \(J_j\) with exactly \(z^{j+2}\) in partConnection. In the iterated integrals, the local logarithm about 1 and the ordinary Taylor polynomial of h, orders add under multiplication. Thus the term at each order through d is a polynomial homogeneous in this weight. Global conjugation of the whole test shows invariance order by order. The number of factors is bounded in terms of d, edge sums and positions cost only \((1+|Y|+L)^{O_d(1)}\), and all required unscaled derivatives have the estimate (605) with the direction powers omitted. Passage to the fixed frame changes the cap by a constant depending on d. Subtract the constant and the section applied to these remaining coordinates v and take the primary \(\mathrm{scaled}(\tau_N)v\). This gives (607)–(608) with the same estimates. In applying chorus use \(d+3\le J(i)\), and restrict to levels at or above the reference level for d.

Let \(T_i v=x(\mathrm{entries}_i(v))\) in the actual calibrated family. By [Based](_releases/OpenAI-YM-20261104/lean/YM/Source/Insertion.lean#L87), \(T_N=1\) (identity map), the maps are linear and
\[
       |T_{i+1}v|_1\le c_{i+1}|T_i v|_1.
\]
Thus each is invertible, \(\|T_i^{-1}\|\le\prod_{k>i}c_k=n^{o(1)}\) up to N, and \(\mathrm{entries}_i(T_i^{-1}x)\) has remainder charge at most \(c_i|x^\circ|_1\). Denote this coefficient by \(D_i(x)\), and the **top** local function \([\mathrm{entries}_N(v)]_N\) by \(A(v)\). It is the unmasked section evaluated at the threshold-rescaled v by Based.encode. In particular \(\|A(v)\|_\infty\le n^{o(1)}|v|_1\). Exact transport gives
\[
      [D_i(x)]_i=(n/d_i)^d E[A(T_i^{-1}x)\mid U_i].                \tag{615}
\]

At the top subtract \(D_N(x(P_N))\) from the representation of h, where here \(P_N\) includes its scalar. Record the argument \(x(P_N)\) in a running sum v. The residual has **all** coordinates zero and charge \(w_N\le n^{o(1)}\). Suppose that at \(i+1\) the same is true with charge \(w_{i+1}\). Use just the regular and forced clauses of (609) in degree d. They give an exact blast, with factor \(l_i^d\), no lost constant, and
\[
               |x_i|_1\le\eta_i w_{i+1},\qquad
               w_{\rm out}\le\eta_i w_{i+1}.
\]
Now subtract \(D_i(x_i)\), and add \(T_i^{-1}x_i\) to v. The new residual has zero coordinates and
\[
    w_i\le (1+c_i)\eta_i w_{i+1},\qquad
    w_m\le n^{o(1)}(d_m/n)^{3/8}.                                \tag{616}
\]
Only \(\eta_i\le l_i^{-3/8}\) and the subpower product of \(1+c_i\) were used. This avoids assuming monotonicity of the column prices. The cost of subtraction is the sum of the costs by the concatenation argument of §130.4. By (615) the residual at m represents exactly \((n/d_m)^d E[h-A(v)\mid U_m]\). In particular \(|v|_1\le n^{o(1)}\) since each addition is at most \(n^{o(1)}\). Applying (611), (613) to \(h-A(v)\) and (612) proves the error in (614) for a stop tailored to r.

For a single choice, continue the subtractions down to a fixed late level \(m_0\) independent of r. At an earlier stop m in the calculation, the later additions to v are bounded in norm by \(n^{o(1)}(d_m/n)^{3/8}\), by (616). One needs an additional factor \((d_m/n)^d\) in their effect. For each such addition \(T_i^{-1}x_i\), \(i<m\), use
\[
                   |T_m T_i^{-1}x_i|_1\le
                       \left(\prod_{j=i+1}^{m} c_j\right)|x_i|_1.
\]
By (615), now at m, and (611) and Based.cap the first norm of its conditional mean given \(U_m\) is at most \(n^{o(1)}(d_m/n)^d |x_i|_1\). Sum over i. This proves the same bound for the one final v. Apply (613) once to the final difference. The assertion for any fixed t follows by the same intermediate wall as in (602), including for the section since its stencil stays inside that wall.

### 131.2. Size in physical units

**PROVED.** We need the effect of the terminal map, rather than just its inverse. Use [Run.books](_releases/OpenAI-YM-20261104/lean/YM/FullVolume/Cross.lean#L48), [Freight](_releases/OpenAI-YM-20261104/lean/YM/MergeProof/Marco.lean#L25), [Sung.clocks](_releases/OpenAI-YM-20261104/lean/YM/Extra/SOURCE_HISTORIES/Song.lean#L101) and [direction](_releases/OpenAI-YM-20261104/lean/YM/Bid/Loan.lean#L57). These refer to **the same entries** by Freight. Let \(q_i\) be the paid amount there on argument v, \(z_i=|(T_i v)^\circ|_1\). At the top \(q_N\le z_N\). All non-unit weights are at least four by the one-color argument. The map B in direction commutes with deletion of the unit. Therefore
\[
    z_i+q_i\le
      \left(2K(J(i+1))+2\right)l_i^{d-4}(z_{i+1}+q_{i+1}).         \tag{617}
\]
Indeed the two leading costs are each bounded by \(K(J(i+1))l_i^{d-4}z_{i+1}\), and the errors are at most \(l_i^{-3/8}(z_{i+1}+2q_{i+1})\) together. Iterating to the reference level gives \(|(\mathrm{terminal}\ v)^\circ|_1\le n^{d-4+o(1)}|v|_1\). But
\[
                A(v)=n^{-d} O(\mathrm{terminal}\ v).
\]
The unit is a constant by Based.unit_coord and the section unit. Center and use \(a=n^{-d}(\mathrm{terminal}\ v)^\circ\). This proves both claims of (614) without estimating a large scalar coefficient by a non-unit power. For the local representative keep \(\dot A(v)\), of cap \(n^{o(1)}\).

The choices of step outputs need not be measurable in u. To obtain the stated Borel choice, take deterministic uniform budgets for \(|v|_1\) and the errors just proved, enlarged by a factor two. Search a countable dense set in the fixed complex coefficient space for the first v satisfying these bounds for all integer r in range, using strict inequalities. The tests are Borel by (603), integration and continuity in v. There are only finitely many radii at each mesh. Such a v exists by the strict slack and continuity. The pin estimate is deduced afterwards. At \(d=4\), \(J_0\) is an antisymmetric array of two spacetime indices by radiality of its linear potential, hence six color vectors. Invariant bilinear pairings of two such vectors are multiples of the dot product. The three half-turns kill off-diagonal entries and rotations permuting the axes equalize the diagonal entries. The symmetric pairs of six indices number 21. This proves the dimension bound.

### 131.3. A sharp two-patch estimate in the ordinary field

**PROVED.** At any fixed positive physical separation with room for disjoint fixed buffers, the joint density of two such raw patches satisfies
\[
       \sup_{u,v}|m_{12}(u,v)-m_1(u)m_2(v)|\le n^{-8+o(1)}.         \tag{618}
\]
Indeed enclose each by its own fixed physical cube and condition on the exterior of the two open cubes including both walls. The two Wilson integrals are independent. Subtract the marginal densities before multiplying and use (602) twice. More generally for k fixed disjoint buffered patches, take the signed measure \(E\bigotimes_j(\delta_{U_{D_j}}-\mu_j)\), with \(\mu_j\) their individual laws. Its density has sup norm at most \(n^{-4k+o(1)}\) by the identical argument. The centering at every factor matters.

For two patches there is a more precise identity. With the two copies of (614) at \(d=4\),
\[
 m_{12}(u,v)-m_1(u)m_2(v)=
       \sum_{j,k}a_{1j}(u)a_{2k}(v)E[\dot O_{1j}\dot O_{2k}]
                            +O(n^{-8-3/8+o(1)}).                  \tag{619}
\]
Use conditional independence again, this time substituting the two pin estimates (614). Each approximating wall mean is bounded by (602) plus its error. Multiply, then integrate over the joint walls, which gives exactly the displayed two-point functions. The pairing is bilinear. This proof needs no separated-point return for higher d and no uniform bound on individual matrix elements.

At a nonzero separated connected two-point return of a fixed degree-four calibrated pair, choose D's containing its two stencils. The exponent in (618) cannot be improved. Indeed \(\|\dot O_j\|_\infty\le n^{4+o(1)}\) by the inverse bound of §131.1 at the reference level and the formula for A. Testing the density difference with the product of the two observables gives
\[
                \|m_{12}-m_1m_2\|_1\ge n^{-8-o(1)}
                                                                    \tag{620}
\]
along that return. Similarly the mean absolute response to the whole wall around one patch cannot be \(o(n^{-4-\delta})\) for any fixed \(\delta>0\) there, since the other patch's centered conditional density is bounded by (602). These lower bounds are conditional on the nonzero return. They do not assert its size at an unknown spacing. In (619) an arbitrarily adaptive bounded use of **all the links within each patch** is allowed by integration. No assertion about a pair of macroscopic boxes follows by replacing the two D's by their unions with many translates.


## 132. Arbitrary local products at every site, followed by addition

**PROVED.** Here is a use of (601) on an entire dense set of readings. Allow any fixed support radius K in lattice units. On a fixed bounded physical region of the observation side take M possible lattice centers, \(M\le C n^4\). Let J be centered of cap one depending on links at distance at least \(s n\) from the region with fixed \(s>0\). Use the closed linear span \(\mathcal V\) of functions of the form
\[
                       Q=\sum_x Q_x .
\]
At x allow **all** polynomials in the real quaternion coordinates of every link in its K-box, of degree at most \(p_n\) in each link, \(1\le p_n\), \(p_n\log\log n=o(\log n)\). No restriction on coefficients, and all overlaps are allowed. Then
\[
               \|\operatorname{Proj}_{\mathcal V} J\|_2
                    \le \sqrt M\, n^{-4+o(1)} .                    \tag{621}
\]
For a bounded observation volume this is \(n^{-2+o(1)}\). For a single shell of logarithmic thickness it is \(n^{-5/2+o(1)}\). One cannot prove it by merely summing small covariances of individual observables. The chosen representation of a unit-norm Q might have arbitrarily large cancellations.

### 132.1. A local polynomial bound at logarithmic coupling

**PROVED.** For a fixed number h of links and any exterior, the conditional law is bounded below by \(e^{-C_h}\) times product Haar **restricted** to a product of radius \(\delta=c_h/(1+\beta)\) balls about a maximum of the conditional density. The maximum is at least one and the log varies by at most \(C_h\) there by the argument of (603). For a polynomial q of degree p per link,
\[
   \|q\|_\infty^2
      \le \exp\{C_h(p+1)\log[(2+p)(2+\beta)]\}
                        E[|q|^2\mid\text{other links}].            \tag{622}
\]
Here q itself uses only the h links. To prove the deterministic comparison, rotate each center to the pole of its sphere. Write each rotated link as an ordered product of the three quaternion exponentials in the three unit imaginary directions. This is a regular chart at zero, and the three angles, allowed a full period, cover the sphere. For the latter fact, rotate the image of the third axis under the associated rotation back to the third axis using first a rotation about the first axis and then one about the second. The remaining rotation is about the third axis. The two quaternion lifts differ by a sign, absorbed by a shift of \(\pi\) in an angle. Near zero the Haar Jacobian is bounded below by a positive constant. A product angle cube of side \(c\delta\) fits in the balls.

In each angle the polynomial becomes a trigonometric polynomial of degree at most p. Multiply by the pth power of the circle variable, interpolate the resulting polynomial of degree at most \(2p\) at \(2p+1\) points on this small arc, one in the middle third of each equal subinterval. Every denominator factor is at least \(c'\delta/(2p+1)\) and each numerator factor at most two. The tensor product interpolation formula and Schwarz thus bound the squared supremum on the full angle torus by \([C_h(2p+1)/\delta]^{C_h(p+1)}\) times the average squared sampled value. Average the nodes independently over those middle thirds. The resulting average is at most the small-cube integral times \((3/(c\delta))^{3h}\), which is absorbed into the same bound. This proves (622). On the stated range its cost is \(n^{o(1)}\).

### 132.2. Control cancellation before using (601)

**PROVED.** Write \(\Delta_e\) for identity minus Haar averaging in link e alone. Color the region's links with a fixed number of colors so no two of a color appear in the same K-box or plaquette. Condition on all other colors. Links of one color are independent and Q is additive in these links. Total variance gives
\[
            \sum_e E\operatorname{Var}(Q\mid e^c)
                         \le C_K\operatorname{Var}(Q).
\]
For each fixed complement of e apply (622) in that one link to Q minus its Wilson conditional mean. Subtracting the Haar mean is the least-squares operation for Haar, so \(\int_e|\Delta_e Q|^2\) with Haar measure is bounded by \(n^{o(1)}\operatorname{Var}(Q\mid e^c)\). The function \(\Delta_e Q\) sees only the fixed enlarged box around e. For each e-value use (622) on these other local links, conditioning on the rest *except for e* in the following sense. One can first condition on the actual e as well, apply (622) to the function with its e-argument frozen at the prescribed value, and then average over everything. Its frozen value is just a parameter. Integrate it last against Haar. We obtain
\[
           \sum_e\|\Delta_e Q\|_{L^2(\text{product Haar})}^2
                         \le n^{o(1)}\operatorname{Var}(Q).       \tag{623}
\]
The two integrations in e here serve different purposes. No density comparison on the entire observation region has been made.

Expand the finite product of Haar averaging and complementary projections. Write \(Q_S\) for the term with complementary projections on exactly S. These terms are orthogonal in product Haar and are zero unless S fits some K-box. There are at most \(C_K M\) nonempty possibilities. Each nonconstant term is counted \(|S|\) times on the left of (623). Now (601), integrating against \(Q_S\) on its own Haar space, gives
\[
 |E[JQ]|\le n^{-4+o(1)}\sum_{S\ne\varnothing}\|Q_S\|_{L^1(\text{Haar})}
           \le \sqrt M\,n^{-4+o(1)}\sqrt{\operatorname{Var}(Q)} .
\]
This proves (621). The estimate persists if independent Gaussian errors are added to the meters and any such polynomial in local meters is used. Integrate the errors first, which gives a polynomial in the underlying local link readings of at most the corresponding fixed multiple of the degree, and use contraction of second norm. For the lists (547) the walk length and hence this multiple are fixed.

**Physical use.** Take \(J=f/B\) of §117 with the central support buffered from all observed annuli, or \(J=g/B\) with the annuli buffered from the right section and antipode. The local multiplication in (550), the original short traces, products of any fixed number of these at bounded mutual distances, and all spatial weightings of them together are included. Even the best joint **linear combination of this entire enlarged dictionary** loses the ordinary response. On a positive (535), (527) gives a lower bound independent of mesh for what can be recovered with unrestricted joint processing of the same noisy list. A nonlinear operation *after* spatial addition is not covered by (621).


## 133. A growing number of exact or noisy sums, with arbitrary joint decoding

**PROVED.** On the same common Wilson run, the loss of response in §§127–129 extends to a polynomially growing number of channels. There is a dimension-free estimate in terms of how much of the rows lies at each site. It uses the derivative of the Wilson equation, so it applies in particular to the **complete** score list of §120. Private links may overlap other walks.

Let \(Z_i=(16 b_*)^{-1}L_{e_i}t_{W_i}\) as in (547), with fixed bounds on length and multiplicity at each link in a bounded physical region. Write \(\mathcal O\) for **all links except the distinct \(e_i\)**. Thus \(\mathcal O\) can include many links used in the walks. Let A have orthonormal rows and columns \(a_i\). Set
\[
             k=\operatorname{rank} A,\qquad
             \ell_i=|a_i|^2,\qquad D_A=\sum_i\ell_i^2 .
\]
Dependent rows and changes of coordinates on the output have no effect on the available information. Put \(F=AZ,\ C=E FF^\top\). For \(0<\sigma\le1\), independent standard Gaussian errors N in the input list, and \(\gamma_V\) the centered Gaussian of covariance V,
\[
 \boxed{\displaystyle
 E\,{\rm TV}\left(\mathcal L(A(Z+\sigma N)\mid\mathcal O),
                       \gamma_{C+\sigma^2 I}\right)
        \le n^{o(1)}\sigma^{-2}\sqrt{D_A}.}                        \tag{624}
\]
If \(\lambda_{\min}(C)\ge n^{-o(1)}\), then **without any observation errors**
\[
     E\,{\rm TV}\left(\mathcal L(F\mid\mathcal O),\gamma_C\right)
                   \le n^{o(1)}\sqrt{D_A}.                         \tag{625}
\]
We will also give an intrinsic version for the complete exact list with the reserved placement of §126, including singular or ill-conditioned dictionaries, and an unconditional application to the elementary family (593). The \(n^{o(1)}\) convention in (625) includes the specified inverse eigenvalue bound. In all these statements one may take any fixed bounded physical observation volume, with no condition on the relative numbers of rows and sites other than what makes the bound useful.

### 133.1. Two local matrices on the ordinary field

**PROVED.** First, for **any** scalar local variables \(B_\alpha\) of cap at most \(n^{o(1)}\), fixed radius and bounded multiplicity in this region,
\[
              \sup_\alpha\sum_\delta
                   |\operatorname{Cov}(B_\alpha,B_\delta)|
                                      \le n^{o(1)} .               \tag{626}
\]
Indeed for each fixed \(\epsilon>0\) the neighbors within \(2n^\epsilon\) cost \(O(n^{4\epsilon+o(1)})\). Each dyadic shell of radius \(r\ge 2n^\epsilon\) up to order n costs \(n^{o(1)}\) by (601) applied to one variable against the other and the \(O(r^4)\) count. Further sites in the region cost \(n^{o(1)}\) together by using a fixed fraction of n. Let \(\epsilon\) decrease in the exponent bound. For matrix coefficients \(P_\alpha\) in any Euclidean matrix space it follows by expansion and \(2ab\le a^2+b^2\) that
\[
   E\left\|\sum_\alpha P_\alpha(B_\alpha-E B_\alpha)\right\|_{\rm HS}^2
                              \le n^{o(1)}\sum_\alpha\|P_\alpha\|_{\rm HS}^2 .
\]
Here HS is the square root of the sum of squared entries.

For the actual list put
\[
 \begin{split}
  S&=\sum_{i,j} a_i a_j^\top
        \frac{\nabla_{e_i}t_{W_i}\cdot\nabla_{e_i}Z_j}{16 b_*},\\
  M&=\sum_{i,j}a_i a_j^\top
        \sum_{e\notin\mathcal O}\nabla_e Z_i\cdot\nabla_e Z_j .
 \end{split}                                                       \tag{627}
\]
The sum over e denotes the omitted links, each once. The entries multiplying each outer product are local bounded polynomials of fixed degree and bounded derivatives at \(b_*=1+6\beta\), since the normalization divides the term linear in \(\beta\). Each i has a bounded number of neighbors j giving nonzero terms. Also S need not be symmetric. For any smooth test \(\phi\) with bounded derivatives through order two, integration in the indicated link gives
\[
    E[F\cdot\nabla\phi(F)\mid\mathcal O]
                =E[S:\nabla^2\phi(F)\mid\mathcal O],
        \qquad E S=C .                                             \tag{628}
\]
To see the full matrix equality, apply the individual coordinate identity \(E[F_p v(F)\mid\mathcal O]=\sum_q E[S_{pq}\partial_qv(F)\mid\mathcal O]\) to \(v(F)=F_q\). No derivative hits the conditioning. The sum of squared matrix coefficients for each of S,M is bounded by \(C_0\sum_i\ell_i^2\), using \(2\ell_i\ell_j\le\ell_i^2+\ell_j^2\). Thus
\[
              E\|S-C\|_{\rm HS}^2+
              E\|M-E M\|_{\rm HS}^2\le n^{o(1)}D_A .              \tag{629}
\]
All expectations of fluctuations are under the ordinary law. In particular there is no supremum over an exterior reweighting in this step.

### 133.2. Dimension-free normal comparison

**PROVED.** For a cap-one test \(\psi\) at each fixed exterior, compare the laws along
\[
           \sqrt t F+\sqrt{1-t}\,G+\sigma N',\quad 0\le t\le1,
\]
where \(G\sim\gamma_C\) and \(N'\) is standard in output space, mutually independent and independent of the links. Write \(\psi_t\) for the convolution with covariance \(V=(1-t)C+\sigma^2 I\). Differentiation of the Gaussian integral and (628) show that the derivative of the conditional expectation is
\[
               \tfrac12 E[(S-C):\nabla^2\psi_t(\sqrt tF)
                                           \mid\mathcal O].
\]
The factor \(1/\sqrt t\) from the first derivative cancels by the chain rule. For any real matrix B the directional pairing with this Hessian is bounded by
\[
   |B:\nabla^2\psi_t(x)|\le
                 \sqrt 2\,\|B\|_{\rm HS}/\lambda_{\min}(V).
\]
In fact the second derivative of the Gaussian density introduces the centered quadratic form of a standard normal with matrix \(V^{-1/2}B_{\rm sym}V^{-1/2}\). Diagonalizing, its second moment is twice the squared matrix norm by independence and variance two for a squared standard normal. This proof costs **no factor k**. Integrate from zero to one, take the conditional supremum and average. The result by (629) is (624). If \(\lambda_{\min}(C)=c>0\), \(\sigma^{-2}\) in (624) can be replaced by
\[
                              c^{-1}\log(1+c/\sigma^2).            \tag{630}
\]
Positive \(\sigma\) justifies the differentiation for bounded measurable tests. One may take the conditional supremum on a fixed countable class of finite unions of rational boxes by regularity.

### 133.3. Remove even extremely small smoothing

**PROVED.** Suppose \(c\ge n^{-o(1)}\). First \(E M\succeq n^{-o(1)}I\). Indeed for each unit vector v, (628) and Schwarz on the private gradients give
\[
  v^\top C v \le
   \left(E\sum_e\left|\sum_{i:e_i=e}
              (v\cdot a_i)\nabla_e t_{W_i}/(16 b_*)\right|^2\right)^{1/2}
                      (v^\top E M v)^{1/2}.
\]
The first factor is bounded by a numerical constant by row orthonormality, bounded length and multiplicity. Take a deterministic \(0<q\le1\), \(q\ge n^{-o(1)}\), with \(E M\succeq 4q I\). Cut off the law by a smooth weight \(\chi\) of \(\|M-E M\|_{\rm HS}^2/q^2\) between zero and one, one up to 1 and zero from 4 onwards. The average missing mass is at most \(n^{o(1)}D_A\) by (629). On the support, \(M\succeq 2q I\).

For completeness the cost of translating the remaining conditional law is polynomial in n, uniformly in the conditioning. For each unit direction v use the vector field on the omitted spheres
\[
                   W_e=\chi\,(\nabla_e F)^\top M^{-1}v ,
\]
extended by zero. Here \(\nabla_e F\) maps the tangent space to the output. For every smooth scalar test \(\phi\), \(\sum_e W_e\cdot\nabla_e(\phi(F))=\chi\,\partial_v\phi(F)\). Integration by parts bounds the mean of the latter by \(\|\phi\|_\infty\) times a polynomial in n. Explicitly there are \(O(n^4)\) relevant spheres. Each \(\nabla_e F\) and its first covariant derivatives have bounded norm by bounded incidence and \(|a_i|\le1\). Each \(\nabla_e M\) has bounded matrix norm in HS since only boundedly many other gradients vary. The derivative of \(\chi\) costs \(O(q^{-1})\), that of the inverse on the support \(O(q^{-2})\). The Wilson log derivative of one link costs \(6\beta\). Hence one can take \(C_1 n^4 (1+\beta)(1+q^{-2})\). The integration is on compact spheres with the true conditional Wilson density. For a translation of length h integrate the derivative against the translated test along the segment. Bounded smooth tests suffice for total variation of finite Borel measures by regularity and smooth approximation of compactly supported continuous tests.

Convolving by a Gaussian of standard deviation \(n^{-20}\) now costs \(O(n^{-14+o(1)})\) plus the missing mass since \(\sqrt{k}=O(n^2)\). For the comparing Gaussian it costs at most \(O(n^{-20}\sqrt{k/c})\) by its first directional density derivative. Use (630), with \(c\le C_2\) by (552), and absorb these errors into (625), using \(D_A\ge k^2/O(n^4)\) for \(k>0\). When \(D_A>1\) use the trivial TV bound. This proves (625). The integration by parts is used twice with different purposes. Removing noise never required a bound on inverse matrices on the deleted event.

### 133.4. Two exact lists where the covariance qualification can be removed

**PROVED, the complete reserved list.** Use §126 and normalize the k nonzero outputs by their **actual** covariance so that \(C=I\), discarding linear relations. For private link e write \(F_e\) for its group contribution to F. Put
\[
              \ell_e=E|F_e|^2,\qquad D=\sum_e\ell_e^2 .
\]
The groups are conditionally centered and independent given \(\mathcal O\), so \(\sum_e\ell_e=k\). The exact estimate (625) holds with D, regardless of linear dependencies within each group.

Here are the necessary uniform estimates under this normalization. Write \(F_e=L_e P_e\) with \(P_e\) a vector of local polynomials, incorporating \(1/(16b_*)\). Remove its Haar constant in e. The other variables in the group lie in a fixed box. On the fixed finite-dimensional polynomial space, the map \(P\mapsto L_e P\) on polynomials of zero e-Haar mean is injective, since \(L_eP=0\) implies zero e-gradient by integration against the positive conditional law for every fixed complement. Use a Haar orthonormal basis of this domain and one for the fixed larger-degree output space, which exists since the spherical gradients can be taken by infinitesimal rotations. The matrix is affine in \(\beta\). The determinant of its Gram matrix is a nonzero polynomial, bounded below by a positive constant for large \(\beta\) by its leading term. The other eigenvalues are bounded above by \(C(1+\beta)^2\). Thus the inverse on the range has at most polynomial cost. By (622) and equivalence of norms in this fixed dimension, the sup norms and first two derivatives of \(P_e,F_e\) are bounded by \(n^{o(1)}\sqrt{\ell_e}\). More precisely the same bound in a scalar direction v uses \((E|v\cdot F_e|^2)^{1/2}\). All fixed choices fit one common box and degree.

In (627) now take the matrices \(\sum_e\nabla_e P_e(\nabla_e F_e)^\top\) and \(\sum_e\nabla_e F_e(\nabla_e F_e)^\top\). Expand each local polynomial in the fixed bases. For each e the number of scalar functions is bounded and the matrix coefficients have squared HS sum at most \(n^{o(1)}\ell_e^2\), by the vector coefficient bounds just proved. Thus (629) holds with D. The first Schwarz factor in §133.3 is at most \(n^{o(1)}\) because \(\sum_e E|v\cdot F_e|^2=1\). For \(D\le1\), each \(\ell_e\le1\), so the derivative bounds in the translation argument change by at most \(n^{o(1)}\). This proves the assertion, including after whitening directions of extremely small variance.

**PROVED, all adjacent elementary readings.** For \(F=A R\) of (593) with orthonormal rows there is no covariance qualification either. A short way of seeing the required polynomial-in-\(\beta\) lower bound avoids a convergence rate in (597). Consider \(Q=\sum_x u_x R_x,\ \sum u_x^2=1\). At a 3-link l based at z the gradient uses just the four coefficients based at \(x=z,z-\hat1,z+\hat3,z-\hat1+\hat3\), up to the incidence convention. These are the 1-edges of the two 13 squares through l. For each such x, the opposite edge \((x+\hat2,1)\) of the measured 12 square occurs in **only its own** term of that gradient. In fact \(\nabla_l R_x\) differentiates only the log force from the 13 face containing both links. Its value, up to sign, is \(\beta\) times the mixed 3-link and 1-link Hessian of the 13 trace applied to the 1-link gradient of the 12 trace. Conditional on all other variables in product Haar, variation of the opposite edge gives that last gradient mean zero and covariance \(I_3/4\) in tangent coordinates. This follows because the trace as a function of one unit quaternion is a linear form with unit coefficient, rotated uniformly by the opposite edge. The mixed Hessian is the restriction of an orthogonal four-dimensional pairing to two three-planes, of squared HS norm at least two by intersection dimension. Consequently
\[
      \int|\nabla_l Q|^2\,d{\rm Haar}
                  \ge (\beta^2/2)\sum_{x\text{ incident as above}}u_x^2 .
\]
Cross terms vanish by the unique opposite edges. On a single sphere the derivative of this fixed-degree polynomial is bounded in Haar second norm by a fixed multiple of the Haar second norm of \(\Delta_l Q\), by finite dimensionality after removal of the constant. Sum over l and apply (623) at fixed degree. It gives \(\operatorname{Var} Q\ge n^{-o(1)}\), uniformly. The normalization of Z in (547) costs only another \(n^{o(1)}\). Apply (625), equivalently rescaling all outputs. This argument is independent of the Gaussian local limit used for fixed k in §129. It requires the common run for the fluctuation estimate (626).


## 134. How much of the ordinary shear can these observations see?

**PROVED on the inputs stated.** Let \(T=Z+\sigma_Z N\) be the noisy force list of (551), and use the annuli of §§117, 120, with the central support, the \(M_i\) walls and the outer right section and its antipode all avoiding the private links. They may use other links in \(\mathcal O\). Use centered real J of cap B in \(\mathcal O\), for instance \(f,H\) or \(g=E[f\mid\mathcal B]\). Then
\[
 \boxed{\displaystyle
      \|E[J\mid A T]\|_2^2
         \ \le\ 2 B^2 n^{o(1)}\sqrt{D_A}.}                        \tag{631}
\]
Indeed against a cap-one test of the observations, substitute the same centered Gaussian at every value of \(\mathcal O\) in (624). Its pairing with J vanishes. The error is bounded by twice B times the mean TV distance. Dualize and use the cap once more. The factor \(\sigma_Z^{-2}\) is \(n^{o(1)}\) at the logarithmic coupling. The same result holds with (625) and the variants in §133.4 at zero error. No limit of the conditional measures is being presumed. In particular it is possible for J to depend on the mesh.

If one sees \(U\in\mathcal O\) as well as \(A T\), the gain in squared prediction over U alone is at most \(8B^2 n^{o(1)}\sqrt{D_A}\). Apply the same proof to \(J-E[J\mid U]\) against tests depending on U too and use orthogonal projection. Here A is fixed before sampling. For example U can include any raw patch of §130 omitting the private links. Its own squared prediction of a separated J is at most \(B^2 n^{-4+o(1)}\) by (601) and integration. Several deterministic separated patches can also be handled. If their centers are at least r apart and the support of J is at least r from them, replace each successively by its independent marginal. The TV cost is at most their count times \(n^{o(1)}r^{-4}\) for \(n^\epsilon\le r\le n\), by (601) and contraction under taking marginals. This is a bound on a **joint** observation, with no restriction on how the pieces are combined.

For an observation region with M entries, rows spread so that \(\max_i\ell_i\le C k/M\) have \(D_A\le C k^2/M\). Equations (527), (535), (555) and (631) yield the following comparison on any positive return. Fix \(\delta>0\).

* On one annulus of width \(w=\lceil A_0\log(2+n)\rceil\) with sufficiently large \(A_0\), \(v_{\rm out}\ge E g^2\), and \(E|E[f\mid T]|^2\ge v_{\rm out}-2e\). One may choose \(M\asymp_b n^3 w\) entries by retaining the bounded local lists at all faces. With \(k\le n^{3/2-\delta}\) spread sums the measured square is at most \(B^2 n^{-\delta+o(1)}\). This includes exact elementary scores with the same spread, without asserting their full list has the same recovery property.
* Fill a fixed physical collar with the consecutive annuli so \(M\asymp_b n^4\). One has \(E[Hg]=E g^2\) and \(E\operatorname{Var}(H\mid T)=O_b((1+\log n)^2/n^2)\). Yet with \(k\le n^{2-\delta}\) spread sums of these same readings, the squared prediction of H, of f and of g is each at most \(B^2 n^{-\delta+o(1)}\). For the exact reserved placement use the analogous condition on group energies \(\ell_e\) with M the number of active groups. The complete exact list has at least the noisy list's recovery by independent randomization.

In the first use of (527), its upper index may just be the outer wall of one annulus and the plane used in g can be farther than that wall. In both uses take the bounded f of §§117, 121 with the physical return hypotheses there, including (142) when needed. The degree bounds and site counts depend on the fixed geometry. Neither the exponent nor the TV proof contains an order of limits sending the physical distance to zero.

**PROVED, a different class with no spread restriction.** Even for the unrestricted noisy list of §120, the projection of a centered, physically separated cap-one J on **all global polynomials of total degree at most three** in T has norm at most \(\sqrt M n^{-4+o(1)}\). For a real polynomial Q of second norm one, write its quadratic and cubic coefficients as symmetric tensors \(B_2,B_3\) in the expansions \(\langle B_j,T^{\otimes j}\rangle\). Then
\[
          \|B_j\|_{\rm HS}^2\le (j!\,\sigma_Z^{2j})^{-1},
                                    \qquad j=2,3.                 \tag{632}
\]
Indeed condition on Z, project on degree j in the independent standard Gaussian using the generating function \(\exp(s\cdot N-|s|^2/2)\), and then average the coefficients over Z. The mean coefficients are \(\sigma_Z^j E[\nabla^j Q(T)]/j!\), by Gaussian integration by parts. Their squared HS norm times \(j!\) is bounded by one by orthogonality and Jensen. To see the normalization, the expectation of the product of two generating functions is \(\exp(s\cdot t)\), giving squared norm \(j!\) on symmetric tensors. At degree two the derivative of the cubic contributes nothing since \(E T=0\), proving (632).

A term with an isolated occurrence in the fixed-radius overlap graph vanishes against J by conditioning out that link and its independent error as in §120.3. At orders two and three every surviving tuple therefore fits a **single** fixed-radius box, and there are \(O(M)\) of them counting multiplicity. Average the errors first. Each such local polynomial has cap \(O(1)\) at these degrees and hence pairing at most \(n^{-4+o(1)}\) by (601). Use (632) and Schwarz. This proves the claim including all quadratic and cubic interactions at arbitrary mutual distances. At order four the graph can have two disjoint nonsingleton components. The mean of a single force at fixed outside links no longer removes them.

**FAILED for VT.** The estimates do not bound a general joint decoder of the dense list. Indeed the positive-return calculation shows it cannot be discarded. Nor do they show that information confined to a smaller number of locations stays small when the locations can occupy a growing connected set. Equations (618)–(620) locate the physical two-point function inside the microscopic density, with the engineering powers accounted for. Those powers are canceled again by the physical normalization. They supply no decrease of the dimensionless returned coefficient as b increases. No bound on the full calibrated prediction below the threshold in [2745 §3](drafts/push/2745.md#L165) at even one crossover spacing has been obtained.

**GUESS for the next attack.** At fourth order in the noisy equations integrate the private links of the two isolated pairs before doing any absolute-value sum. The object to estimate is the matrix of changes of the ordinary pair-of-pairs moment under the central signed weight, with the product of the two ordinary means removed. The HS cost after removing the lower Gaussian components is the relevant one. For pairs separated by a fixed *physical* distance and away from the weight, the two centered local factors already cost \(n^{-8+o(1)}\) together by (602) under two disjoint shields, even against an additional bounded weight outside both. The missing range has separation tending to infinity in lattice units and to zero in physical units. Applying (601) to just one factor at that separation loses the distance to the central weight. Applying (607) jointly pays for a connected cover across the two pairs. A direct two-mark descent up to their first common scale would address this loss. The one-mark estimates here do not justify taking a product of two pushed densities.


## 135. Back to (44) itself. One direction for each shear and one local bit

**PROVED on §§130–131 and the lift identification of §19.2.** An additional symmetry reduction makes the local calculation relevant even to the optimized, pinned **operator**, before taking either field limit. Let D now be the links of a fixed lattice cube centered on the insertion, large enough for the native degree-four stencil, with every internal link included. Write \(F=F_X\) for one real equivariant native shear of §19.2, without \(b^4\). Use either
\[
                   X=J_{01}\quad\hbox{or}\quad
                   X=(J_{00}-J_{11})/2 .
\]
Permutations give the six off-diagonal and a spanning family of diagonal differences. Use the signed-permutation subgroup generated by all sign flips, the swap of 0 and 1, and the swap of 2 and 3. For the first shear the character is the product of the first two signs, both swaps acting evenly. For the second it is odd on just the first swap. Write \(\Pi\) for the corresponding signed averaging projection on functions of the patch. Constants are killed. We use the same character on labels.

**PROVED.** Each of these character spaces in the degree-four labels has dimension one. Among the dot products of §131.2 the first sign parity permits just
\[
                 F_{02}^{\rm jet}\cdot F_{12}^{\rm jet},\qquad
                 F_{03}^{\rm jet}\cdot F_{13}^{\rm jet},
\]
where the superscript denotes the antisymmetric jet coordinates, unrelated to the lattice symbol F. The swaps select their sum. For the second character only the six squared lengths survive the sign projection. The odd swap removes the 01 and 23 squares, and the even swap leaves precisely the difference of the 02,03 sum and the 12,13 sum. The action used here is the tensor action on the linear potential by [Labels/Jet](_releases/OpenAI-YM-20261104/lean/YM/Labels/Jet.lean#L100). The same projection passes to the exact stencils by [Source/Construction, rotated](_releases/OpenAI-YM-20261104/lean/YM/Source/Construction.lean#L87). A nonzero equivariant raw lift of the indicated shear spans that line. We assume this choice, which in particular is forced to be nonzero on a nonzero return. The argument is on the pre-quotient frame, without counting physical states.

For every real Borel q on D with \(\Pi q=q\), \(|q|\le1\), there is therefore a real number \(\alpha(q)\) such that, for any smaller concentric wall at **fixed physical radius** \(t>0\),
\[
 \begin{split}
   |\alpha(q)|&\le n^{-4+o(1)},\\
   \sup_y|E_{Q_t}^y[q-\alpha(q) F]|&\le n^{-4-3/8+o(1)} .         \tag{633}
 \end{split}
\]
Here the wall surrounds D and can be chosen inside the two cuts. Integrate (614) at \(d=4\) against q and project the result, rotating both the observable and the inner wall value. The bounds hold at every rotated wall value. The wall law of the full pin need have no symmetry. Take real parts if needed. The coefficient is independent of the wall and of the two state preparations. Conditioning inside this inner wall and using Schwarz on the two cuts proves
\[
            \sup_\eta \mathfrak r_\eta(q-\alpha(q)F)
                                      \le n^{-4-3/8+o(1)} .         \tag{634}
\]
In fact the bound holds for the conditional mean given both cuts and the entire exterior, before taking the two marginal norms. This addresses the bias of arbitrary normalized inputs for the **difference**. Only the leading scalar response remains exposed to that bias.

### 135.1. Calibration by a separate distance

**PROVED.** On the ordinary torus fix another copy \(F'\), with the desired reflection sign, a fixed physical distance away. Assume a separated reference return with \(|E FF'|\ge c>0\) on the selected tail. This need not be the distance where one wants the gap estimate. Define the directly measured number
\[
                    a(q)=\frac{E[q F']}{E[F F']}.                 \tag{635}
\]
In the numerator and denominator one may integrate out a little cube around \(F'\), disjoint from the inner wall around F. Its prediction is uniformly bounded by (142) on those inputs. Even \(n^{o(1)}\) suffices and follows by multiplying (602) by the \(n^{4+o(1)}\) native cap and integrating, since the ordinary mean vanishes. Apply (633) to see \(|a(q)-\alpha(q)|\le n^{-4-3/8+o(1)}\). By the same inner cap for F, (633)–(634) hold with \(a(q)\). This proof uses **no** comparison of the two experiments' pin laws.

There is a one-bit choice. For \(L=\|F\|_\infty\), \(0\le s\le L\), use
\[
        q_s={\bf1}_{F>s}-{\bf1}_{F<-s}.
\]
The zero output may be replaced by an independent fair sign and integrated with the insertion, giving just one binary output per draw. All \(q_s\) have the required character, and \(\int_0^L q_s\,ds=F\) pointwise. Thus \(\int_0^L a(q_s)\,ds=1\). Choose s by the **reference** pair only with \(a(q_s)\ge 1/(2L)\). This is possible by averaging, and \(L\le n^{4+o(1)}\). With \(a_s=a(q_s)\),
\[
 \boxed{\displaystyle
      \sup_\eta\mathfrak r_\eta(F-q_s/a_s)
                      \le n^{-3/8+o(1)} .}                        \tag{636}
\]
In particular this much is lost at most in **any ordinary pin moment norm of order at least one**, even the supremum. The bound is simultaneous for pin-dependent, mesh-dependent unit preparations. The same choice works for any fixed target spacing b after the field limits in the stated order. At most two threshold calibrations per mesh and period suffice for the whole real traceless tensor by coordinate permutations and a fixed linear basis, assuming the two nonzero reference returns. The fixed-dimensional polarization coefficients are bounded. The bit uses a cutoff-dependent threshold and a small signed normalization. Its numerical estimation could require many samples. Equation (636) has no sampling step and gives no favorable sign of the two-slice integral.

## 136. Which ordinary exceptional events can actually be removed from the calibrated field?

**PROVED on the common inputs.** There is an absolute-cost improvement when estimating a *relative change* of a shear. It removes every exceptional event of a certain size in the actual local Wilson experiment. This is not an event in the entire outside pin.

Keep D and F of §135 fixed in lattice units and character, respectively. Let \(a=b_N\asymp\log n,\ u=\log\log a,\ H=\exp(u^2),\ \tau=H/\sqrt a\). Here H denotes the calendar monitor. As in R1 include order, power and support exponent among the constants in the stage price, so they are at most \(C\log u\) eventually. Call D dirty if any plaquette internal to it flags at the top threshold. For **any** Borel multiplier W of cap one on D invariant under the subgroup of §135, including ones changing with the mesh and period, and every fixed \(A>0\),
\[
 \boxed{\displaystyle
  \sup_\eta\mathfrak r_\eta(FW{\bf1}_{\rm dirty})
       \le C_A(1+\beta_N)^{-A}.}                                  \tag{637}
\]
There is a \(C_D<\infty\) such that the same bound holds for \(F W\) when W is supported on an ordinary local event of probability at most
\[
                                 \exp(-C_D H^2).                   \tag{638}
\]
In particular every inverse power of n qualifies eventually. The bounds also hold for the inner-wall sup of the signed mean. They are uniform among the specified multipliers. Equivalently one may project an arbitrary cap-one multiplier times F onto the character, enlarging the exceptional set by its finite orbit. The projection is essential in the estimate below.

### 136.1. Retain the relative normalization

**PROVED.** First improve one bound in §131.1. For an arbitrary top entry of primary size x and remainder charge w, the final top argument v there satisfies
\[
                              |v|_1\le C(1+c_N)(x+w).              \tag{639}
\]
Indeed the initial residual costs \(w+c_N x\). The later increment associated to \(i<N\) costs at most this times
\[
     \left(\prod_{j=i+1}^N c_j\right)
                       \eta_i\prod_{k=i+1}^{N-1}(1+c_k)\eta_k .
\]
Group these as \(c_N\eta_{N-1}\) and the factors \(c_j(1+c_j)\eta_{j-1}\), \(i+1\le j<N\). At sufficiently late levels each is at most \(l_{j-1}^{-1/4}\) with the corresponding index. This follows from \(\eta_{j-1}\le l_{j-1}^{-3/8}\), \(c_j\le l_{j-1}^{o(1)}\) by logCost, and \(l_{j-1}\to\infty\). Sum the resulting geometric majorant. The fixed stopping floor can be chosen this late. In particular \(1+c_N\le a^{O(1)}\) by R1. The error of the comparison of the initial function with \(A(v)\) at a fixed physical wall remains \(n^{-4-3/8+o(1)}\) for top bounds and caps \(n^{o(1)}\), by the same (611)–(616). The proof applies to any such top-local entry. The raw conditional density construction was only used to obtain an entry in §130.

Let e be a fixed real nonzero vector on the character line. Both terminal and its inverse preserve the line by Based.orients. Hence with a nonzero real scalar \(t_N\) (period dependence understood) the exact shear is
\[
           F=n^4 t_N A(e),\qquad |t_N|\le n^{o(1)},\qquad
                    \|A(e)\|_\infty\le C\tau^{-2}.                \tag{640}
\]
Use the real structure of the section and terminal. This identity is for a fixed equivariant choice of lift. The value of \(t_N\) need not be known. If an observation \(A(e)W\) is approximated by \(A(v)\) with error as above, project the approximation onto the character. Then \(\Pi v=\gamma e\) with \(|\gamma|\le C|v|_1\). Multiplication by \(n^4t_N\) now gives \(\gamma F\), **exactly**. The factor \(t_N\) cancels in the relative main term. In the error it costs only \(n^{o(1)}\). We use (142) for the uniform inner-wall bound on F here. A bound \(n^{o(1)}\) alone would not justify keeping an inverse power of the bare coupling in (637).

### 136.2. The two kinds of smallness

**PROVED.** For the dirty part first average over gauges supported on the patch vertices if necessary, which preserves the dirty event and the distant pairing. Use a fixed enlarged Y containing D and the origin. The whole observable \(A(e)W{\bf1}_{\rm dirty}\) is zero on healthy Y, so take zero primary and zero regular entry. In (607) use this observable itself as bracket and the same stock addresses. The density identity needs no derivatives. The charge in (608) is at most
\[
              C_D\tau^{-2}\exp(a_{\rm supp}\nu(Y))
                             |Y|\sqrt{\omega_N}\exp(|Y|\omega_N),
\]
where \(a_{\rm supp}\) is the support exponent. This decays faster than every inverse power of a since \(H^{1/5}/\log a\to\infty\). Apply (639)–(640) and Schwarz as in (634). This proves (637). In particular no estimate of the ordinary probability of the dirty set was used.

For the remaining part we need a lower bound on the marginal density at clean configurations, with normalized Haar as reference. For fixed D,
\[
        \inf_{u_D:\ D\ {\rm clean}} m(u_D)\ge\exp(-C'_D H^2).        \tag{641}
\]
To prove it, enlarge D by two layers of sites. The probability that all plaquettes in that enlarged box are below the threshold is at least \(1/2\) eventually, by the one-face consequence of (91), §125. On any such field one can bring all its links within \(C_D\tau\) of identity by vertex gauges. Use the rooted tree gauge and fill each short closed loop by boundedly many squares in the box, as in §125. The same holds for the specified clean \(u_D\) on its own solid box. Thus for each of the good full fields, there are site gauges of the enlarged box which put the adjacent exterior links in a position such that inserting \(u_D\) gives chord at most \(C_D\tau\) on every face meeting D. Indeed take the first tree gauge and then undo the second one on the D vertices, extending that inverse by identity elsewhere. The assertion remains valid with a larger constant on a product of radius-\(\tau\) balls about the gauges. Its gauge Haar mass is at least \(c_D\tau^{C_D''}\). The denominator in (603) is bounded by the exponential with every trace at its maximum. The numerator on these gauges is at least that exponential times \(\exp(-C_D'''\beta_N\tau^2)\), by \(1-\Re U_P=|1-U_P|^2/2\) in the quaternion convention, with a fixed conversion of chords if needed. Average (603) on the ordinary full field and independent Haar gauges, which preserves the field law. This proves (641), absorbing the ball cost since \(|\log\tau|=O(\log a)=o(H^2)\).

Let W vanish outside an event as in (638) and restrict to clean D. By (641) the supporting set in product Haar has mass at most \(\exp(-(C_D-C'_D)H^2)\). Apply (603)–(608) to the **integral** against \(A(e)W{\bf1}_{\rm clean}\) on this set. For fixed D and Y the log of the cost per unit Haar volume, including \(\tau^{-2}\), is \(o(H^2)\). In detail (605) costs \(O_D((q+1)(\log a+\log(2+q)+p))\) in log with \(q,p\) the order and power, section and coefficient conversion add \(O_D(1+\log a+\log c_N)\), and the mass adds \(a_{\rm supp}\nu(Y)\). The forced factor in (608) is bounded. These are all \(o(H^2)\) on the chosen prices. The integrations can be done before entering any step, since (603)–(607) are linear in the smoothed observation and the caps bound absolute derivatives. Thus the top charge and coordinates are at most \(e^{-H^2}\) on increasing \(C_D\) by two beyond \(C'_D\). Gauge averaging of the smoothed function and finite character averaging preserve the bounds by the same calculation, or one may average (604) after the integration. Another application of (639)–(640) proves the clean part. Together with (637) this proves (638).

**Scope.** The signed bound applies to the insertion after changing it even on adversarial **local** rare configurations. It does not estimate a pin event selected on a wall of diameter proportional to n. In particular it does not say that a normalized state cannot concentrate there. The finite p sufficient implication in §47.3, (231)–(232), still carries its shell and two-slot costs. The outstanding physical estimate is a bound on the leading returned shear after integrating a whole macroscopic observation region, at a coupling of order one. The results here locate and limit some possible contributions to that estimate without paying it.


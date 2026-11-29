# Check of gap-carry-ca2d-astra62.md (row 1762), FINISH row 1772

Checker: Claude Opus 5.5 (row 1772, gap-carry-ca2d-astra62-check-opus).
Author of the checked note: gpt-6.2-astra max (row 1762), author only, hand arguments.
This check is a different model on the same hand arguments. It is not a compute or Lean check.

## Plan

1. Read library/ladders/CARRY.md, row 1758 (gap-carry-ca2c-astra62.md), check 1760.
2. Read row 1762 in full.
3. Rule on each section in the order the brief names:
   S1 old wall and inverse rows; S2 exact derivative on the free-box tower and transfer;
   S3 nonzero read among the squares of one component; S4 shell exit and continuation;
   S5 displacement price (7) and the order of its constant; S6 rarity against certificate (3)
   of row 1758 under the structural mass bound; S7 Ladder update against the body.
4. Use library/sa-index/ for cited account lines. Fetch bounded raw ranges only where a verdict needs them.
5. Apply the corrections of check 1760 where they bear.
6. End with one RESULT line.

## Steps
- Step 1. Synced the checkout (local branch `lead-wmix` tracks `origin/claude/ym4d-hard-route`; head `89ed7f1b2`). Read in full: `ladders/CARRY.md`, row 1758, check 1760, row 1762 (167 lines).
- Step 2. Sources. The index (`sa-index/`) does not cover the III and Y line ranges this check needs. I fetched four raw files into a new empty scratch directory under /private/tmp/claude-501/, outside the clone: Y (`YM4_1400.tex` at `2bc0658f91d2`, 136637 lines), III and I (`theorem_0_complete_account_raw_{III,I}.tex` at `31a47c543775`), O (`YM4_sketch_500.tex` at `31a47c543775`). I read only bounded ranges:
  III 11958-11975, 12040-12058, 12360-12380, 17395-17420, 17455-17470, 17620-17672, 18410-18432, 34125-34185, 34425-34470, 34500-34540, 51150-51158, the line III 18397 (by search), and the definition of $A^\sharp$ at III 12142; O 17410-17428; Y 71300-71358, 71538-71552, 75676-75684.
  Repo inputs read in part: `flat-port.md` (row 95) §§8.2, 12 and its check `gates/flat-port-gate.md` (row 99, verdict table).
- Step 3. Rederived by hand, no computation and no Lean: the minimiser formula (2); the discrete harmonicity of $F$; identity (3); the exactness and coefficient norm of $D_c$; the exponent count behind (6); the class-angle argument; the arithmetic of (7); the disc estimate behind the rarity claim.

## Ranges not read by this check

Y 63753 (nest), Y 63959, Y 65020, Y 65588, Y 75843, Y 75910, Y 75962, Y 130224, Y 130310, Y 130338, Y 134875; O 8167, 9607, 9639, 9658, 17317, 17585 beyond one line; III 11811, 11939, 41260, 53446; I 49495; rows 85 and 88 beyond their titles, `geo-4.md`, `meet-6c.md`, `ref-chart.md`, CMP 122. Where a verdict leans on one of these, I say so and mark it UNVERIFIED.

## S1. The old wall and the inverse rows (row lines 15-33)

**CITED, partly verified.** Y 71312-71320: a determining row of level $i<m$ has both ends in $Y$; a row of level $i\ge h+2$, $h=m_\flat$, has an end outside $Z''_i(X)$ and cannot reach $Z''_{h+1}(X)$; for the early separations this uses $7a_{i-1}>L^i$. With the row's cells, $Z''_i\supset H_{i-1}^{[10a_{i-1}+3a_i]}$, so the separation from $Z''_{i-1}=H_{i-1}^{[3a_{i-1}]}$ is at least $7a_{i-1}$, and $7MRL^{i-1}>L^i$ once $7MR>L$. The square has its four vertices at about $8a_t$ from $H_t$. So they are outside $Z''_t=H_t^{[3a_t]}$ and inside $H_{t+1}\subset Z''_{t+1}$. With $h=b$ and $t=b+2$ the rows miss the inner cutoff. The claim that all four rows are level-$t$ determining rows on $\mathbb B_0$ is consistent with these lines. The nest itself (Y 63753) is UNVERIFIED by me.

**PROVED (rederived).** On a commuting branch the middle bond enters the coarse row with weight $L^{-3}$: it lies on $L$ of the $L^4$ parallel paths. Solving $u=L^3(w-N(z))$ makes the physical row equal to its target $w$. So shared targets give $P_A=P_B$ and a zero price. On the shell exit the row value is $V'_cV_{0,s}(c)$, with $V_0=M_{\mathbf B''}(\tilde U_0)|_{\mathbb B_0}$ (Y 71548, [2.10]). With $V'$ common, the Cartan loop difference is the difference of the two basic-field circulations. A site gauge cancels on a closed abelian loop.

**Scope note.** On the shell exit central integration consumes the old box field (Y 75679-75683). So the strip input $x$ at level $j$ is no longer a coordinate of the final label. The four inputs $\pm ax,\pm x$ are a requirement taken from row 1758, not a coordinate the final chart supplies. The row says this later (line 156).

**Verdict: HOLDS.**

## S2. The exact derivative on the free-box tower and its transfer (lines 35-76)

**PROVED (rederived): formula (2).** Write $a=B_sp+Z_sy$. Minimising $\|da\|_2^2$ gives $y=-(Z_s^\top d^\top dZ_s)^{-1}Z_s^\top d^\top dB_sp$. The Gram matrix is invertible since $dZ_s$ is injective on the chosen complement. The read $l_{s,z}$ is a coarse circulation of a linearised average. Linear averaging maps a fine gradient to a coarse gradient, so $l_{s,z}$ kills $\ker d$ deep in $P$. So $b_z$ does not depend on the lift or the complement.

**PROVED (rederived): harmonicity and (3).** $\operatorname{Re}(u+iv)^5$ is harmonic. Its centred $\eta$-Laplacian is $\tfrac{\eta^2}{12}(\partial_u^4+\partial_v^4)F=\tfrac{\eta^2}{12}\cdot240u=20\eta^2u$. The cubic gives $-\tfrac{10}{3}\eta^2\cdot6u=-20\eta^2u$. So $F$ is exactly $\eta_A$-harmonic, and $a_1=\eta_AF$ solves the discrete Maxwell equation. It is divergence-free since $a_1$ does not depend on $x_1$. The normalised curl is $-\partial_uF$ plus lower degree. A nonnegative kernel of sum one keeps the leading quartic $-5\operatorname{Re}(u+iv)^4$ and commutes with $\Delta_{\eta_A}$. For a quartic $w$, $\Delta_\eta w=\Delta w+\tfrac{\eta^2}{12}\sum_i\partial_i^4w$ exactly. From $\Delta_{\eta_A}w=0$ one gets $\Delta_{\eta_B}w=\tfrac{\eta_B^2-\eta_A^2}{12}(-240)=20(\eta_A^2-\eta_B^2)$. This is (3). The kernel claim (mean of flux sums through translated $L\times L$ squares) follows because translated connector paths cancel between adjacent rows. That is the content of row 143 Lemma E, which I did not reread.

**Transfer (4): PROVED given its repo inputs.** It rests on row 95 (flat port, check 99: all sections ADVANCE), on row 85 (35) (which has a check file), and on the clearance $D\ge cMR-O_L(M)$ from `geo-4.md` and `meet-6c.md` (UNVERIFIED by me). One order point I checked: `flat-port.md` §12 makes every rate a function of $L$ and fixed exponents. Its $M$ is an internal walk size, not the source box size. So "$\sigma$ before $M$" is not circular, and $\sigma cM>8\log L$ is a valid choice. The required size is $o(h^2\eta_A^2)=o(L^{-6R})$, and $e^{-\sigma cMR}<L^{-8R}$ gives it.

**Verdict: HOLDS.** (2) and (3) are exact. (4) holds on the cited repo inputs. The row should name the clearance source as an input of (4), next to row 95.

## S3. The nonzero read among the squares of one component (lines 78-111)

**PROVED (rederived): the sites.** $z_c$ is the corner of the positive 1- and 2-faces of $O_t$. It is at $8.5MR$ level-$t$ units from the centre. A site $z_c+h(-j_0,0,k_0,0)$ with $(\alpha,\beta)=(1,2)$ has $z,z+e_1$ on the old side and $z+e_2,z+e_1+e_2$ across the 2-face. The same holds with the roles of 1 and 2 swapped on the third list. So each square has two old vertices, as claimed. The count $21\cdot41+21=882$ is right. All sites are within $O(MRh)$ top units of the centre of $P$, and $MRh\to0$.

**PROVED (rederived): $D_c$.** $D_c$ is a fixed linear combination of the samples on (5). It is exact on every polynomial of degree at most 20 in each variable used, so $D_cw_A^F=20(\eta_A^2-\eta_B^2)$. Its coefficient norm is $O(h^{-2})$, because $(\ell(\varepsilon)+\ell(-\varepsilon)-2\ell(0))/\varepsilon^2$ stays bounded for every Lagrange basis polynomial $\ell$.

**PROVED (rederived): the B error.** Deep in $P$ the B minimiser satisfies $d^*da_B=0$. With $d^2=0$ each curl component is $\Delta_{\eta_B}$-harmonic. The Caccioppoli step on cubes a fixed top-unit distance apart, 21 times, then $\ell^2(\eta^4)\to\ell^\infty$, gives $\sup|\nabla^{21}w_B|\le CP_R\eta_B^{-4}$. The $L^2$ input $\|da_B\|\le P_R\eta_B^{-2}$ follows from the feasible lift. Interpolation error then gives $|D_cw_B|\le CP_R\eta_B^{-6}h^{21}$. With $m=2R+2$, $t=R+4$, $h=L^{2-R}$ the $L^R$ exponents are $-9$ against $-4$. So $D_cw_B=o(\eta_A^2)$.

**PROVED (rederived): (6).** $|D_c(w_B-w_A)|\le Ch^{-2}\max_{\mathcal S}|w_B-w_A|$. Also $D_c(w_B-w_A)=-20(\eta_A^2-\eta_B^2)+o(\eta_A^2)$ by (3), (4) and the B error. So $\max_{\mathcal S}|w_B-w_A|\ge ch^2(\eta_A^2-\eta_B^2)$, and $b_z=h^2(w_B-w_A)$ gives (6).

**PROVED (rederived): slope and class angle.** $r_*\ne0$ because $r_*p\ne0$. Moving only $e_*$ by $\lambda/r_*(e_*)$ gives slope $+1$. For the class angle: with $T_1=4(1+|w_A|+|w_B|)$ both runs have negative slopes at $T_1$ and $2T_1$. The difference of slopes is affine in $T$ and nonzero at $T=0$, so it is nonzero at one of $T_1,2T_1$. Two negative slopes of different size give different class angles for small positive parameter.

**Is the derivative really nonzero?** Yes, on the inputs of (4). It is a first derivative at the flat exterior along one exterior ray (the quintic ray, or one chart coordinate). The analytic maps then differ for small nonzero parameter at fixed mesh.

**At which read?** At an unevaluated site $z_*\in\mathcal S$. The read is the level-$t$ circulation of the basic-field shell map $V_{0,s}=M_{\mathbf B''}(\tilde U_{0,s})$ on $\mathbb B_0$. The row says it did not evaluate $z_*$ as an integer tuple.

**Is that read a filed read on a common admitted terminal label?** Not shown. The row says so (line 156, GUESSED). This check adds one fact that the row's wording hides. The squares are "mixed plaquettes on its old wall" only for the label *before* the operation at $m$. After the drop-out, O 17421-17427 sets $\Omega_l\cap X=\Lambda_l\cap X=X\setminus Z''_l(X)$ for $b<l\le m$ (with $l<m$ for $\Lambda$) and $S_l\cap X=\emptyset$. The four vertices are outside $Z''_t$, about $5a_t$ from $\partial Z''_t$. So in the final label every square of (5) lies inside $\Omega_t\cap\Lambda_t\cap X$. None of them is on a level-$t$ wall of the final label. A filed read of (6) must then come from the *stored* old strip factor of level $t$, which central integration has put inside the box density. The row names this route in line 156 and leaves it GUESSED. The label is also not shown to be aligned (S6).

**Verdict: HOLDS AFTER CORRECTION.** The nonzero derivative (6) holds on the inputs of (4). Correction: line 11 and the section title should say that the 882 squares are old-wall squares of the pre-operation label, and that after the drop-out they lie in $\Omega_t\cap\Lambda_t$ of the final label. The phrase "A late shell exit retains the four targets" in line 11 conflicts with S1, where the shell exit is the mechanism that *removes* shared targets. It should say "retains the four rows on $\mathbb B_0$".

## S4. The proposed shell exit and its continuation (lines 114-128)

**CITED, verified.** O 17417-17427 (drop-out): some test fails after $n\le\mathsf N_t$ stages; $X$ stays in $Z_t$; $\Omega_l\cap X=X\setminus Z''_l$ for $t_\flat<l\le t_\flat+n$; $\Lambda_l\cap X$ the same and $S_l\cap X=\emptyset$ for $l<t$; all other entries unchanged, so $\Lambda_t\cap X=\emptyset$. With operation level $m$, $\mathsf N_m=R$, $t_\flat=b$ and $n=R$, this is exactly the row's step 2. Y 75676-75683: a component that stops at the shell test has a separate first chart with fresh Haar coordinates on the bonds with an end in the box, and its frame tree acts on the old shell. This matches the row.

**PROVED (rederived): the main-shell failure.** Flux $8\delta'_m/d_0$ on a $d_0\times d_0$ top square gives holonomy angle $8d_0\delta'_m<\pi$. If each of the $4d_0$ perimeter relative links had angle at most $\delta'_m$, the holonomy would be at most $4d_0\delta'_m$. So the test of Y 71350-71351 ("relative bond logarithms ... less than $\delta'_m$" on $\mathbb B_0$) fails with a factor-two margin. A gauge tree does not change a loop holonomy. The support is in $P\setminus Y$ and misses the loop (1) and the exterior of $P$. I did not read O 17585 in full. The identification of the main-shell test with the Y 71350 bound is CITED from the row.

**ARGUED, UNVERIFIED by me.** Step 1 (the row-88 creation at $b$), step 3 (a periodic row of gauge failures at level $m+1$ that makes the component wrap, so that no nonwrapping box can heal it through $k$), and the paragraphs on the preceding field tests. These depend on row 88, row 85 Lemma 10.3, Y 63925, Y 65020, Y 65588 and O 9658, which I did not reread. The row labels them ARGUED. Two remarks:
- The wrapping row is the row's own choice. It keeps the mark through $k$. It is also the cause of the rarity in S6.
- The continuation keeps the mark, but the row does not trace the departure list of the dropped-out component to a later read. Check 1760 (item 4) found that the drop-out departure list is one of the places where a read can lose a difference. That place stays open here.

**Verdict: HOLDS** as labelled: the PROVED shell failure and the drop-out update are right; the rest is ARGUED and I did not verify it.

## S5. The displacement price (7) and the order of its constant (lines 131-141)

**CITED, verified.** Y 71552 ([2.10], first part): $|V_0(c)-\mathbf 1|\le CL^{i-k}\varepsilon$ for $c\in\mathbb B_0$ of level $i<k$. Here $\varepsilon$ bounds the exterior plaquette defects $|\partial V^{\rm e}-\mathbf 1|$. It is not a threshold, but along an admitted history it is at most the regularity thresholds, so $\varepsilon\le\varepsilon_*$. III 12049-12052: the classical load is $\sum_i(\dots)\hat\vartheta^\natural_i+E_0\min\{1,C^\natural_{\rm cl}(\log x_j)^{c_2}\vartheta_2^{j/4}\}$. III 12375-12377: $\vartheta_2=L^{-\theta_2}$, $\theta_2=(5\theta_A-3)/8$, $\theta_A\in(3/5,1)$. So $0<\theta_2<1/4$. III 51156-51157 shows $c_2>0$ (the classical index exceeds one at $n=0$ for small coupling).

**PROVED (rederived).** By bi-invariance and a common $V'$, $d(P_A,P_B)\le\sum_c d(V_{0,A}(c),V_{0,B}(c))\le8C'_M\varepsilon_*L^{-(m-t)}$. On $\log x_n\ge1$ and with $c_2>0$, $\min\{1,C\vartheta_2^{n/4}\}\ge\min(1,C)L^{-\theta_2n/4}$. The other load summands are nonnegative. So $\ell_n\ge E_0\min(1,C^\natural_{\rm cl})L^{-\theta_2n/4}$. If $m-t\ge\theta_2n/4$, then $|x|D\le C_{\rm cut}\ell_n$ with $C_{\rm cut}$ as in (7). In the example $m-t=R-2$ and $\theta_2n/4<(2R+2)/16$ for $n\le m$. So the condition holds for $n\le m$, as the row says.

**Order of the constant.** $C_{\rm cut}$ is made of $C'_M$ (from Y 71552: it depends on $L$, $M$ and the block constants), $x_*$, $\varepsilon_*$ (a supremum over the scaffold), $E_0$ and $C^\natural_{\rm cl}$ (source constants). None depends on $K$, $K'$, the label, the filing cell or the coordinate. So it is fixed after the block constants and before the cutoffs, the label, the filing cell and the coordinate. This meets check 1760's correction to (4) in substance. The row's sentence names "scaffold and chart" and "address" but not "block constants" or "filing cell". It should name both, as check 1760 asked.

**Scope.** (7) is a uniform upper bound. It does not use the separation (6). It holds only on reads with $m-t\ge\theta_2n/4$, and the row says the comparison fails for bounded $m-t$ and unbounded $n$. The filing zone $n$ of an actual filed use of (6) is not identified (S3). So "(7) pays their displacement" is a bound on a read that is not yet shown to be filed. The row's PROVED label is correctly conditioned on "the native frame and the one-mesh basic-field bounds".

**Verdict: HOLDS AFTER CORRECTION.** The arithmetic and the constant order are right. Corrections: name the block constants and the filing cell in the order sentence; state that $\varepsilon$ in Y 71552 is the exterior plaquette bound, bounded by $\varepsilon_*$; state that (7) covers only filing zones $n\le4(m-t)/\theta_2$.

## S6. "Too rare for the alignment certificate (3) of row 1758" (lines 143-154)

**CITED, verified.** III 18419-18422: $R(x)$ is the least power $L^j\ge(\log x)^{r_{pr}}$, $R_n=R(x_n)$, $x_n=g_n^{-2}$ (III 18397), non-increasing in $n$. III 34155-34176: for $h\in\mathcal A$, $y_h=\exp(-c_a\sum_{(n,Z)\in{\rm anc}(h)}\sqrt d\,M^dR_n^{d+1}|Z|)$; the proof uses only $y_h\le q^{a+1}$; positivity $x_hy_h\ge0$ uses $F^\natural(h)\ge0$ from Proposition 9.2 (modulus majorant), "whose proof is outstanding". III 34447-34466: antecedents (A) and (B) also rest on that proposition. III 34500-34538: the multiplier $|\mu|<q^{-a}$, the bound $|\tilde Z(\mu)|\le e^{E_+^\sharp N^4}$ on the disc, and $|f(1)|\le\mathfrak B/\varrho$. III 12142: $A^\sharp=e^{E_+^{\sharp\sharp}N_w^4}$ and $A=e^{E_+^\sharp N_w^4}\le A^\sharp$. III 17654-17668: the ramp lemma with $C_{test}$ depending on $d,\mathfrak p,A_0/A_1,C_\chi,N_w$ only.

**PROVED (rederived) as an implication.** With $d=4$, $\sqrt d\,M^dR_n^{d+1}=2M^4R_n^5$, so $y_h=q_a^{T(h)}$. For $k/4\le i\le k/2$, $x_i\ge c_0K/2$ and $R_i\ge c(\log K)^{r_{pr}}$. One live ancestor per level gives $T(h)\ge T_0=c'k(\log K)^{5r_{pr}}$, provided the wrapping component lives through these levels (S4, ARGUED). If only the selected histories carry $\mu$ with $|\mu|<q_a^{1-T_0}$, then $|\mu|y_h\le q_a$. This is the same slack the source uses for ages. The disc radius is $q_a^{1-T_0}>1$, so the scalar change is at most $2A\,q_a^{T_0-1}$. At fixed $g$ and terminal side, $N_w$ is fixed, so $A$, $A^\sharp$ and $C_{test}$ are fixed before $k$. Then $2Aq_a^{T_0-1}/(\vartheta_\chi^kA^\sharp)\to0$, because $(\log K)^{5r_{pr}}\to\infty$ while $\vartheta_\chi$ and $q_a$ are fixed. So the singleton test $\|\tau_h^{\mathsf A}\|>C_{test}\vartheta_\chi^kA^\sharp$ fails eventually on this sequence.

**ARGUED, not shown in the cited lines.** "Native positivity at zero source bounds the singleton variation by this mass." This step identifies the 9.1 term $\tau_h^{\mathsf A}$ (a term of the normalised sourced integral on $\mathcal V_w$) with a sub-sum of the selected history part of the 9.2 final quantity $\tilde Z$. Both carry $e^{E_+^\sharp N_w^4}$, so the identification is plausible. But the row does not write it, and III 34447-34538 states the dial only for an age class. The adaptation to a $T$-selected class also needs antecedent (B) for that class. It is the history-wise supremum, so it plausibly holds. UNVERIFIED.

**Scope.**
- The claim is about the singleton form of (3). The same disc argument would also bound a set $\mathcal H$ of labels, each with $T(h)\ge T_0$, if all of them carry the multiplier together. The row does not claim this, and the ladder wording "too rare for the previous alignment certificate" is broader than the singleton proof.
- The rarity comes from the wrapping continuation of S4, which the row chose to keep the mark. It is a property of this continuation, not of the shell read (6).
- Under the index-only alignment rule (III 12365-12377), (3) is not needed. The row says so.
- Check 1760's correction to (3) (same $z\in P_{UV}$, constants from the lemma, fixed before $k$) is met: the comparison is at zero source with the lemma's $C_{test}$, $\vartheta_\chi$, $A^\sharp$, all fixed before $k$.

**Verdict: HOLDS AFTER CORRECTION.** The implication is right on its stated inputs. Corrections: say that it is conditional on Proposition 9.2 (outstanding in the account) and on antecedent (B) for a $T$-selected class; label the step from the selected part of $\tilde Z$ to $\|\tau_h^{\mathsf A}\|$ ARGUED; say "the singleton form of (3)" in the ladder.

## S7. Does the Ladder update claim more than the body proves? (lines 165-167, and `ladders/CARRY.md` row CA2d)

- "Equations (2)-(6) separate the actual free-box shell maps on one component." The body proves that the *first derivatives* at the flat exterior differ at some site of (5), along one exterior ray. This rests on the transfer (4) and its repo inputs (S2). Correction: "separate the first derivatives of the two free-box shell maps at the flat exterior, at an unevaluated site of (5), on the inputs of (4)".
- "Equation (7) pays their displacement at the indicated ages with a constant fixed before the cutoffs." Right as a bound (S5), on filing zones $n\le4(m-t)/\theta_2$, for a read not yet shown to be filed.
- "The proposed geometry keeps the mark." The body labels this ARGUED (S4). The ladder sentence carries no label. Correction: mark it ARGUED.
- "Under the source's structural mass bound it is too rare for the previous alignment certificate." Right for the singleton form of (3), conditional on the outstanding Proposition 9.2 and one ARGUED step (S6). Correction: "the singleton form of (3)", with the ARGUED step named.
- "I did not establish a nonzero derivative at a filed read on a common admitted terminal label, or universal vanishing there." Right. S3 adds that after the drop-out the squares of (5) are not on any level-$t$ wall of the final label, so a filed read can only come through the stored old strip factor inside the box density.
- Line 11 says "mixed plaquettes on its old wall" and "A late shell exit retains the four targets". See S3 for both corrections.
- The CARRY.md entry "free-box shell maps separated, displacement paid by (7) with a pre-cutoff constant; geometry too rare for alignment certificate (3); no nonzero filed read" needs the same three qualifiers: derivatives at the flat exterior; ARGUED mark retention; singleton form of (3), conditional.

**Verdict: HOLDS AFTER CORRECTION.** No ladder claim fails. Three claims need their labels or scope.

## Check 1760 corrections, applied

- The loss places are more than four (check 1760, item 4). Row 1762 uses two of them: the old-inverse wall row (S1: shared targets give zero price) and the shell stop (S1, S3). It does not trace the drop-out departure list to a later read (S4). That place stays open.
- Constant order in (3)-(4) (check 1760, item 6). Met in substance for (7) (S5) and for the rarity comparison (S6). The wording of the order sentence in (7) should name the block constants and the filing cell.

## Other notes

- The file has no title line. It starts at "## Repo search".
- Line 13 has a link whose target is the text "a local copy of Bałaban, CMP 122 (1989) 175". It is not a path, but it is not a working link. Use the bibliographic citation alone.
- I did not check the remark in line 58 about the alternating periodic top field. No later step uses it.

## Summary

No section fails. S1, S2 and S4 hold. S3, S5, S6 and S7 hold after small corrections of scope or label. The main new fact of this check is in S3: after the drop-out the 882 squares lie inside $\Omega_t\cap\Lambda_t$ of the final label, so the nonzero derivative (6) can reach a filed read only through the stored old strip factor, which the row leaves GUESSED. This is a hand check by Claude Opus 5.5 of a hand-argued note. It is not an independent derivation path, and it used no computation and no Lean.

RESULT: HOLDS AFTER CORRECTION, no section FAILS. (S1 old wall and inverse rows) HOLDS: the rows are level-t determining rows on B_0 (Y 71312-71320), shared targets give zero price, and on the shell exit the loop difference is the difference of basic-field circulations. (S2 exact derivative and transfer) HOLDS: (2) and (3) rederived exactly; (4) holds on row 95 (check 99), row 85 (35) and the clearance of geo-4/meet-6c (UNVERIFIED), and sigma before M is not circular. (S3 nonzero read) HOLDS AFTER CORRECTION: (6) is a real nonzero first derivative at the flat exterior at an unevaluated site of (5), on the basic-field shell map; it is not a filed read and the label is not shown aligned; after the drop-out (O 17421-17427) the squares lie in Omega_t and Lambda_t of the final label, not on a wall, and line 11's wording ("old wall", "retains the four targets") must say so. (S4 shell exit and continuation) HOLDS as labelled: the shell failure and the drop-out update are right; steps 1 and 3 and the preceding field tests are ARGUED and UNVERIFIED; the departure list is not traced. (S5 price (7)) HOLDS AFTER CORRECTION: arithmetic and order are right (C_cut after block constants, before cutoffs, label, filing cell, coordinate), but the sentence should name block constants and filing cell, and (7) covers only n <= 4(m-t)/theta_2. (S6 rarity) HOLDS AFTER CORRECTION: the disc implication is right for the singleton form of (3), conditional on the outstanding Proposition 9.2 and antecedent (B); the step from the selected part of Z-tilde to ||tau_h|| is ARGUED. (S7 Ladder) HOLDS AFTER CORRECTION: say derivatives at the flat exterior, mark the mark retention ARGUED, and say singleton form of (3).

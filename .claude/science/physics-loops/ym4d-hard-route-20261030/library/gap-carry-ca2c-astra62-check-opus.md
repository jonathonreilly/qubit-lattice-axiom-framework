# Check of gap-carry-ca2c-astra62 (FINISH row 1760)

Checker: Claude Opus 5.5 (this file), FINISH row 1760.
Checked note: `library/gap-carry-ca2c-astra62.md` (row 1758, gpt-6.2-astra max, author only).
Labels: PROVED, CITED, ARGUED, GUESSED.

## Plan

1. Read `library/ladders/CARRY.md` and the two earlier checks (ca2a, ca2b).
2. Read the row in full.
3. Locate each cited account line in `library/sa-index/`. Fetch bounded raw ranges only where a verdict needs the primary text.
4. Rule on items 1-7, on overclaims, and on the ladder-update dipole claim.
5. End with one RESULT line.

## Steps

- Step 1. Read in full: `ladders/CARRY.md`, check 1737 (ca2a), check 1756 (ca2b), and row 1758.
- Step 2. Sources. Local copies of O and III are byte-identical to raw fetches at `31a47c543775` (compared with cmp; fetch in its own scratch directory). Local Y has blob `72610b9f832e`, the blob the row names. Local I and II have the byte sizes listed in the tree file of that pin.
- Step 3. Read the primary text at: O 9600-9614, 9655-9660, 9780-9790, 17315-17336, 17596-17615; Y 63955-63980, 71300-71330, 71540-71572, 75588-75670, 75770-75820, 75884-75906, 76296-76346, 76454-76478, 130220-130242; III 11864-11905, 11936-11950, 12040-12056, 17636-17680, 26422-26439; II 126310-126326. Read row 1569 lines 36-78 (equations (1)-(4)) and row 1738 (5). Index: chunk-09 marks O 9783-9789 (Theorem 6(c)) as sketched; chunk-16 marks O 17604-17608 as a definition.
- Step 4. Rederived by hand: the IFT formula, the matrix $M_\eta$ at unit top spacing from row 1569 (1)-(3), the periodic dipole force in B, the lower bound on $b_\eta$, the arithmetic behind (2), the formula for $\mathcal E$, and the chain-rule derivative. No computation and no Lean.
- Setting note. The checkout was on branch `lead-wmix` at check time, not `claude/ym4d-hard-route`. I did not switch branches. The checked file is present on the current branch.

## Ranges not read by this check

I did not read: O 17654-17662, O 9607-9613 beyond the definition lines above, Y 76308-76345 beyond the lines above, Y 130338-130341, II 108968-109039, III 41260-41271, III 53460-53468, I 51812-51842, I 156837-156858, rows 88, 143 (ref-chart), check 94, geo-4, and CMP 122. The verdicts below do not depend on these ranges, except where I say so.

## Item 1. Same non-tree draw, flat exterior

**CITED.** O 17604: the fresh field is $V=V'V_\Lambda$, and $V_\Lambda$ is the element of the critical orbit equal to $\mathbf 1$ on the tree of $\delta_{\rm ax}$. Y 71566-71568 ([1.14](b)): the critical points form one orbit; exactly one element equals $\mathbf 1$ on the tree.

**PROVED (rederived).** At a flat exterior, $V=\mathbf 1$ gives a flat background and Wilson action zero. The action is nonnegative. So $\mathbf 1$ is a minimiser on either mesh. It equals $\mathbf 1$ on the tree. By uniqueness, $V^{\mathsf A}_\Lambda=V^{\mathsf B}_\Lambda=\mathbf 1$. Then $V^{\mathsf A}=V'=V^{\mathsf B}$ for the same chart draw $V'$, whatever its plaquettes. Y 75773-75779: the first outgoing average reads the restored argument $V_i$. The same map applied to the same field gives the same average.

**Verdict: HOLDS.** It needs the same box geometry on both meshes. The row takes it from row 88 on both sides. This is a statement of no witness, so that hypothesis carries no further load.

## Item 2. The tree obstruction to III 11892-11903 as a witness

**CITED.** III 11892-11903: on $\mathcal V_w$ the two terms of a label with a live second-class component are carried by different graphs and are mutually singular. Y 130236-130237: "The two physical tree slices can have different images."

**PROVED.** On every tree bond $V_\Lambda=\mathbf 1$ in both runs, so $V=V'$ there in both runs. A difference can therefore occur only on a free bond, or through another constraint. The III remark is a statement about whole measures. It names no common passing coordinate and no changed loop at the filed read. At the flat exterior of item 1 the two graphs even coincide.

**Verdict: HOLDS.**

## The periodic dipole (ladder claim), checked here because the later items rest on it

**PROVED (rederived).** With all top spacings one, $H_e=1$. From row 1569 (3) the difference of adjacent means is $\int\phi_e F'$, with $\phi_e$ the hat of width two. With $p$ affine on each interval, the continuum part gives $\tfrac23 r_e+\tfrac16(r_{e-1}+r_{e+1})$. The discrete off-diagonal entry is $\eta\sum_{k=1}^{N-1}(k/N)(1-k/N)=(N^2-1)/(6N^2)=(1-\eta^2)/6$ with $N=\eta^{-1}$. The rows sum to one. This is $M_\eta=I-c_\eta\Delta_{\rm cyc}$ with $c_\eta=(1-\eta^2)/6$, as the row states.

The fine-link force on $J_u$ is $\eta^3(r_{u-1}-r_u)$. A unit shift on the crossing sheet tests $\eta^{-3}$ links. So the top force at row $u$ is $r_{u-1}-r_u$. With $r^A=\delta_{m+1}-\delta_{m+2}$ the force is zero at every row $u\le m$, and $f$ vanishes there. So the trial is a stationary point of the periodic quadratic top action with the box freed. That action is convex, so the trial is a free-box minimiser.

In B, $M_{\eta'}r^B=M_\eta r^A$. Since $M_\eta=M_{\eta'}+\tfrac{\eta^2-\eta'^2}{6}\Delta_{\rm cyc}$ and $\Delta_{\rm cyc}=(I-M_{\eta'})/c_{\eta'}$, one gets $r^B-r^A=\kappa(M_{\eta'}^{-1}-I)r^A$ with $\kappa=(\eta^2-\eta'^2)/(1-\eta'^2)$. Write $G=M_{\eta'}^{-1}$. On an even period, conjugation by alternating signs gives $G(d)=(-1)^dg_d$ with $g_d>0$. The force at row $m$ is $\kappa[2G(2)-G(1)-G(3)]=\kappa(g_1+2g_2+g_3)$. The Neumann series converges since $c_{\eta'}<1/4$. Also $g_1\ge c_{\eta'}/a^2\ge c_{\eta'}$ since $a\le1$. So $b_\eta\ge\kappa c_{\eta'}=(\eta^2-\eta'^2)/6$, as the row states. A period of eight keeps the distances 1, 2, 3 distinct.

**Verdict: HOLDS** for the quadratic (flat-tangent) periodic action. The body proves it. For the full periodic action at small $t\ne0$ it follows from the nonzero derivative and positivity of $H_{\mathsf B}$ on the tree slice. The body does not say this, but it is immediate.

## The native test and (1), (2)

**PROVED (rederived).** $v-H_A^{-1}R_A$ solves $H_Aw+C_Ap=0$. The B force there is $R_B-H_BH_A^{-1}R_A=\mathcal E$. On the tree slice $H_B$ is positive, so $\mathcal E\ne0$ exactly when the linear centres differ. With $R_A^{\rm per}=0$ and $l^TR_B^{\rm per}=b_\eta$, (1) is sufficient.

**ARGUED (checked as arithmetic).** The left side of (1) is at most $C(\eta'^{-1}+\eta'^{-3}\eta^{-1})e^{-\delta_Wd}\le C(1+\eta'^{-3})\eta'^{-1}e^{-\delta_Wd}$. With $b_\eta\ge cL^{-2i}$ this needs $e^{\delta_Wd}>CL^{6i}$, which is (2). The bound $\|H_B\|\le24\eta'^{-3}$ is crude but valid. The plaquette bound $C_\mu\eta_s^2e^{-\delta_Wd}$ matches the $\xi^2|\nabla f|$ bound of O 9786. That theorem is sketched (index chunk-09, row 9783-9789), as the row says. O 9658 makes the rates depend on $L$ alone, so $M$ can be chosen after $\delta_W$. I did not check the plateau and prefix construction (rows 88, geo-4, Y 130338-130341).

## Item 3. Can the loop reach the filed read?

**CITED.** O 17319: $\Omega_t^c\supset\widehat Y^{\sim8}$, hulls and layers in level-$t$ cells. Y 75593-75610: every double block of a row meeting $P_a$ lies in $X_a$; the first outgoing rows are raw averaging rows. Y 75776-75779: the average reads $V_i$; $V''_i$ is in a separate slot. Y 76310-76318: bare closure stays in the two order-$(q-u)$ blocks; Y 76326-76338: the two-cell enlargement keeps the double block in the same predecessor component, and the next growth contains it.

**PROVED (rederived).** A row at $u+1$ that reads a box-dependent fine bond of component $C_u$ has its endpoints within about $2L$ fine spacings of that bond. A cell has side $s\ge L^2$ units. So the row lies in $\widehat{C_u}^{\sim1}$, which is at least seven cell layers inside $\Omega_{u+1}^c$ and in the component of $Z_{u+1}$ that contains $C_u$. A wall row and its three returns lie within $O(1)$ units of $\partial\Omega_{u+1}$. Induction on $u$ gives the exclusion. A merger does not change this, since the hull covers every predecessor.

**Verdict: HOLDS.** Scope, stated in part by the row: the induction tracks only the averaging channel with masks fixed. It does not exclude dependence through test or weight factors, which are nonlocal in $V_t$ on $\Lambda_t$ (O 17336). It does not exclude a change of masks between runs, or a coordinate change of an already stored wall value. On an aligned common label the masks are common.

## Item 4. Equal leaves give equal reads; the four places

**PROVED.** On a graph made only of averaging nodes $u=\mathcal M(v)$, equal leaves and equal maps give equal outputs, by induction from the leaves.

**CITED.** Y 76298-76308 and 76338-76345 list how a read is continued: a promoted collar row uses its own collar chart; a restored box or collar change stops the bare closure; a healed region reads its current datum and weight; a standing drop-out continues only through its departure list. Y 76456-76476: at a shell stop the relative shell and the fresh box Haar measure are separate. The same list also says that an ordinary wall row "reads its old inverse at its coarse datum".

**Verdict: HOLDS AFTER CORRECTION.** The induction is correct. The four places are real, but they are not the complete list. The cited lines also name the ordinary wall row read through its old inverse at the coarse datum, and the departure list of a standing drop-out. The row treats the first of these in its next CITED paragraph. Correction: write "four of the places", or add these two.

## Item 5. Ejected row with a common prescribed value

**PROVED (rederived).** In the chart $V''=V'M_{\mathfrak B''}(U_0^{\mathsf c})$ (III 11869-11871), left invariance gives $d(V'M^{\mathsf A},V'M^{\mathsf B})=d(M^{\mathsf A},M^{\mathsf B})$. If $c$ is a determining row of both box problems with the same prescribed value in common endpoint frames, then $M_c(U_0^{\mathsf A})=M_c(U_0^{\mathsf B})$ is that value, by the constraint set $C(\mathbf B,\mathbf V)$ of O 9607-9613. In the mixed gauge (Y 71542-71550) the endpoint frames must be transported first, as the row says.

**Verdict: HOLDS.** It is an equality and gives no displacement.

## Item 6. The first failing estimates (3) and (4)

**CITED.** III 17644-17660: under (a)-(c), for every $z\in P_{UV}$ and at zero source, $\sum_{\rm al}\|\cdot\|+\sum_{\mathsf m}\sum_{h\in H^{\mathsf m}_{nc}}\|\tau^{\mathsf m}_h\|\le C_{test}\vartheta_\chi^kA^\sharp$. $H^{\mathsf m}_{nc}$ is the set of common, unaligned labels with first index above $n_c$. III 17664-17668: $C_{test}$ depends on $d,\mathfrak p,A_0/A_1,C_\chi,N_w$ only. III 12048-12055: the full load $[\![\delta]\!]^{\natural+}_j$.

**PROVED.** If every label of $\mathcal H$ were unaligned, $\mathcal H\subset H^{\mathsf A}_{nc}$ and the lemma would contradict (3). So (3) forces an aligned label in $\mathcal H$. A positive mass below the right side gives nothing, as the row says.

(4) is the framed SU(2) form of row 1738 (5), with the full load. The order is right: $C_{\rm cut}$ after the scaffold, chart and amplitude constants, before the cutoffs, the label and the coordinate.

**Verdict: HOLDS AFTER CORRECTION.** Two small omissions. (3) must hold at the same $z\in P_{UV}$ as the lemma, with $C_{test}$, $\vartheta_\chi$ and $A^\sharp$ taken from the lemma and fixed before $k$. In (4), row 1738 also puts $C_{\rm cut}$ after the block constants and before the filing cell. Row 1758 should keep both. The claim that (2) gives no rate for (4) is right. (2) is a clearance condition that makes a lower bound strict at the earlier box. (4) is an upper bound at a later filed read. No inequality connects the two.

## Item 7. The GUESSED signed chain-rule derivative

**PROVED (rederived).** At the common flat exterior $q_s(0)=0$, and the IFT gives $q_s'(0)=-H_s^{-1}C_sp$. The box representative does not depend on the relative draw. So $\tfrac{d}{dt}\phi_s(q_s(t),tp)|_0=D_e\phi_s\,p-D_q\phi_s\,H_s^{-1}C_sp$. The difference B minus A is the displayed formula. It needs $\phi_s$ to be $C^1$ at the base point: a regular Cartan chart, a base angle off $0$ and $\pi$, and a fixed history branch for small $t$. The row states these.

**Verdict: HOLDS.** The formula is exact as stated. Only its nonvanishing is GUESSED, and the row labels it so.

## Does the row claim more than it proves?

- The ladder sentence "it also separates the two local centres in a padded intermediate box" rests on an ARGUED section. That section depends on the sketched Theorem 6(c) (O 9783-9789) and on an unchecked plateau and prefix construction. The ladder entry should carry the label ARGUED.
- The dipole sentence in the ladder update is proved in the body (see the dipole section above). Correction to the wording: "separates the two periodic free-box minimisers of the quadratic action at the flat tangent".
- Line 107 links a local absolute file path under a user home directory for CMP 122. Replace it with the bibliographic citation alone.
- No other step claims more than it shows. The row says correctly that no admitted pair with a real displacement at a filed read is exhibited or excluded.

## Summary

Items 1, 2, 3, 5 and 7 hold. Items 4 and 6 hold after small corrections. No step fails. This is a hand check by Claude Opus 5.5 from the source ranges listed above. It used no computation and no Lean.

RESULT: HOLDS AFTER CORRECTION. (1) HOLDS: at the flat exterior both tree-fixed representatives are the identity (O 17604, Y 71566-71568), so the same chart draw gives equal box fields and equal first averages. (2) HOLDS: V = V' on every tree bond in both runs, so a difference needs a free bond, and the measure-level remark of III 11892-11903 names no common coordinate or changed loop. (3) HOLDS: a row reading a box-dependent bond stays in the hull plus one cell, seven or more cell layers inside the next Omega complement, so bare averages never reach a new wall row; scope is the averaging channel with masks fixed. (4) HOLDS AFTER CORRECTION: the equal-leaves induction is correct, but Y 76298-76345 also names the wall-row old inverse at its coarse datum and the drop-out departure list, so the four places are not the full list. (5) HOLDS: left invariance and the determining constraint give equal averages; it gives no displacement. (6) HOLDS AFTER CORRECTION: (3) correctly forces an aligned label via III 17654-17659 but must keep that lemma's z in P_UV and its constants fixed before k; (4) matches row 1738 (5) with the right order but should also put C_cut after the block constants and before the filing cell; (2) gives no rate for (4), which is correct. (7) HOLDS: the IFT plus the chain rule give the formula exactly; only its nonvanishing is guessed. Overclaims: the periodic dipole is proved in the body, but only for the quadratic action at the flat tangent; the separation of the native local centres is ARGUED and conditional on the sketched O 9783-9789, so the ladder entry should say ARGUED; line 107 cites a local home-directory path.

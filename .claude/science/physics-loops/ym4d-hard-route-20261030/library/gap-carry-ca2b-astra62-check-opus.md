# Check of row 1738 (CA2b, gap-carry-ca2b-astra62.md)

lead: anthropic/claude-opus-5-5 laptop subagent

Started Sat Nov 28 21:21:27 UTC 2026. Checked by Claude Opus 5.5; author of the checked file gpt-6.2-astra max.

FINISH row 1756.

## Plan

1. Read CARRY.md (rung CA2b, CA3), row 1738 in full, rows 1711, 1718, my check 1737.
2. Check each PROVED step and its hypotheses: (1); the 16 L^-3 eps change; 2 L^-3 per crossing and (3); formation count; (7).
3. Check that each subclass is non-vacuous: exhibit an admitted pair with a real displacement, or show none.
4. Check the reduction (5) to (6).
5. State what CA3 needs: (9), (10).
6. Verdict per item. RESULT line.

## Work log

- Read in full: row 1738, CARRY.md, my check 1737.
- Read in full: row 1718 (gap-carry-ca2a-astra62.md). Read O 7950-7990 (QC1-QC3), O 8105-8145 (QC9-QC12).
- Checked by hand the derivative formula behind (2), the central-start count, the single-crossing coefficient b, and the Hex-lemma step of (1). Notes follow in the items.
- Read Y 75640-75670 (fresh box field V'V_Lambda(e)) and Y 75975-75998 (bond wholly in Omega^c is a raw output; bond with endpoint in Omega is an original Haar datum).
- Finding in progress: on a clear old row every input of P_s, the middle p included, is a raw coordinate, so D=0 there. Lower bound K_L >= L+3(L^2-1)/(2L) by a Cartan l1 count; so the one-site sufficient test never fires on the net subclass of (1).
- Read O 8150-8220 (QC13-QC18, pivot b_0(c), QC15 linearisation, QC16 coefficient L^-3), O 17518-17536 (strip; "at a pivot bond of Omega_{j+1} the value of V_j is taken from the constraint"; "On Omega_{j+1}^c, step j+1 stores V_j together with its constraint"), O 17572-17586 (class: cube of O(1) cells; no box wraps), III 12040-12056 (loads), III 12363-12379 (aligned labels), III 53896-53906 (power-law floor).

## Ranges not read by this check

I did not read: O 8329-8349, O 17319-17325, O 17415-17427, O 17449, O 22667-22727, O 394-408, O 4226-4239, Y 75190-75246, Y 75298-75338, Y 75591-75613, Y 76298-76345, Y 129534-129564, Y 135267-135288, III 11811-11949, III 13380-13393, III 17138-17170, III 17912-17976, III 18114-18133, III 34713-34726, III 36084-36111, III 37667-37714, III 63225, I 156837-156857, rows 1422, 1557, 1563, 1569, 1578. Check 1737 read some of these (O 17315-17336, O 17405-17452, III 11800-11960, Y 75298-75338). The verdicts below do not depend on the unread ranges, except where I say so. I used no computation and no Lean. All checks are by hand.

## Item 1. Setting and the one-site estimate

**CITED.** QC3 (O 7976-7984) is $\mathcal M(U)(c)=\exp[L^{-4}\sum_x\log Z_x]U[c]$ with $Z_x=U(y,x)U([x,x'])U(x',y')U[c]^{-1}$. O 8167-8176: the pivot $b_0(c)$ is the middle crossing; internal contours stay in one block.

**PROVED (rederived).** $P_s=W_sT_s$ is a closed level-$t$ loop. So $d(1,P_s)$ is gauge invariant and $D_{\rm ang}\le D$. At $\epsilon=0$ the B model is a constant Cartan connection on the double block. Then every $Z_x=1$ and $W_B=e^{-i\tau H}$, so $d(1,P_B)=|\tau|$. Each run moves from its model by at most $(K_L+3)\epsilon$ (QC3 by $K_L\epsilon$, three returns by $3\epsilon$). This gives $\big|D_{\rm ang}-|\tau|\big|\le2(K_L+3)\epsilon$.

**Verdict: HOLDS AFTER CORRECTION.** The bounds on $D_{\rm ang}$ hold. The upper bound on the framed $D$ needs the two seam frames to agree with the common frame. The model is stated in "each run's stipulated seam frames". Correction: write $D_{\rm ang}\le|\tau|+2(K_L+3)\epsilon$, and the same bound for $D$ only when the seam frames are the common frame.

## Item 2. Wrapping keeps $C_t$ outside the box operation

**CITED.** O 17577-17583: a class component meets $Z_i$ in a cube of $O(1)$ level-$i$ cells, and no box wraps. Check 1737 item 2 checked the rest.

**Verdict: HOLDS** (as in check 1737). The note's added sentence is correct: without wrapping, the raw-through-read condition is an extra hypothesis.

## Item 3. A clear centre on a finite net

**PROVED (rederived).** $B$ exists: by O 17577 each class component is in a cube of $O(1)$ level-$j$ cells. Live components miss each centre by more than $5L$ (eight-cell buffer, outward neighbour in $\Omega_t$; check 1737 item 3). Two like-coloured adjacent centres (diagonal included) give same-run components at most $5L+L+5L=11L$ apart. Distinct components are a cell apart, and $s_j\ge L^2\ge25L$. So they coincide. I checked the Hex step. The outer cycle W-N-E-S has four bicoloured edges. The arc from edge WN ends at NE, ES or SW. Exit at NE gives an A walk W to E. Exit at SW gives a B walk N to S. Exit at ES gives both. A like-coloured crossing puts two centres of one component more than $Bs_j+10L$ apart in one direction. The component cube bounds this by $Bs_j+10L$. This is a contradiction.

**Verdict: HOLDS.** It needs the torus period in directions 1 and 4 to exceed twice the net side, so that "periodic separation" is the net side. It also inherits from row 1718 and check 1737 the claim that a $5L$ ball clear of pre-removal $Z_j$ contains no earlier mark. I did not recheck that claim here.

## Item 4. Estimate (1)

**PROVED (rederived).** The test loop has $L+2$ fine links and 3 coarse links. In the model it is $1$ in A and $e^{-i\tau H}$ in B. Each run's loop is within $(L+5)\epsilon$ of its model loop. At the clear centre the two loops are the same raw coordinates (row 1718, check 1737 items 5-7), so their angles are equal. Thus $|\tau|\le2(L+5)\epsilon$.

**Verdict: HOLDS.** The hypothesis "the same $\tau$ on the whole net" carries the load. The note says so.

## Item 5. Is the subclass of (1) non-vacuous?

**PROVED (by hand, new).** On Cartan data QC3 is linear in the angles (QC15). So $K_L$ is at least the $\ell^1$ norm of the QC15 coefficients. For $\nu\in\{2,3,4\}$, the $\nu$-bonds of block 1 above the centre all have coefficients of one sign. Their sum is $L^{-4}\sum_x(x_\nu-y_\nu)_+=(L^2-1)/(8L)$. The same holds below the centre, and in block 2 by the term $-\sigma_a(y')$. These twelve bond sets are disjoint. The direction-1 coefficients sum to $L$. Hence
$$K_L\ \ge\ L+\tfrac32\,(L^2-1)/L\ >\ L+2\qquad(L\ge3).$$
With (1), $|\tau|\le2(L+5)\epsilon<2(K_L+3)\epsilon$. So the sufficient test $|\tau|>2(K_L+3)\epsilon$ of the note **never fires** on this subclass.

**ARGUED.** A real displacement on this subclass must come from $D_{\rm ang}>0$ directly at the filed row. At a common point the two runs share every raw coordinate (III 11866-11886, Y 130224-130238, as in check 1737 item 1). So $D_{\rm ang}>0$ needs a non-raw input on the filed double block or its returns: a fresh box field $V'V_\Lambda(e)$ (Y 75657-75660), an ejected multiplier, a restored field, or a lower graph read by value. The note does not exhibit such an admitted pair. I could not construct one from the ranges I read.

**Verdict: (1) HOLDS; non-vacuity NOT SHOWN.** On this subclass the near-(8d) family is within $O(L\epsilon)$ of the flat pair. The note's "singles out pairs with a genuine change" has no member here.

## Item 6. Inequality (2)

**PROVED (rederived).** I checked: $L$ central starts have $Z_x=1$ (straight back-and-forth); each segment $[x,x']$ contains exactly one crossing; each crossing is in exactly $L$ segments; internal contours contain no crossing (O 8170-8176). The differentiation formula follows from $\partial_q\log_qH=-A(v)$ and $\partial_H\log_qH=B(v)$. On the unit three-sphere $A(v)$ has eigenvalues $1,|v|\cot|v|$ and $B(v)$ has $1,|v|/\sin|v|$. The $\dot q$ coefficient equals $[bI-(I-A(w))]+\sum_i\alpha_i(I-A(v_i))$. It is symmetric and lies between $0$ and $(2b-b^2)I$. The noncentral term gives at most $2\cdot L\cdot L^{-4}=2b$ per crossing. The internal phase gives $K_Le_{\rm in}$. Bi-invariance handles $T_s$. The second derivation is consistent with QC14 and QC16.

**Verdict: HOLDS.** Scope note: $R\le\sqrt{3b}$, so the ball of radius $R/2$ is about $0.87L^{-3/2}$. The B model with $|\tau|$ up to $\tau_*=1/96$ is outside it in common frames for $L\ge25$. So (2) applies to near-(8d) pairs only for $|\tau|\lesssim L^{-3/2}$ (for example after (1)). The note states (2) only on a small chart, so no claim fails.

## Item 7. Response to one crossing

**PROVED (rederived).** At $z=0$, $f_0(u)=bu$ exactly, for the middle crossing ($e^{-(1-b)u}e^{u}$) and for an off-centre one ($e^{L\cdot L^{-4}u}$). This agrees with QC16. The rest is continuity on finitely many positions and the Lipschitz bounds of exp (1) and log ($3/2$) on a small convex ball.

**Verdict: HOLDS** as a statement about the map QC3.

## Item 8. Rate (3) and the classical load

**PROVED (rederived).** Iterating (2) with $e_{\rm in}=0$ and equal returns gives $D\le q_*\max d_e$ per level, and $\pi$ bounds the last inputs. **CITED and checked.** III 12048-12050: the classical load is $E_0\min\{1,C^\natural_{\rm cl}(\log x_j)^{c_2}\vartheta_2^{j/4}\}$ with $\vartheta_2=L^{-\theta_2}$. III 12371-12374: on aligned labels the minimum is the second entry. So $C_{\rm cut}=\pi x_*/(E_0C^\natural_{\rm cl})$ works when $\log x_n\ge1$. The order of constants is correct.

**ARGUED on non-vacuity.** The pattern needs, at each of $m$ levels, shared interior bonds and at most $s_*$ changed crossings. At the bottom, a native run-dependent value must sit on a crossing whose two blocks have shared interior bonds. The native sources I can locate do not have this shape. A fresh box field lives on a box that is a union of complete blocks (cell side divisible by $L$, O 17334 via check 1737). A row that reads a box crossing therefore also reads changed interior bonds of the inside block, and the argument ends at that level. A solved pivot at a run's own target, $p(z,W_s)$, changes only the middle, but then the row output is $W_s$ itself. Its difference is fixed by the target above, so there is no contraction. This is not a proof that the pattern is empty.

**Verdict: (3) HOLDS on its pattern; non-vacuity NOT SHOWN.** The note itself lists realisation and depth as open.

## Item 9. The row-algebra example

**PROVED (rederived).** One B crossing $e^{ivH}$, all else 1: the output is $e^{ibvH}$. Nested middles give $e^{ib^mvH}$.

**Verdict: HOLDS** for the map. It is not an admitted pair, as the note says.

## Item 10. Cartan identity (4)

**PROVED (rederived).** In Cartan angles QC3 gives $\theta(W)=L^{-4}\sum_x[\theta(y,x)+\theta[x,x']+\theta(x',y')]$; the $\theta[c]$ terms cancel. Each crossing is in $L$ segments. This gives $\kappa+I+b\sum_e u(e)$. It agrees with QC15.

**Verdict: HOLDS.**

## Item 11. The clear filed row: $16L^{-3}\epsilon$

**PROVED (rederived).** The fine square through $p$ and the off-centre parallel crossing has model holonomy 1 in both runs, so $d(1,\widehat Q_s)\le4\epsilon$. With the other factors shared, $d(U_A(p),U_B(p))=d(\widehat Q_A,\widehat Q_B)\le8\epsilon$. Then (2) gives $D_{\rm raw}\le16L^{-3}\epsilon$, and $8L^{-3}\epsilon$ in Cartan frames.

**PROVED from cited rules (new): the subclass carries no displacement.** The double block of $c$ lies in $\Omega_t^c$, and on a clear row inside $\Omega_j$. O 17528: on $\Omega_t^c$ the step "stores $V_j$ together with its constraint". O 17525: the value of $V_j$ is taken from the constraint only "at a pivot bond of $\Omega_{j+1}$". The pivot $p$ of $c$ is not in $\Omega_t$. Y 75990-75993: a level-$j$ bond with an endpoint in $\Omega_j$ is an original Haar datum. So $p$ is an original stored coordinate, like the other bonds of the block. If the inverse chart instead keeps the target $W$ and solves $p=p(z,W)$, then $W$ is also a common raw coordinate under the raw-through-read hypothesis, so $p_A=p_B$ again. Also the block bonds lie in $\Gamma_j$ (O 9607), so the physical return reproduces them (check 1737 item 7). Hence $U_A=U_B$ on the double block and $T_A=T_B$, so $D_{\rm raw}=0$ for **every** admitted pair in this subclass.

**Verdict: HOLDS, but VACUOUS** (as for CA2a). The bound is true, and the actual value is 0. The note's own line "a shared middle as well makes the Cartan test zero" applies to every member.

## Item 12. The $d_\perp$ extension

**PROVED (rederived).** Shared side links transport the difference without change (bi-invariance). Each step adds at most $4\epsilon+4\epsilon$. Then $d_e\le8\epsilon d_\perp(e,S)$, $d_\perp\le3(L-1)$, and (2) gives the bound.

**Verdict: HOLDS; non-vacuity NOT SHOWN.** On a clear row every crossing is shared (item 11). Off clear rows the native sources also change interior bonds (item 8).

## Item 13. The reduction of (5) to (6)

**PROVED (rederived).** On a clear row with only $p$ possibly changed, (4) gives $D=b|\Delta u(p)|$ and $d(\widehat Q_A,\widehat Q_B)=|\Delta u(p)|$. So (5) there is (6).

**Verdict: HOLDS AFTER CORRECTION.** The algebra is right. But by item 11 both sides of (6) are 0 on every admitted clear row. So (6) is not an open estimate. Correction: "On a clear row with raw returns, every input including the middle is a common raw coordinate, so $D=0$ and (5) holds trivially. The open content of (5) is at rows that read a non-raw input: a fresh box field $V'V_\Lambda(e)$, an ejected multiplier $M_{\mathfrak B''}(U_0^{\mathsf c})$, a restored field, or a lower graph read by value."

## Item 14. The ARGUED exterior section

**PROVED (rederived).** $U_s(e)=V'R_s$ gives $U_A^{-1}U_B=R_A^{-1}R_B$ and $d(U_A(e),U_B(e))=d(R_A,R_B)$. With item 7, the necessary bound ($2C_{\rm cut}$) and the sufficient bound ($C_{\rm cut}/2$) follow.

**Verdict: HOLDS** as stated (ARGUED, no admission proof). By item 8, a single changed crossing with shared interiors is not the natural shape of a box source. So the one-slot example may itself be empty. This is ARGUED.

## Item 15. The formation count

**PROVED (rederived).** In four dimensions an edge is in $2\times3=6$ plaquettes. Each fine crossing is in the face of one coarse edge. The factors $2\cdot6\cdot4=48$ are right.

**Verdict: HOLDS.** It is a count; it adds no displacement.

## Item 16. Estimate (7)

**CITED.** QC18 gives $\|J_c^{-1}\|\le2L^3$, so $J$ is bounded below. **PROVED (rederived).** The Lipschitz bound, the cell count $8(s_t+1)^4$, and $(s_t+1)^4L^{-m}\le L^{-\theta_2n/4}$ for the stated $m$ are correct, with $q_*=2L^{-2}\le L^{-1}$. I did not check the constant in $z_c=L^3/J(U)$ (O 8329-8349 unread). It cancels in (7).

**Verdict: HOLDS** under its hypotheses. Non-vacuity is that of (3) (item 8), NOT SHOWN. If every input is common, (7) is $0\le0$.

## Item 17. What CA3 needs: (9) and (10)

**PROVED (rederived).** (9): split $\mu_{s,h}=\lambda_h+\rho_{s,h}$. The remainders have total mass $\|\mu_{B,h}-\mu_{A,h}\|_{\rm TV}$, and $|G_{s,h}F|\le1$. So the sup over $F$ moves by at most $U_K$. Gauge averaging keeps the sup, since both laws are gauge invariant. The normalisation bound: divide by the larger mass, and $|Z_A-Z_B|\le\widetilde U_K$ by positivity. (10): telescope, then exchange the sums. With $e_j\lesssim\rho^{j}+j^{-p}$, the first moment is finite exactly when $p>2$. $p=(\kappa_0-4)/2\ge3$ for $\kappa_0\ge10$ (III 53901-53903).

**Verdict: HOLDS** under the cited positivity hypothesis (I 156837-156857, "Proof outstanding", unread here).

**What CA3 needs (my statement).** (a) The normalised chart estimate $U_K$, which includes (8) at each reading level and the unpaired masses, as a relative bound. (b) A price for $J_K$. A displacement bound such as (5) cannot give it for bounded Borel $F$: two distinct point masses are at TV distance 2. So $J_K$ needs either $G_{B,h}F=G_{A,h}F$ $\lambda_h$-a.e., or a change of variables that moves the displacement into the density with its Jacobian. **ARGUED:** where the box reads only raw coordinates, $G_{B,h}F=G_{A,h}F$ at every common point (item 11). So the content of $J_K$ sits at the same non-raw inputs as the content of (5). (c) Adjacent bounds $e_K$ with $\sum_K Ke_K<\infty$, or a direct all-pairs bound with a summable tail. (d) Constants fixed before $K_0$.

## Summary of verdicts

| Claim | Verdict | Non-vacuous? |
|---|---|---|
| One-site estimate | HOLDS AFTER CORRECTION (framed $D$ needs common seam frames) | test never fires on the net subclass (item 5) |
| (1) on the finite net | HOLDS | not shown |
| $16L^{-3}\epsilon$ on a clear filed row | HOLDS | **vacuous**: $D=0$ for every admitted pair (item 11) |
| $d_\perp$ extension | HOLDS | not shown |
| (2), one-crossing response, (4) | HOLD (as statements about QC3) | map statements; native pairs not shown |
| (3) | HOLDS on its pattern | not shown; ARGUED obstruction (item 8) |
| Formation count | HOLDS | count only |
| (7) | HOLDS under its hypotheses | as for (3) |
| (5) to (6) | HOLDS AFTER CORRECTION | (6) is $0\le C\ell_n$ on clear rows |
| (9), (10) | HOLD | CA3 open |

Ladder correction for CA2b: "PROVED on stated subclasses (row 1738, checked 1756): (2), one-crossing response, (3) on its pattern, (1), formation count, (7). The clear-row subclass is vacuous ($D=0$). No subclass is shown to contain an admitted pair with a real displacement. OPEN: (5) at rows that read a non-raw input."

RESULT: HOLDS AFTER CORRECTION. (1), (2), the one-crossing response, (3), the formation count, (7), (9) and (10) hold by hand. The clear-row subclass is vacuous: there every input, the middle pivot included, is a common raw coordinate (O 17525-17528, Y 75990-75993), so D=0 and (6) reads 0 <= C_cut l_n. K_L >= L+3(L^2-1)/(2L) > L+2, so the one-site displacement test never fires under (1). No subclass has an exhibited admitted pair with real displacement. Open content of (5) and of J_K in (9): non-raw inputs (box fields, ejected multipliers, restored fields, lower graphs).

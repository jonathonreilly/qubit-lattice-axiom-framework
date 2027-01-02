# Report H6: referee check of work/t17/curl-floor.md

**Verdict: correct with changes, given the four cited inputs. The changes are four small ones of wording (section 5, points 1 to 4); none touches an estimate. I found no error.**
The statement itself is not in the record for the November family. Its Step 1 is there twice, once in a stronger form, and Steps 2 to 6 are the October argument.
The power -5 in the corollary can be improved to -2. The text finds no low value of y, so it proves nothing about a gap.

"Derived" means that I did the step myself by hand. "Read" means that I only read it. Nothing below is of the kind "I could not follow".

Short names:

- CF = work/t17/curl-floor.md
- PLAN = record/library/next-plan-2569-astra63.md, C0 = its check next-plan-2569-astra63-check.md
- P = record/library/plan-2569-P-astra63.md, CP = record/library/plan-2569-P-carbon-check.md
- E = record/library/plan-2569-E-astra63.md
- A = record/ym4d-fresh-attack-astra63/build.md, B = record/ym4d-fresh-attack-b-astra63/build.md, S = record/ym4d-link-cov-astra63/solution.md (November notebooks, unreviewed unless said)
- T = record/ym4d-method-transfer-astra63/transfer.md (October notebook, unreviewed)

## 1. The steps, one by one (all derived)

**Step 0 (CF:39-51): correct.**
- The sum of (A_n + iY) n is (tau + iy, X), and f_n(i) = A_n + iY for every s_n. The Moebius determinant is Y(1 + c_n^2) > 0.
- |A_n| <= 4y and Y = y/6 give |c_n| <= 25. So the poles lie at |z| >= 1/25, outside the interval |z| <= cb/y.
- Density: at fixed z, d f_n / d s_n = 1 + O(|z|), and four of the six null vectors are independent. This gives the bound C b^(-4).
- Jensen: the left side log|q(i)| is the same number for every choice of the s_n. So one may first average the inequality over the s_n and then use Jensen for the product of the Poisson measure on the interval and the law of the s_n. The result is (theta/2) log(C_1/lambda). The constants are numbers.
- Small numerical test with c = 0.001 (work/attack2/h6/sanity.py): the points stay inside 0.14 b, the derivatives lie between 0.97 and 1.03.

**Step 1 (CF:53-68): correct, one line to add.**
- Order of the constants: first C_1 and c_1 of Step 0, then C_5 and C_4, then C_6. None of them depends on p, on a = <Omega, B Omega>, on the phase or on the state x.
- y = C_6 r (1 + Er + sqrt(K_p)) >= r always, since C_6 >= 1. So Step 0 with b = r and the smoothing over radius r are always allowed.
- Numbers: the cut vector has expectation at least (sqrt(15/16) - 1/32)^2 = 0.878. The integral of I2 from y on is 2C (r/y) sqrt(E'y). And (r/y)^2 (1 + Ey + K_p) <= 1/C_6^2 + 1/C_6.
- The result holds for all a in (0,1], not only for small a, because K_p >= 1 absorbs log 2.
- *To add (i), CF:64-66.* A'' commutes with stress words only weakly between vectors of D, because R' is only a norm limit of polynomials in S'. I2 also needs <x, A_l x> -> <Omega, A Omega>. One line is enough: for xi in D and a word W, <xi, A_l W Omega> = <W* xi, A_l Omega> + o(1) -> <Omega, A Omega> <xi, W Omega>; then use density and |A_l| <= 1.

**Step 2 (CF:70-80): correct.**
- Total width: sum of (j+1) 2^(-j) is 4, and the other part is at most 2(B-1)/log 2. So D_0 = C B_0.
- One smooth factor makes the infinite convolution smooth. For |E| <= v/(2 D_0) the transform is at least cos(1/2) > 1/2.
- The shift by e costs a factor 2 in energy, which the width 2 C_h/(2^j v) pays for. The bound for F* uses the transform at H + e, which is only better.
- The cross term of W_13 and W_23 vanishes by a half turn. The lower bound is 1/(2 sqrt(C D_0)).

**Step 3 (CF:82-84): correct, one line to add.**
- Time differences are at most 2(D_0+1)/v < R. The norm of g_R is C R^5, so |Q Omega| <= C(B_0) v^(-5) w(v).
- Integration by parts of -|x|^2/2 against W_12 gives x_1 T_02 - x_2 T_01. This rotates W_13 into W_23 and W_23 into -W_13, so W_13 + i W_23 has eigenvalue +1 or -1. The adjoint has the opposite sign.
- *To add (ii), CF:34-35 and 84.* The cited identity is for words with compact frequency. It passes to D by continuity in the norms |(1+H)^k .| and by density (P:198).

**Step 4 (CF:86-97): correct, two words to add.**
- Order of the choices: B_0 fixes D_0, C, c, the radius C(B_0)/v and K_0; then lambda; then mu; then the smallness of v^(-5) w(v). No circle.
- Domains: x has bounded energy, so it lies in D. F_-, Q_-, R_1, R_2 map D into D. So (a) and both terms in (e) are products on D, and |G| <= lambda^(-1/2) extends by closure.
- The polynomial energy bounds of the fields, which depend on the phase and on v, are used only to define R_1 and R_2 on D (P:222-235). No estimate of Step 4 contains them. So c(B_0) really depends on B_0 only.
- Contradiction in (e): c_1/2 on the left, at most c_1/8 + c_1/8 on the right.
- *To add (iii), CF:88.* Say that the integral of p is 1. It is used in (b) and (d).

**Step 5 (CF:99-103): correct.**
- Both identities follow from sum (j+1) 2^(-j) = 4. The induction gives z(2^(-n) u) > A + 2n.
- No sum diverges when m_phys = 0: then 0 < w(v) <= w(2^j v) <= C (1 + 2^j v)^k. When w(v) = 0 there is a gap and nothing is claimed.
- w(v) <= C v^(5 + 2/log 2) gives y(t)^2 <= C t^(-4/log 2) -> 0. Then (6.3) at P:304-306 gives l(t) -> 0 < kappa, and PLAN:63-64 gives m_phys > 0.

**Step 6 (CF:105-110): correct.** (J+1)/L <= 2.89, better than the 5 in the text. The tail is C 2^(-J) (2 + log t + log L + J) with 2^(-J) <= (1 + log t)^(-2). The constant is e^(-4A-12), as stated.

## 2. The inputs I1 to I4

- **I1.** The cited lines (P:190-237, 267-279; check CP:148-151, 157) are for V = V^*. They already treat a time smear at a sharp spatial point (P:192, locality P:198). I derived the version for V V^*: the k-fold commutator of H with S is i^k times the integral of g^(k) V_s V_s^*, the weighted integration by parts sees only |V_s^* x|, and lambda S - (1-R) = (Q-1) R (Q-1). So CF:28-29 is right. The record also has the case of general V: A:34119-34199 and A:34234 (time smears at fixed spatial points); record/library/check-november-pressure-carbon.md:70, 82, 164 reports that part as verified.
- **I2.** The cited lines (P:247-257; check CP:154-156) treat a smoothed 1 - R. I derived the estimate for a general bounded A: it uses only |A| <= 1, commuting translates, derivatives of size C/r and H +- P_i >= 0. It does not use what A is made of. The limit for l -> infinity is the point (i) above.
- **I3.** PLAN:314-321 (11) and next-plan-2524-astra63.md:320-338 (5.6) say what is used, up to the sign that CF leaves open. The check calls it "an exact identity of smeared operators" (next-plan-2524-astra63-check.md:140). So separated supports are not needed. *Wrong line in CF:33 (iv):* the verdict on (11) is at C0:55. Line 57 is the Fourier estimate (12), which CF does not use.
- **I4.** (6.3) at P:304-306, check CP:161-162. (4.2) at P:163-169, check CP:144. (1) at PLAN:61-66, check C0:39-67. The step to the full Hilbert space is C0:69 (HOLD); it needs the stress tensor to implement the symmetries on every field, and a nonzero stress at short distance. w(b) > 0 for all b > 0 when m_phys = 0 follows from PLAN:50. All read, not derived.

## 3. Test cases (derived, short)

| Case | What the text says there | Result |
|---|---|---|
| Free photons | w = c v^5, B = 1 + 20 log 2 < B_0, y constant | consistent |
| Free massive field | w = 0 below 2m, Z infinite, gap. Just above the threshold (excess d) w is about d^3.5, z about 3.5 log(1/d), B about 7 log(1/d) | consistent, B large where w is small |
| Conformal theory | w = const sqrt(C_T) v^5 and B does not see C_T. So Step 4 claims a universal lower bound on C_T | credible, see below |
| Asymptotically free theory with an infrared fixed point | gapless, y tends to a constant near the free value | consistent |
| Gapped theory plus a decoupled massless one, full stress | w^2 is the sum, so at least the massless part | consistent |
| The same with the stress of the gapped factor only | the stress does not rotate the other factor, I3 and I4 do not apply (C0:76) | no contradiction |
| Measures without a local theory: w = eps v^5 with tiny eps; the atoms of P:515-541 with y about 1/log t at late dips | both violate the theorem; for the atoms Z at the dips grows like log log t (sanity2.py) | no contradiction. The proof really uses locality and the rotation charge. The scalar inequalities of P do not exclude the atoms (P:540), the theorem does |

On C_T: with a small C_T the exchange of the stress tensor in its own four-point function gets a coefficient of size 1/C_T, which crossing must bound. Numerical bootstrap for parity-preserving theories in three dimensions finds such a lower bound without further assumptions ([arXiv:1708.05718](https://arxiv.org/abs/1708.05718)). In four dimensions I know only bounds that assume a scalar operator ([arXiv:1009.2725](https://arxiv.org/abs/1009.2725), [arXiv:1009.2087](https://arxiv.org/abs/1009.2087)). I saw the abstracts only. Letting C_T go to zero also makes the charges too small to act, which is the mechanism of Step 4.
I found no example with a local stress tensor that contradicts the theorem or the corollary.

## 4. Was it already in the record?

**The full statement: no.** I searched FINISH.md, library/ and the five run folders for a floor on the curl or shear reading at every late separation, and for iterated logarithms. For the November family there are weaker or different statements:

- P:405-409 (8.2), checked CP:176: y(t) >= c' exp(-C' sqrt(1 + log(t/t_*))). The best checked floor so far. CF:21 quotes it correctly.
- B:4350-4359 (AW.1), unreviewed: w(v) >= c v^(5+delta) at every small v, for each delta > 0. Same type of statement, weaker than (8.2).
- B:4376-4388 (AW.4), (AW.5), unreviewed: w(v) >= c v^5 at "good" scales, and for any eps_j -> 0 the dyadic scales where the curl reading is below eps_j have density zero. **So a floor like L^(-5) was already claimed at almost all scales. CF changes "almost all" into "all late".** AW.4 is Step 4 with polynomial instead of summable logarithmic growth.
- B:4175-4181 (AT.3), unreviewed: gap if and only if t^10 Q_L(t) -> 0, for the same curl reading. The version at one separation needs weighted earlier readings.
- S:4265-4275 (267') and B:14106-14116, unreviewed: constant floors, but with a bounded or weighted history.
- next-plan-2579-astra63.md:232-235 (5.3), checked (its check :94-98, :529): a floor for a weighted sum over neighbouring scales, not for one scale.

**Step 1: yes, twice.**
- S:6919-6926 (439') is Step 1 for every local 0 <= Q <= 1 and every rE, with the same power 2/3. The proof (S:6834-6917) is the same up to the choice of the analytic discs.
- A:46309-46342, Theorem 1410 (3030), is stronger: |P_E Q P_E| <= C e^(C r E) <Omega, Q Omega>^alpha, a power instead of exp(-c log^(2/3)). I derived this proof with its lemmas (A:46174-46251) and found it right. Where CF uses Step 0 it needs only time translations; the rest is a locality argument like I2. So it is a second support for Step 1, and could replace Steps 0 and 1.
- Both are unreviewed. CF does not mention either.

**Steps 2 to 6: the October argument**, T:31123-31295, (1796)-(1806), as CF:3 says. The transfer to the November inputs is new and correct.

**A stronger October claim that CF does not mention.** T:42862-42936, (2405) and (2411): T^8 X(T) <= c_2 at *one* separation already gives a gap of order 1/T, with no logarithm at all, "Thus the log losses in the sufficient criterion (1803) at one separation are unnecessary with the additional null-plane results". It is conditional and unreviewed and rests on a long chain about null planes, (2397) T:42717-42773 and (2400) T:42776-42859. I did not check that chain, and I found no version of it for the November family. If it holds and carries over, CF is superseded: then y(t) >= c for every t in a gapless phase, and liminf y = 0 is enough. This bears on CF:114.

## 5. Changes and possible improvements

Needed (all small):

1. CF:64-66: add the line on the limit of A_l (point (i)).
2. CF:34-35, 84: say how the charge identity passes from words to D (point (ii)).
3. CF:88: say that p has integral 1 (point (iii)).
4. CF:33: cite C0 line 55, not 57 (point (iv)).

Worth changing:

5. **Better power, derived.** Let N(v) be the integral of s over s <= v^2 against the spin-two measure rho. From E:26-31 (1), checked in plan-2569-E-astra63-check.md:50 and 75: w(v)^2 <= (pi/9) v^6 N(v), and y(t)^2 >= c t^4 N(v) for vt <= 1 (use only momenta between 1/t and 2/t). So w(v)^2/v^10 <= C y(t)^2 (vt)^(-4) e^(2vt) for all v and t. With this instead of CF:107, Step 6 gives **y(t) >= c L(t)^(-2)**. This is the November form of T:31262-31268 (1803). sanity.py tested the two inequalities on random spectra.
6. **No phase-dependent t_*, derived.** Let M(t) be the weighted history of P:335, the supremum of (t'/t)^(d-5) y(t') over 0 < t' <= t. Take J with 2^J >= 1 + log^+ M(t), a = J+1, u = 1/(ta), and for j > J use w(v)^2 <= e^2 v^10 y(1/v)^2 with 1/v <= t. The same sum gives, for every t > 0 in a gapless phase, y(t) >= c (1 + log(1 + log^+ M(t)))^(-5), or power -2 with point 5; c depends only on d. This is the direct improvement of the first inequality in P:407. It shows that the double logarithm is only the price for large earlier readings: if y is bounded, the floor is a constant. T:31299-31311 has the same remark for the October readings.
7. CF:21, "no condition on other times": t_* contains the a priori bound y <= C t and the polynomial bounds, so it depends on the phase. That is stated in the corollary, but one cannot test a measured t without knowing t_*. Point 6 repairs this.
8. Mention S:6919-6926, A:46309-46342, B:4350-4388 and T:42929-42936 as earlier or related claims.

What it is worth: in a gapless phase the late dips of y cannot go below a power of a double logarithm. Free photons satisfy this. The missing part, a proof that Yang-Mills has a late low value (statement E of PLAN:54), is untouched.

## 6. What I checked and what I only read

- Derived by hand, three passes: Steps 0 to 6; I1 for V V^*; I2 for a bounded local A; the commutator in I3; points 5 and 6; A:46174-46342.
- Numbers (sanity.py and sanity2.py, two seconds): the maps in Step 0, the two identities of Step 5, the sum in Step 6, the two inequalities of point 5, the massive threshold, the atoms of P:515-541.
- Only read: the premises of the November construction, theorem (1) of PLAN and its check, (4.2) and (6.3) of P, the step to the full Hilbert space, all claims quoted from B, S and T.
- No Lean was run. No other file was changed. Files made, all in work/attack2/h6/: report.md, sanity.py, sanity2.py, grepnotes.py, ctxgrep.py.

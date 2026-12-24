import io
P='work/new/'
def rd(f): return io.open(P+f,encoding='utf-8').read()
def wr(f,s): io.open(P+f,'w',encoding='utf-8').write(s)
def sub(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:110])
    return s.replace(a,b)
s=rd('appB.md')

# --- conventions: the letter K
s=sub(s,"Distances of sites are maximum distances. Haar measures are probability measures.\n",
"Distances of sites are maximum distances. Haar measures are probability measures. (K_m is a kernel; K without index is the exponent in the bound r <= L^K in Theorem 8 and B.2 to B.9, an integer in the proofs of Corollaries 8.3 and 8.4, and the range of distances in Theorem 11.)\n")

# --- (R1): which sentences are used where
s=sub(s,"only the noise density n_m contains beta_{m+1}. (This sentence is used only in B.11 to B.14.)",
"only the noise density n_m contains beta_{m+1}. (These two sentences are used only in B.11 to B.14.)")

# --- Theorem R
s=sub(s,"**Theorem R (CITED).** Let the calendar satisfy the requests of the release. For every N >= 0",
"**Theorem R (CITED).** Let the calendar satisfy the requests of the release; they are the conditions (P1) to (P6) below. For every N >= 0")

# --- (R2): normalisation of the rows
s=sub(s,"and sum_i |a_{p,i}| e^{sg |w_i|} is bounded by the path bound. kept(p) means",
"and sum_i |a_{p,i}| e^{sg |w_i|} is bounded by the path bound. The rows are normalised at momentum zero: let (R_0)_{p p'} be the sum of the a_{p,i} over the i for which p_i has the orientation p' (p, p' run through the six orientations of plaquettes); then R_0^T R_0 = (1 - c_d) . 1. (This is used only in B.14.) kept(p) means")
s=sub(s,"the densities in `RG/PathActions.lean`, `RG/Masks.lean`, `RG/Activities.lean`, the number nu in `Lattice/Support.lean`.",
"the densities in `RG/PathActions.lean`, `RG/Masks.lean`, `RG/Activities.lean`, the number nu in `Lattice/Support.lean`. The normalisation of the rows is `metric_zero` in `RG/PathActions.lean`; it is a field of `PathData.Bounds`, which is demanded for every N, every period and every level.")

# --- choice of the calendar, Lemma B.0
i=s.index("*Choice of the calendar.* L = log B as in Section 5.")
j=s.index("**Theorem 8 (PROVED from Theorem R and Z.minLength = 0).**")
new = r"""*The conditions on a calendar.* L = log B as in Section 5, and sig_m = log d_m (this letter only here), so b_m = B + g sig_m. The release's theorem has this order of choices.
First come J_0 >= 4, the constants for all values of J, the odd block sizes l(J) >= 3, which do not decrease in J, and four functions, the *delays* shells(J), growth(J), betaEntry(J), scaleEntry(J, .), each of which may be replaced by a larger one. Then B is chosen. It is *admissible* if B > 1, betaEntry(J_0) <= B, and x^{-1/2} exp((log log x)^2) <= 1 for all x >= B.
Then there is a list Z of requests, that is, numbers readyHere(J), functions window(J,sig) with window(J,sig)/sig -> 0 for sig -> infinity, and a number Z.minLength, such that the conclusion holds, for all N and all periods, for every calendar that satisfies Z. This means: J_0 = J_1 <= J_2 <= ..., J_{m+1} <= J_m + 1, J_m -> infinity, l_m = l(J_{m+1}), the periods s_0 < s_1 < ... are multiples of 4, and for all m and i

 (P1) betaEntry(J_{m+1}) <= b_m; and scaleEntry(J_{m+1},B) <= sig_m if J_{m+1} > J_0;
 (P2) s_i >= Z.minLength;
 (P3) with J = J_{m+1}: s_i d_m >= shells(J) (1 + M_m + M_{m+1})^{growth(J)}, s_i d_m >= 100 (M_m + 1), and s_i d_{m+1} >= 100 ((J + 3) l(J) + 1);
 (P4) for every J >= J_0 there is a k with readyHere(J) <= sig_k, window(J,sig_k) <= k, and J_i = J for all i with |i - k| <= window(J,sig_k);
 (P5) log l_m / sig_m -> 0 for m -> infinity;
 (P6) every integer divides s_i for infinitely many i.

*(Where it is in the release:* `Rolls`, `Delays`, `Bar`, `Wait`, `Paid` in `Price/Intent.lean`, `Calendar.Fits` in `RG/History.lean`, `AsDivisors` in `PhysicalNext/RG_NEXT_COMPLETE_REPEATABLE_NONLINEAR_STEP/Pane/Divisors.lean`. The other fields of `Fits` concern only the numbers that are fixed before B, or follow from b_m >= B.)

*Choice of the calendar.* Take betaEntry so large that (K1) holds, and scaleEntry(J,B) >= 300 log B:

 (K1) ka_m <= log log b_m for all m.
 (K2) J_{m+1} = J_0, hence ka_m = ka_0, for all m <= m_*, where m_* is the least m with d_m >= B^{200}. (If J_{m+1} > J_0 then d_m >= B^{300}; but d_m <= ka_0 B^{200} for m <= m_*.)
 (K3) With the constant C_0 of Lemma B.0, which is fixed before B, every power of two s >= L^{C_0 + 1} is a period.

(K3) follows from the next lemma, with M' = the least integer >= C_0 L^{C_0}, if Z.minLength = 0 (a power of two s >= 4(M' + 1) is one of the numbers 4(M' + i + 1)).

**Lemma B.0 (calendars; PROVED).** Fix the data that are chosen before B. There are B_1, C_0 such that for every admissible B >= B_1, every list Z of requests and every integer M' >= Z.minLength + C_0 L^{C_0} there is a calendar with the periods 4(M' + i + 1), i = 0, 1, 2, ..., that satisfies (P1) to (P6).

*Proof.* For J >= J_0 and sig >= 0 put

  bill(J,sig) = shells(J) (1 + c + c')^{growth(J)} + 100 (c + 1) + 100 ((J + 3) l(J) + 1),   c = ceil(log^2(B + g sig)),   c' = ceil(log^2(B + g (sig + log l(J)))).

 For J = J_{m+1} and sig = sig_m we have c = M_m and c' = M_{m+1}. So (P3) holds if bill(J_{m+1},sig_m) <= s_i d_m. For fixed B and J the bill grows like a power of log sig. So for every J > J_0 there is a number sig*(J) such that for all sig >= sig*(J)

  betaEntry(J) <= B + g sig,   scaleEntry(J,B) <= sig,   log l(J) <= sig/J,   bill(J,sig) <= e^{sig}.

 *The stages.* Put J_1 = J_0. If J_1, ..., J_m are chosen, then sig_0, ..., sig_m are known. Put J_{m+1} = J_m + 1 if sig_m >= sig*(J_m + 1) and the condition in (P4) for J = J_m holds with some k such that k + window(J_m,sig_k) <= m; otherwise put J_{m+1} = J_m. This sequence leaves every stage J. For suppose that J_i = J for all i >= i_0. Then i log 3 <= sig_i <= i log l(J) for these i, because the block sizes do not decrease. So window(J,sig_k) = o(k), and every large k satisfies the condition in (P4); and sig_m -> infinity. So the sequence leaves the stage J, a contradiction. Hence J_m -> infinity, and (P4) holds.
 *The conditions.* Let J = J_{m+1} > J_0. When the sequence entered the stage J, sig was at least sig*(J), and sig_m increases with m. So (P1) holds; log l_m <= sig_m/J_{m+1}, which gives (P5); and bill(J,sig_m) <= e^{sig_m} = d_m, which gives (P3).
 Let J_{m+1} = J_0. (P1) is betaEntry(J_0) <= B. The numbers shells(J_0), growth(J_0) and l(J_0) are fixed before B, and log(B + g sig) <= L + log(1 + g sig). So bill(J_0,sig) <= C_0 L^{C_0} e^{sig} for all sig >= 0, if C_0 is large. For sig = sig_m the right side is at most M' d_m <= s_i d_m. This is (P3).
 (P2) is clear. (P6): for integers c >= 1 and z >= 0 the number c (M' + z + 1) is M' + i + 1 for an i >= z. []

(The proof is that of the lemma `Wait.engine` in `Pane/Divisors.lean`, with one change. There M' is the maximum of the bills over the whole first stage, and nothing is known about its length. If one keeps the factor d_m, a power of L is enough. This is Lemma 1072 of the draft.)

*Z.minLength = 0 (READ OFF).* This is not in a statement of the release: its theorem says that Z is longer than any given list, not that Z.minLength is small. I followed all constructions of lists of requests on the way to the theorem. They copy the field `minLength` or take the maximum of two such fields. Two places in the release can raise it, `Progress/JOINT_CALENDAR/Period.lean` and `cushion` in `Push/PRICE_COMPILER/Post.lean`; neither is used on this way. So starting from a list with minLength 0 one gets Z.minLength = 0. Referees N and W followed the same way independently: `himalayasV`, `ballyUV`, `franchise`, `revolving`, `tabled`, `served`, `honoured`, and `sponsored`, `y_stead`, `y_tour`, `glide`; every step copies the field. It is a property of the proofs in the release, not of its theorem; a formal use would have to restate these lemmas with the additional conclusion.

"""
s=s[:i]+new+s[j:]

# --- Appendix introduction
s=sub(s,"and one remark on its source (the last paragraph before Theorem 8).",
"and one remark on its source, READ OFF (the last paragraph before Theorem 8).")

# --- B.9 (e): W(0) = 1
s=sub(s,"so it is diagonal; and by the permutations of the axes it is a multiple of 1.\n",
"so it is diagonal; and by the permutations of the axes it is a multiple of 1. By the normalisation of the rows in (R2) this multiple is 1 + O(e^{-L^6}); the error comes from the rows being cut at the length L^8. (The value is used only in B.14.)\n")

# --- B.10, B.11: third and fourth sentence
s=sub(s,"agree up to the couplings (third sentence of (R1); Remark 6 in B.11","agree up to the couplings (third and fourth sentence of (R1); Remark 6 in B.11")
s=sub(s,"If one does not want to use the third sentence of (R1), choose the subsequence","If one does not want to use the third and fourth sentence of (R1), choose the subsequence")

# --- Corollary 8.3: w
s=sub(s,"so the variance cannot be normalised to 1 with an observable that is the same for all N. Found by referee P.)",
"so the variance cannot be normalised to 1 with an observable that is the same for all N. Found by referee P. By the normalisation of the rows in (R2) w = 1 + O(e^{-L^6}); the proof does not need this.)")

# --- B.12
s=sub(s,"The proof also uses the third sentence of (R1), the convergence of the couplings beta_m,","The proof also uses the third and fourth sentence of (R1), the convergence of the couplings beta_m,")
s=sub(s,"lead to the same theory is not shown. The convergence on X is part of the release:\n","lead to the same theory is not shown. The convergence on X is taken from the release:\n")
s=sub(s,"**(CONV) (CITED).** Fix the calendar, s and m.","**(CONV) (CITED for the calendars of the release, READ OFF for those used here).** Fix the calendar, s and m.")
s=sub(s,"For the periods of Lemma B.0 I read off from the proof (`freakFare`, `offers`) that it works for every calendar that satisfies the list Z and the condition `AsDivisors` (every integer divides arbitrarily late periods; true for the periods 4(M' + i + 1)).",
"For the periods of Lemma B.0 I read off from the proof (`freakFare`, `offers`) that it works for every calendar that satisfies (P1) to (P6).")
s=sub(s,"the list Z that belongs to `freakFare` has minLength 0 for the same reason, which referee R followed through the source.",
"the list Z that belongs to `freakFare` has minLength 0 for the same reason, which referees R and W followed through the source.")
s=sub(s,"**Corollary 9.2 (the isotropic theory on the same trajectory; PROVED from the same inputs).**",
"**Corollary 9.2 (the isotropic theory on the same trajectory; PROVED from the same inputs and, for the number 1/100, the doubling step of the brief).**")

# --- B.13
s=sub(s,"**(FB) (CITED).** For every d >= 0","**(FB) (CITED for the calendars of the release, READ OFF for those used here).** For every d >= 0")

# --- B.14
s=sub(s,"Uniformly in the cutoff it is that of free gluons, up to a normalisation constant, which does not depend on the distance but may depend on the cutoff, and a factor 1 + o(1) for B -> infinity.",
"Uniformly in the cutoff it is that of free gluons, times a normalisation constant that depends only on B, and up to a factor 1 + o(1) for B -> infinity.")
s=sub(s,"**(INS) (CITED).** Let the first stage","**(INS) (READ OFF: general lemmas of the release, for calendars that its final theorem does not use).** Let the first stage")
s=sub(s,"  Cov_N( O_N(x), O_N(x + t e_3) ) = (1 + de) H_0^{-4} w_N^{-2} FF(t),   |de| <= eps_K(B).     (B.22)\n\n Cov_N is the covariance under <.>_N, and w_N in [c_2,C_2] is the number with W(0) = w_N . 1 in (G2). With T = t/s",
"  Cov_N( O_N(x), O_N(x + t e_3) ) = (1 + de) H_0^{-4} FF(t),   |de| <= eps_K(B).     (B.22)\n\n Cov_N is the covariance under <.>_N. With T = t/s")
s=sub(s,"*Step 3 (the Gaussian two-point function).* Let Lam be the box",
"*Step 3 (the Gaussian two-point function).* Let w_N be the number with W(0) = w_N . 1 in (G2). By part (e) of the proof of Theorem 8, w_N = 1 + O(e^{-L^6}). Let Lam be the box")
s=sub(s,"Claim 2 and (B.23) give Cov(q_x(Y), q_{x'}(Y)) = (1 + o(1)) w_N^{-2} FF(t) for s <= t <= Ks.",
"Claim 2, (B.23) and w_N = 1 + o(1) give Cov(q_x(Y), q_{x'}(Y)) = (1 + o(1)) FF(t) for s <= t <= Ks.")
s=sub(s,"up to C L^6/H_0, so it is (1 + o(1)) w_N^{-2} FF(t).","up to C L^6/H_0, so it is (1 + o(1)) FF(t).")
s=sub(s,"  Cov_N(g_x(U_0), g_{x'}(U_0)) = (1 + o(1)) w_N^{-2} FF(t).\n","  Cov_N(g_x(U_0), g_{x'}(U_0)) = (1 + o(1)) FF(t).\n")
s=sub(s,"So Cov_N(H_0^2 Th_x(U_0), H_0^2 Th_{x'}(U_0)) = (1 + o(1)) w_N^{-2} FF(t).","So Cov_N(H_0^2 Th_x(U_0), H_0^2 Th_{x'}(U_0)) = (1 + o(1)) FF(t).")
s=sub(s,"For every N the factors H_0^{-4} w_N^{-2} cancel in the quotient, and by (B.23)","The factor H_0^{-4} cancels in the quotient, and by (B.23)")
s=sub(s,"at distances comparable with s it is a constant times that of three free gluons with shifted momenta, up to a factor 1 + o(1); and it decays at the rate (1 + o(1)) 2 pi/(2s), the energy of two gluons. This is the second limit in Misumi's conjecture (B.11), L m_n -> 2 pi, for the field tr F^2 itself. All this rests on the cited theorems of the release. It says nothing about large s.",
"at distances comparable with s it is, for every cutoff and in the limit, H_0^{-4} times that of three free gluons with shifted momenta, up to a factor 1 + o(1); and it decays at the rate (1 + o(1)) 2 pi/(2s), the energy of two gluons. This is the second limit in Misumi's conjecture (see Section B.11), L m_n -> 2 pi, for the field tr F^2 itself. All this rests on the cited theorems of the release and on what is read off from its lemmas. It says nothing about large s.\n   (The inputs have to hold for one and the same history, with J_0 >= 7. They do: `freakFare` is stated for every first stage >= 4 and gives, with `rodB` (`FullVolume/Stage/Rods.lean`), a history with the properties used for Theorem R and (CONV); and `squad` accepts this history and every choice of reference levels with d + 3 <= J_{r_d}. The list Z has minLength 0 on this way too, which referee W checked. All this is READ OFF. The constants of Theorem 8 are then those that belong to this J_0.)")
s=sub(s,"3. *Not shown:* that the limit does not depend on the subsequence. (B.22) determines the two-point function only up to the number w_N, which lies in [c_2,C_2] and may depend on N, and up to a factor 1 + o(1). (w_N is a function of the coefficients of the rows at level zero. If (CONV) is used for this calendar too, they converge, and only the factor 1 + o(1) is left.) For more one would need",
"3. *Not shown:* that the limit does not depend on the subsequence. By (B.22) any two limits of the two-point function agree, at separations between s and Ks along the base, up to a factor 1 + o(1) for B -> infinity; for a fixed B they could still differ. (Until round 23 (B.22) contained a number w_N in [c_2,C_2] that might depend on N. Referee W saw that the release normalises the rows, so that w_N = 1 up to a tiny error.) For more one would need")
wr('appB.md',s)
print('ok', s.count('w_N'), s.count('minLength'))

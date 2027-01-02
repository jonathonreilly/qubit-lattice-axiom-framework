# Repairs of Section B.13 after referee S, and the cross-references. Run once, from the base folder.
import io
def rd(p): return io.open(p,encoding='utf-8').read()
def wr(p,t): io.open(p,'w',encoding='utf-8').write(t)
def edit(path, pairs):
    t=rd(path)
    for i,(a,b) in enumerate(pairs):
        n=t.count(a)
        assert n==1, (path,i,n,a[:90])
        t=t.replace(a,b)
    wr(path,t)
S0='work/new/sec0.md'; A='work/new/appB.md'; S7='work/new/sec7.md'; S9='work/new/sec9.md'
edit(A,[
# intro
("Here these bounds are carried over to the thin twisted torus, and N4 follows in the form in which it is stated there: limits along subsequences, and exponential decay that is uniform in the cutoff.",
 "Here these bounds are carried over to the thin twisted torus. The result is the statement of N4, limits along subsequences and exponential decay that is uniform in the cutoff, for the fields and the trajectories of the release in place of those of your file; see Remark 1."),
# words
("or a continuous function F in some AA^M whose links satisfy a_i + c_M < y_3 < b_i - c_M.",
 "or a function F in some AA^M (bounded, Borel, gauge invariant) whose links satisfy a_i + c_M < y_3 < b_i - c_M."),
# Step 4
("*Step 4 (proof of (b)).* For every finite set of links of T_M choose a countable set of continuous gauge-invariant functions that is dense in the maximum norm. By (ii),",
 "*Step 4 (proof of (b)).* Let F, F' in AA^M be functions of the same k links of T_M, and N > M. Given U_{M+1} and the tags of the step to level M, the values of U_M on these links are v_e Q_e with independent v_e, whose densities are at most e^{2 c_p beta_{M+1}} <= e^{4 c_p b_{M+1}} by (R1). The Haar measure does not change under v -> v Q_e. So for all N > M\n\n  sup |K_{M,N}F - K_{M,N}F'| <= e^{4 c_p b_{M+1} k} int |F - F'| dHaar.     (B.21')\n\n For every finite set of links of T_M choose a countable set of functions in AA^M of these links that is dense among all of them in the L^1 norm of the Haar measure. By (ii),"),
("locally uniformly with all difference quotients; by (i) then <w>_N converges for all words.",
 "locally uniformly with all difference quotients; by (i) and (B.21') then <w>_N converges for all words."),
# Step 5
("By (B.7), which holds for words with the same proof, <w,w'> = lim <th(w)* . w'>_N is a positive semidefinite form on WW_+. The translations ta_t, 0 <= t in DD, act on the completion HH_0^ of WW_+ as self-adjoint contractions T_t >= 0 (the sequence",
 "By (B.7), which holds for words with the same proof, <w,w'> = lim <th(w)* . w'>_N is a positive semidefinite form on WW_+.\n *Translations.* Let w be a word and 0 <= t in DD. If M' >= M, a factor F in AA^M of w may be replaced by K^_{M,M'}F: the functions K_{M,M'}F of the theories in the subsequence converge to it uniformly, so by (i) this changes the means of all words that contain w only by o(1); and w stays a word with the same slabs, because the links of K^_{M,M'}F are at distance <= c_M - c_{M'} from those of F. Do this for all factors of this kind, with one M' such that t is in (2/d_{M'}) Z, and then translate by t. The result is again a word; call it ta_t w. (K^_{M,M'}F need not be continuous if F is: the mean of a blocked link jumps where the kernel goes over from its regular case to the others. So words with continuous factors only would not be enough. Found by referee S.)\n The ta_t, 0 <= t in DD, act on the completion HH_0^ of WW_+ as self-adjoint contractions T_t >= 0 (the sequence"),
(" The continuous functions F in AA_+ define vectors that are dense in HH, because |[F]|^2 <= om(|F|^2), and by (a) of Corollary 8.2 this is at most a constant times the square of the L^2 norm of F with respect to the Haar measure. These F are words. So HH is the closed subspace of HH^ spanned by them; it is invariant under the T_t, and H^ is H on it.",
 " The functions F in AA_+ are words, and on them the form and the translations are those of Corollary 8.2. So HH_0 is the closed subspace of HH_0^ spanned by them. It is invariant under the T_t and so under P_0. Hence HH is contained in HH^, and H^ is H on it."),
("for all large N and all t >= 0 that are multiples of 2/d_M for the levels M that occur in w; for products of local fields multiples of 1/d_N are allowed. In the limit H^ >= m_1 on the orthogonal complement of Om, and (B.20) follows by the Cauchy-Schwarz inequality;",
 "for all large N and all multiples t >= 0 of 2/d_M, M the largest level that occurs in w; for products of local fields multiples of 1/d_N are allowed. In the limit <v, T_t v> <= e^{-m_1 t} |v|^2 for v = [w]_0 - <[1]_0,[w]_0> [1]_0 and these t. By the spectral theorem the multiples of one step are enough to conclude that H^ >= m_1 on the orthogonal complement of Om. (B.20) follows by the Cauchy-Schwarz inequality;"),
# remarks
("1. *What this is.* With Theorem 10 node N4 holds in its own form, given the release: for test functions f_i with disjoint supports the correlation functions of the fields O(f_i) have limits along subsequences, and their truncated functions decay like exp(-m_1 D), D the distance of the supports in the direction 3 or 4, uniformly in the cutoff.",
 "1. *What this is.* Theorem 10 is node N4 with two changes. The fields are the renormalised fields of the release and not the plain sums O(f) = sum_p f(x_p) a_p(U) of your file. And the couplings are those of the trajectories of the release, which depend on s (a power of two in the range of Theorem 8), and not one sequence for all s <= s_0. For test functions f_i with disjoint supports the correlation functions of the smeared renormalised fields have limits along subsequences. If the supports fall into two groups whose heights y_3 (or y_4) are separated by a gap D, then the truncated function of the two groups is at most const e^{-m_1 D}, uniformly in the cutoff. (FB) says nothing about the factor and the remainder by which a plain sum differs from the renormalised field. So for the plain sums only the decay relative to the value at a fixed distance is known (Proposition 5 (ii) with Corollary 8.1)."),
("2. *What is not shown.* The limits S may depend on the subsequence, unlike those for the blocked fields (Corollary 9.1). And it is not shown that the local fields are not constants, that is, that the left side of (B.20) is not always zero. (HH^ is not C Om, by Corollary 8.2 (d); but this comes from the blocked fields.) See (F35) in Section 8 for what a proof would need.",
 "2. *What is not shown.* The limits S may depend on the subsequence, unlike those for the blocked fields (Corollary 9.1). They depend on the normalisation of the fields, which is made on the cube of side s. It is not shown that HH^ = HH, and not that S is invariant under rotations by other angles than multiples of pi/2. S is defined only at different points, and there is no bound on its growth in n; so this is not a full set of Osterwalder-Schrader axioms. And Theorem 10 alone does not say that the local fields are not constants, that is, that the left side of (B.20) is not always zero. (HH^ is not C Om, by Corollary 8.2 (d); but this comes from the blocked fields.) See (F35) in Section 8."),
("3. *U(1).* Steps 1 to 4 are upper bounds. The gap in Step 5 comes from Theorem 7, which fails for U(1) at Step 2 (b).",
 "3. *U(1).* The proof is for SU(2) from Step 1 on, because C_3 contains the lower bound for Z^{10} from Section 5.3. For U(1) a flux through the thin plane costs an amount of the order B k_3 k_4, so that log(Z^{00}/Z^{10}) <= C L k_3 k_4 is false. (B.21) would survive with a larger C_3, e^{CB}; it is an upper bound and gives no gap. The gap in Step 5 comes from Theorem 7, which fails for U(1) at Step 2 (b)."),
])
edit(S0,[
("This is node N4 (T4) of the record for small s in the form in which it is stated there | PROVED FROM CITED THEOREM R, the remark on the least period and (FB), the bounds of the release on periodic cubes (Section B.13).",
 "This is node N4 (T4) of the record for small s, with the renormalised fields and the trajectories of the release in place of those named there | PROVED FROM CITED THEOREM R, the remark on the least period and (FB), the bounds of the release on periodic cubes (Section B.13). The release states (FB) for its own calendars; for the periods used here I read it off its proof."),
("Corollaries 7.1, 7.6 and 8.1 to 8.4) fail for U(1)",
 "Corollaries 7.1, 7.6 and 8.1 to 8.4, and Theorem 10) fail for U(1)"),
])
edit(S9,[
("which I also transcribed from the source; it gives limits along subsequences only, and it does not show that the limit fields are not constants.",
 "which I also transcribed from the source; like (CONV) the release states them for its own calendars, and for the ones used here I read them off the proof. Theorem 10 gives limits along subsequences only, and it does not show that the limit fields are not constants."),
])
t=rd(S7).rstrip("\n")+"\n\n"+"""**Round 15, on Section B.13.**

Theorem 10 (the renormalised local fields on the thin twisted torus) was added after referee R's report.

*Referee S* (files in `work/refS/`; a fresh subagent, asked for the first step of B.13 that does not follow, for the reading of (FB) in the source, and for false consequences). Verdict: Steps 1 to 4 and (a), (b) hold; one step in the proof of (c) does not follow as written. His points, all accepted and repaired:
1. The first failing step: "the translations ta_t, 0 <= t in DD, act on the completion of WW_+". Words were built from continuous functions of the blocked fields. A translation by a t that is finer than the lattice T_m is defined after lifting the function to a finer level, and the lift K^_{m,M}F need not be continuous: the mean of a blocked link jumps where the kernel goes over from its regular case to the others (I checked this in `RG/Patch.lean`: the bond rule changes at `predictor_cut`). So the translated word was not a word, and the limits needed for it were not known. Only the common space of local and blocked fields was affected; for words of local fields alone, and so for (B.20), the proof was complete. Repair (his, and simpler than the original): admit all bounded Borel functions as factors; a countable set that is dense in L^1 of the Haar measure is enough, because the noise of the blocking kernel has a bounded density (B.21').
2. "In the form in which it is stated there" was too strong for the comparison with node N4: the fields are the renormalised ones and not the plain sums, and the trajectories depend on s.
3. The remark on U(1) was wrong: Step 1 already uses the lower bound for twisted boxes, which is false for U(1).
4. The status of (FB) for the periods used here was missing in Sections 0 and 9.
5. The list of what is not shown was incomplete (HH^ = HH, rotations, the dependence on the normalisation, no growth bound in n).
6. Small points: multiples of one time step are enough by the spectral theorem; for more than two fields the decay is in the gap between two groups of supports; Theorem 10 belongs to the list of results that rest on Theorem 7.
His tests: (B.21) and the operator bound of Step 3 (ii) in a two-dimensional spin model with a flip in the thin direction, by exact sums: 7330 cases, no violation; with the exponent of one prefactor lowered by a fifth, violations occur. He notes that such a test says nothing about SU(2) or about (FB).
Not checked by him: nothing was compiled; Theorem R, Theorems 7 and 8 and the proofs in Section 5.3 and B.2 to B.9 were taken as given.
"""
wr(S7,t)
print("ok")

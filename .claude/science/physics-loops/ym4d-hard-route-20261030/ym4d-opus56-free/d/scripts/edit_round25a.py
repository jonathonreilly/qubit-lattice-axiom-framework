import io
P='work/new/'
def rd(f): return io.open(P+f,encoding='utf-8').read()
def wr(f,s): io.open(P+f,'w',encoding='utf-8').write(s)
def sub(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:90])
    return s.replace(a,b)

# --- appB
s=rd('appB.md')
s=sub(s,"(P6) every integer divides s_i for infinitely many i.","(P6) every integer c >= 1 divides s_i for infinitely many i.")
s=sub(s,"(K3) follows from the next lemma, with M' = the least integer >= C_0 L^{C_0}, if Z.minLength = 0 (a power of two s >= 4(M' + 1) is one of the numbers 4(M' + i + 1)).",
"(K3) follows from the next lemma, with M' = the least integer >= C_0 L^{C_0}, if Z.minLength = 0. For then 4(M' + 1) <= L^{C_0 + 1} for large B, and a power of two s >= 4(M' + 1) is one of the numbers 4(M' + i + 1).")
s=sub(s,"are bounded by the path bound for the degrees 3 and 4 and by 2 H_m^{1/4} for the loop terms.",
"are bounded by the path bound for the degrees 3 and 4 and by 2 H_m^{1/4} for the loop terms (the release has 2 H_m^{theta(J)} with exponents theta(J) <= 1/J, chosen before the delays, and J >= 4).")
s=sub(s,"1. *What is needed from the release.* Existence of the histories for one period s, all N, with the bounds in (R1), (R2).",
"1. *What is needed from the release.* Existence of the histories for one period s, all N, with the bounds in (R1), (R2); and, so that s may be as small as a power of log B, the remark on Z.minLength (READ OFF).")
s=sub(s," Theorem R and (CONV) are needed for the same histories. They hold together: the structure `Jewel` in `FullVolume/Finale/Program.lean` has, for one run, the field `actual`, whose part `wilson` is the property `Selected` from which Theorem R is read, and the field `curves`, which is `Winter`. So take the histories of B.1 from there.)",
" Theorem R and (CONV) are needed for the same histories. The final statement of the release, the theorem `july` in `FullVolume/Finale/Program.lean`, gives them together: its structure `Jewel` has, for one run, the field `actual`, whose part `wilson` is the property `Selected` from which Theorem R is read, and the field `curves`, which is `Winter`. But this is a run with periods of its own choice. For the calendars of Lemma B.0 the run has to be put together from the general lemmas in the same way; Remark 1 at the end of Section B.14 says how. This is part of what is READ OFF.)")
s=sub(s,"(FB) holds for it by `genuine`, and it carries Theorem R and (INS).",
"(FB) holds for it by `genuine`, and it carries Theorem R and (INS). (If the history has to carry (CONV) too, one takes the run of Remark 1 at the end of this section. The lemmas `nectar` and `Geyser.at` named below are general and apply to both.)")
s=sub(s,"  q_x(Y,Y') = (1/2) D^2 P[Y,Y'] + (tau_0^2/2) sum' D^2 r_i[Y,Y'],   q_x(Y) = q_x(Y,Y).",
"  q_x(Y,Y') = (1/2) D^2 P[Y,Y'] + (tau_0^2/2) sum' D^2 r_i[Y,Y'],   q_x(Y) = q_x(Y,Y).\n\n (The form that was called q_x in B.9 does not occur in this section.)\n")
a=s.index("   (The inputs have to hold for one and the same history, with J_0 >= 7.")
b=s.index("2. *The factor H_0^{-4}* comes from")
s=s[:a]+"""   (The inputs have to hold for one and the same history, with J_0 >= 7. They do, and this is the way in the release. (i) `freakFare` (`FullVolume/Fares/Fio.lean`) is stated for every first stage >= 4 and for support exponents >= 100, which one is free to choose; it gives the sheet, the prices, a `Bandage`, and then, for all delays and requests that are large enough, the theorem for every calendar that satisfies them. (ii) Before B is chosen, the entries betaEntry are enlarged two more times, by `Tent.quotes` and `Muse.header`; `Tent.verses` then completes a `Muse.Plato`. These steps are in the proof of `factorShip` (`FullVolume/Fares/Grand.lean`), which itself fixes the first stage 4 and takes the calendar of `Wait.engine`; one has to take the first stage 7 and the calendar of Lemma B.0 instead. (iii) `rodB` (`FullVolume/Stage/Rods.lean`) turns this into a history, and `squad` with the `Bandage` and the nest of that history gives the local fields, for every choice of reference levels with d + 3 <= J_{r_d}; so r_d = 0 for d <= 4 is allowed. This is how `meridian` (`FullVolume/Roll/Meridian.lean`) puts a run together. For the run so obtained Theorem R is the property `Selected`, (CONV) is `offers`, (FB) is `genuine`, and (INS) is `nectar` with `Geyser.at`; none of these lemmas asks for r_d >= 1, only the final structure `Jewel` does. The list Z has minLength 0 on this way too. Referees W and X followed this way; X compared the statements and hypotheses of all these lemmas, not the proofs of `Tent.verses`, `offers` and `genuine`. All this is READ OFF. The constants of Theorem R, and so those of Theorem 8, are then those of this sheet and this J_0.)
"""+s[b:]
wr('appB.md',s)

# --- sec0
s=rd('sec0.md')
s=sub(s,"Corollary 8.1 passes in the two large directions, given the theorem of the release: one fixed physical size, all cutoffs, constants free of the cutoff.",
"Corollary 8.1 passes in the two large directions, given the theorem of the release and the remark on its least period (READ OFF): one fixed physical size, all cutoffs, constants free of the cutoff.")
s=sub(s,"on the trajectories of the release Phi has a limit at every physical size ks, so if the bound holds",
"on the trajectories of the release Phi has a limit at every physical size ks (given the release and (CONV), which is READ OFF for these calendars), so if the bound holds")
wr('sec0.md',s)

# --- sec9
s=rd('sec9.md')
s=sub(s,"Corollary 8.1 gives the ultraviolet input of the gap for small s, given the release, Corollaries 8.2 and 9.1",
"Given the release and what is READ OFF from its lemmas, Corollary 8.1 gives the ultraviolet input of the gap for small s, Corollaries 8.2 and 9.1")
wr('sec9.md',s)

# --- sec7
s=rd('sec7.md').rstrip('\n')
assert 'Round 18, on the passages' not in s
s+="""

**Round 18, on the passages that were changed after Round 17.**

*Referee X* (files in `work/refX/`; a fresh subagent, asked to compare the conditions (P1) to (P6), Lemma B.0, the normalisation of the rows, the constant H_0^{-4} in (B.22) and the claim "one and the same history" with the Lean source, and to look at the new status labels). Verdict: no mathematical error. He checked every line of Lemma B.0, derived the constant in (B.22) again (action, covariance, the factor 2 from Wick's formula, the factor tau_0^{-2} in `exponentialEntry`), and confirmed that `metric_zero` is R_0^T R_0 and that it is demanded for every N, period and level. Accepted and repaired:
1. The way to one history that carries all inputs was incomplete: `rodB` needs a `Muse.Plato`, which `freakFare` does not give; it is put together in the proof of `factorShip`, and `squad` needs the `Bandage` and the nest. Remark 1 of B.14 now has the whole chain.
2. The last sentence of the note on (CONV) sent the reader to the final theorem of the release for "the histories of B.1". That theorem chooses its own periods. Corrected.
3. Three sentences in the summaries did not say that the remark on the least period, or (CONV), is READ OFF.
4. Small points: (P6) for integers >= 1; B has to be large in the derivation of (K3); the origin of the bound 2 H^{1/4}; one letter with two meanings.
Not checked by him: the proofs of `Tent.verses`, `offers` and `genuine`; nothing was compiled.
"""
wr('sec7.md',s+'\n')
print('ok')

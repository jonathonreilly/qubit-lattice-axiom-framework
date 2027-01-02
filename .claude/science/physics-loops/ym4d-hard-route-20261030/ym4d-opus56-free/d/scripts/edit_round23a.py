import io
P='work/new/'
def rd(f): return io.open(P+f,encoding='utf-8').read()
def wr(f,s): io.open(P+f,'w',encoding='utf-8').write(s)
def sub(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:80])
    return s.replace(a,b)
s=rd('appB.md')
# (FB): the right place in the source (referee V)
s=sub(s,"(ii) is the statement `FixedBounds` in `FullVolume/Discrete.lean`; it is the field `deployed` of the structure `Jewel` in `FullVolume/Finale/Program.lean`, so it holds for the same runs as Theorem R and (CONV), with numbers C and N_1 that do not depend on the period.",
"(ii) is the statement `FixedBounds` in `FullVolume/Discrete.lean`. It is proved for every `Run` (`FullVolume/Cross.lean`) by the theorem `genuine` in `FullVolume/Literal.lean`. A run contains a history as in Theorem R, and of the reference levels r_d it asks only that d + 3 <= J_{r_d} (field `accepts`). The numbers C and N_1 do not depend on the period. (For the runs of the final theorem of the release it is also the field `deployed` of the structure `Jewel` in `FullVolume/Finale/Program.lean`; there all r_d are at least 1.)")
s=sub(s,"gives local fields for every choice of reference levels with d + 3 <= J_{r_d}. The final theorem of the release takes the first stage 4; so for J_0 = 7 one has to read its general lemmas, as for the periods of Lemma B.0.",
"gives local fields for every choice of reference levels with d + 3 <= J_{r_d}. For the first stage 7 the lemmas `trident` (`FullVolume/Trident.lean`), `rod` (`FullVolume/Rods.lean`) and `squad` (`MergeProof/Marco.lean`), used one after the other as in `ramp` (`FullVolume/Cross.lean`), give a run with r_0 = ... = r_4 = 0; (FB) holds for it by `genuine`, and it carries Theorem R and (INS). The final theorem of the release takes the first stage 4 and reference levels >= 1; so for J_0 = 7 and r_4 = 0 one has to read its general lemmas, as for the periods of Lemma B.0. (Families with any first stage >= 4, with reference levels that are not specified, are stated in `attainable`, `FormalBulk08/Borough/Pine.lean`.) Referee V followed this chain.")
s=sub(s,"In the source every r_i is set to 0 if there is a flag in S_i, and P if there is one on its footprint; on fields without flags this changes nothing.",
"In the source every r_i is set to 0 if there is a flag in S_i, and P if there is one on its footprint; on fields without flags this changes nothing. The r_i of the source are complex; as p is real and O_N^p too, one can take their real parts. The source bounds derivatives in a given order of the variables; the mixed derivative in (ii) is the mean of the two orders.")
wr('appB.md',s)
s=rd('sec8.md')
a="and (ARGUED here) a bound uniform in the cutoff is equivalent to a positive lower bound, uniform in N, for Z^{11}/Z^{10} on one base torus.\n"
b=a+"""  *Where soft arguments stop (ARGUED, December 23).* The ratio Z^{11}/Z^{10} has a limit (Theorem 9), so one only has to exclude the limit 0. If it is 0, the limit theory on the base torus is an equal mixture of two sectors that the flip exchanges, and the sector can be read off from the fine fields in any slab. The events that contradict this, a pair of real vortices, have a probability of the order e^{-cB}, and the estimates of Appendix B are not sharp enough for that.
  Let d = d_m. Inserting the pair at level m by a shift of the links costs a factor e^{-C(B + (s d)^2)}; the second term is the self-energy of the sheet at the scale of the lattice. The error of Lemma B.8 over a distance of the order s is at least e^{-C s d}, which is larger, at every level.
  In the other direction: if the majority sign of the lines in direction 4 is to change from one level to the next, at least c (s d)^3 blocks must be bad, which costs e^{-c (s d)^3}. So the pairs that are inserted at a level with d = B^{1/2} survive all refinements, with a probability that does not depend on N. But this does not exclude that the fine fields carry a further, hidden sign that every vortex flips. Reflection positivity and the crude bounds (B.2) do not exclude it either.
  What would be enough is the decoupling for EVERY good field U_m and not only on average: compare the clusters of bad blocks, each with a collar of good ones, for a typical field and for the shifted one, which differ very little in each block. I expect several pages. They would complete the picture on the thin torus (a gap and confinement in the continuum limit), but they say nothing about large s.
"""
s=sub(s,a,b)
wr('sec8.md',s)
print('ok')

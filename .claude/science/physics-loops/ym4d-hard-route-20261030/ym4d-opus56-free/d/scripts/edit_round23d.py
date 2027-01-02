import io
P='work/new/'
s=io.open(P+'sec8.md',encoding='utf-8').read()
i=s.index("- **(F34)**"); j=s.index("- **(F35)**")
new="""- **(F34)** A string tension on the thin twisted torus, uniform in the cutoff. REDUCED to one inequality (proved); the inequality itself is only ARGUED.
  *The reduction (PROVED, elementary).* Let a = 2^k . 8s, and let Z_+- = (Z^{10} +- Z^{11})/2 on the box (2s,2s,a,a). These are the traces of T_3^a over the flip-even and the flip-odd states; the same holds for direction 4. Put q = Z^{11}/Z^{10}, so Z_-/Z_+ = (1 - q)/(1 + q). As Tr A^2 <= (Tr A)^2 for A >= 0, doubling one side of the base replaces Z_- by at most Z_-^2. And Z_+ >= exp(f . area) on every base, by Theorem 1 (b). So on the base (2^i a, 2^j a)

    log(Z_+/Z_-) >= 2^{i+j} ( log((1+q)/(1-q)) - E ),   E = log Z_+ - f a^2 <= theta^{2^k}/39,   theta = 13 Phi_+(8s) <= 0.26.

  With i -> infinity: a flux line that winds around direction 4 has an energy of at least sig times its length, sig = (2q - E)/a^2, for the lengths 2^j a. So a string tension that is uniform in the cutoff follows from ONE bound q >= theta^{2^k}/39, for one k and all N.
  *What would give the bound (ARGUED).* The representation (R2) on the tori (2s,2s,a,a) with the twists (1,0) and (1,1), with the same constants. The release states it for periodic cubes only. Its construction is local and does not see the centre, so I expect no difficulty; but it cannot be cited. Take a level m with d_m between B^{1/4} and ka_0 B^{1/4}. Let V be a field with the twist (1,0) and |1 - V_p| <= t_m for all p (this has probability >= 1/2, as in Lemma B.1). Change it over a square of the base of side about B^{1/4} (lattice units of T_m), for all points of the thin torus,
  to a field with the twist (1,1) whose plaquettes are at most C B^{-1/2} < tau_m away from 1; this can be done skeleton by skeleton, the last step being Lemma B.7. By (R2) it costs at most ka^C H_m^2 in F_m for each of the n <= B L^C changed sites, and the phase space costs C n log B. So q >= exp(-B^{1+eps}) for all N and all a <= B^2 s, and theta^{2^k} is much smaller than this if 2^k = B^{1+2eps}.
  *Why it does not follow softly from what is proved here.* By Theorem 9 q has a limit for N -> infinity, and one only has to exclude the limit 0. In that case the limit theory on the base torus would be an equal mixture of two sectors that the flip exchanges, and the sector could be read off from the fine fields in any slab. Reflection positivity and the crude bounds (B.2), which do not depend on N, do not contradict this. Lemma B.8 does not either: its error over a distance of the order s is at least e^{-C s d_m} at level m, while the insertion of a flux by a shift of the links costs e^{-C(B + (s d_m)^2)} there, which is smaller at every level. With periodic cubes alone one would need the decoupling for EVERY good field U_m, and not only on average.
  *What it would mean.* Together with Corollary 8.3 a gap and confinement in the two large directions, in the continuum limit. It would say nothing about large s, and it is a weaker sign than it looks. For U(1) on R^2 x T^2 the area law in the large plane is true and elementary: averaging over signs, as in Step 5 of Section 2.2, gives |<W(C)>| <= tanh(beta n^2)^{area} for every group that contains -1, and the true tension of U(1) is of the order of the coupling divided by s^2, that of two-dimensional Maxwell theory. So an area law on the thin torus does not tell the two groups apart. For SU(2) with the twist the expected tension is of the order exp(-4 pi^2/g(s)^2)/s^2, from centre vortices (Tanizaki and Uensal, arXiv:2201.06166; ARGUED in the literature).
"""
old=s[i:j]
io.open('work/bak/round23/F34_old.txt','w',encoding='utf-8').write(old)
s=s[:i]+new+s[j:]
io.open(P+'sec8.md','w',encoding='utf-8').write(s)
print('ok',len(old),len(new), {c for c in new if ord(c)>127})

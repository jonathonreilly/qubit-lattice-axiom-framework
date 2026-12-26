# round 18, second batch: wording in (d), Remark 5 and 6 of B.11, sections 0, 5.4, 8, 9
import os,sys
base=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new')
files={}
def load(n):
    files[n]=open(os.path.join(base,n)).read()
def rep(n,a,b):
    if n not in files: load(n)
    c=files[n].count(a)
    if c!=1:
        print('FAIL',n,'count',c,repr(a[:80])); sys.exit(1)
    files[n]=files[n].replace(a,b)
A='appB.md'
load(A)
if '6. *Without the clause on the kernels.*' in files[A]:
    print('already done'); sys.exit(0)

rep(A,"""The passage from <.>_+ on Lam to <.>_N changes it by at most C Phi_+(2sm') <= C (Phi_G(2sm') + o(1)): this is the first step in the proof of Lemma 1.4 (iii), for a = (2sm', 2sm') and the box Lam of the sides 2a, summed over the doublings with Theorem 1. (It needs that the two functions, read as functions of U_N, live in a slab of width at most 2sm'. The width is at most R + 4 ka_0 + 4, so this is true for large B.)""",
"""The passage from <.>_+ on Lam to <.>_N changes it by at most C Phi_+(2sm') <= C (Phi_G(2sm') + o(1)). This is the proof of Lemma 1.4 (iii) with a = (2sm', 2sm') for the boxes 2a = Lam, 4a, 8a, ...: by its part (i) and Theorem 1 (b) a change of one side costs at most C (e^{2E} - 1) <= C Phi_+(a), and the costs at 4a, 8a, ... are summable. (Part (i) needs that the two functions, read as functions of U_N, live in a slab of width at most 2sm'. The width is at most R + 4 ka_0 + 4, so this is true for large B.)""")

i=files[A].index("5. *Uniqueness is OPEN.*")
files[A]=files[A][:i]+"""5. *Uniqueness is OPEN.* The release contains more than Theorem R: for a fixed period and a fixed level the data of the histories converge as N -> infinity (field `convergence` of `Winter`, `FullVolume/Glide/Vac.lean`; `july` and `activity_cauchy` in `FullVolume/Finale/Program.lean`. That this is so for the calendars used here, which have larger delays, I read off the proof, `freakFare` in `FullVolume/Fares/Fio.lean`; no single statement of the release says it). So on the periodic cube X the laws of all blocked fields converge for the whole sequence N -> infinity. It follows (ARGUED) that any two limit states om have the same conditional laws inside all regions smaller than X; both have a gap, and by (5.7) they are close to each other on boxes of bounded size.
 What I could not exclude is that they differ on events of very small probability. ARGUED: it would be enough to know that

  sup_N ( log Z(s,s,s,t_0) - f_N s^3 t_0 ) < infinity for one t_0 < s,     (B.8)

 f_N the free energy per volume, at the couplings beta^(N) that belong to the period s. Then nothing in the traces at length s escapes to infinite energy, and the operators between two slices of X determine the transfer operators up to a unitary map. (B.8) would follow from Remark 4 with s/2 in place of s, that is, from Theorem 8 for the two periods s and s/2 at one bare coupling. In the release each period has its own bare coupling, and I found no comparison of two periods there; (F33) says what I tried. The draft does not have uniqueness either (its sections 665 to 668).
6. *Without the clause on the kernels.* If one does not want to use the third sentence of (R1), choose the subsequence such that <th([F]) . tau_t G>_{N_j} converges for all t >= 0 in DD and all F, G in countable sets which are dense in the L^2 spaces of finitely many links (by the density bounds in (a) om_N(|F|^2) <= C |F|^2 in L^2, with C independent of N), and build the Hilbert space from the symbols e^{-tH}[F], t > 0, F in an AA_+^M. Then (b), (c) and (d) hold with "the vectors e^{-tH}[F], t > 0, span a dense subspace" in place of "the [F] span a dense subspace". (ARGUED; pointed out by referee O.)
"""
rep(A,"<th([F]) . tau_t G>_{N_j}","om_{N_j}(th(F)* . tau_t G)")

# section 0
rep('sec0.md',"""This is node T4 of Route T for small s, in the sense of subsequences; uniqueness of the limit is OPEN""",
"""This is node T4 of Route T for small s, for the blocked fields and in the sense of subsequences; the limits of the renormalised local fields and uniqueness of the limit are OPEN""")
# section 5.4
rep('sec5.md',"""a continuum limit with a gap exists along a subsequence (Corollary 8.2 in Section B.11, PROVED from the same two inputs as Theorem 8); that the limit is unique is OPEN""",
"""a continuum limit with a gap exists along a subsequence, for the blocked fields (Corollary 8.2 in Section B.11, PROVED from the same two inputs as Theorem 8, with one clause on the kernels that is part of Theorem R but is not used for Theorem 8); that the limit is unique is OPEN""")
# section 9
rep('sec9.md',"""The continuum limit of Corollary 8.2 is a limit along a subsequence; uniqueness is open (Remark 5 in B.11), and so are rotation invariance and the connection with renormalised local fields.""",
"""The continuum limit of Corollary 8.2 is a limit along a subsequence, for the blocked fields. It uses one more clause of the transcription (the blocking kernels of different N differ only in the couplings), which I read in the source. Uniqueness is open (Remark 5 in B.11), and so are rotation invariance and the connection with renormalised local fields.""")
rep('sec9.md',"""for which a comparison of two periods at the same bare coupling would be enough, Remark 5 in B.11.)""",
"""for which a comparison of two periods at the same bare coupling would be enough (ARGUED, Remark 5 in B.11).)""")
# section 8
load('sec8.md')
s=files['sec8.md']
i=s.index("  (iv) Reading the running coupling off the blocked fields of two periods"); j=s.index("- **(F34)**")
s=s[:i]+"""  (iv) Comparing two periods s and s/2 at the same bare coupling, which would give (B.8). In the release the couplings of one period satisfy beta_m - beta_{m+1} = (a term free of the period) + (a price), and the price is a function of the regular activities at level m. The bounds of the release for the prices are of the size b_m^{-1/10}, so the triangle inequality gives only sum_m b_m^{-1/10}, which diverges like N^{9/10} (the difference of the couplings has to stay below a constant times B).
  One would have to show that the prices of the two periods are nearly equal. By the Lipschitz estimates of the release (`FullVolume/Glide/Kiosk.lean`, `Wings.lean`, `Bill.lean`) a price depends on the levels k steps further up only through a factor 16^{-k}. So it is enough to compare histories that start k = C log b_m levels above m with an explicit density. Such histories come from positive densities, but these are not reflection positive; the chessboard estimate, my only bound for the rare bad blocks (Lemma B.1), is not available, and at late levels the torus is exponentially large. What is missing is a bound exp(-H^c) for the probability of bad blocks near a point, given a good coarse field, in such a history. I have a sketch (a cluster argument with refilling), no proof.
  (v) Weaker than (B.8), and also enough (ARGUED): on the one cube X, let A_delta be the total variation distance between the law of the fields in a slab of thickness delta, given two slices at distance s/4 on its two sides, and the image of this law under the reflection about the middle of the slab; sup_N E_X[A_delta] -> 0 for delta -> 0. Lemma 7.2 carries this to all boxes. Not proved: the slab has the full cross-section, so one needs more than the ultraviolet decoupling of a small region.
  (vi) The local rules on a smaller box at the same bare coupling: they give the lower bound for Z(s,s,s,t_0) but not the upper bound (B.8), because on the smaller box the true law could have additional mass where the rules are not typical, and reflection positivity carries bounds only from small boxes to large ones.
"""+s[j:]
files['sec8.md']=s
rep('sec8.md',"""let r_B = Z_B(-)/Z_B(+), the second number with a flux -1 through B, and t_B = (1 - r_B)/(1 + r_B).""",
"""let r_B = Z_B(-)/Z_B(+), where Z_B(-) has a flux -1 through B, and t_B = (1 - r_B)/(1 + r_B).""")
rep('sec8.md',"""So it is enough that r_B >= c_0 with probability >= 7/8 for boxes of one physical size, uniformly in the cutoff.""",
"""So it is enough that r_B >= c_0 with probability >= 7/8 for boxes of one physical size, uniformly in the cutoff and given the fields outside a neighbourhood of B (without this independence a small set of bad fields could carry the mean of the product).""")
for n in files:
    open(os.path.join(base,n),'w').write(files[n])
print('ok')

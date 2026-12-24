# one-time: shorter proof of Lemma C.6 (b) (same statement), checked in lean/UniformLimit.lean
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
s=rd('anchor3/s1.md')
i=s.index("(b) By induction on f. Put u_k = u(N^{(k)}), u_0 = u."); j=s.index("**C.7 Proof of Theorem 6.**")
new="""(b) By induction on f, and for given f by induction on the integer k >= 1 for which the smallest of the ratios N_i/N°_i, i ∈ 𝓓, lies in [2^k,2^{k+1}).
*The case k >= 2.* By Lemma C.2 u(N^{(1)}) <= 50u² <= u/2, and N_i >= 2N^{(1)}_i for i ∈ 𝓓. So the claim holds for N^{(1)} in place of N° (there k-1 stands in place of k), and it says |<F>_N - <F>_{N^{(2)}}| <= 25(4^f-1)u/2. Now go from N^{(1)} to N^{(2)} by doubling the directions of 𝓓 one after the other. In the s-th step (s = 0,1,...) the box N^- of (a) is a box N°(i,S) of Lemma C.2 with |S| = s. So by (a) and 1.2 (b) all steps together cost at most 4·0.54·(1+2.006+4.04+8.2)u <= 33u <= 25(4^f-1)u/2.
*The case k = 1.* There is a j ∈ 𝓓 with 2N°_j <= N_j < 4N°_j. Let N* be N^{(1)} with the side N_j in direction j. By (a) with M = N_j, |<F>_{N*} - <F>_{N^{(1)}}| <= 4S_j(N°(j,∅)) <= 2.16u. If f = 1, then N* = N, and the claim is proved. Let f >= 2, 𝓓' = 𝓓∖{j}, and let N°° be N° with the side N_j in direction j. The box N^{(1)} that belongs to N°° and 𝓓' is N*. We show below that u(N°°) <= 4u. This is <= 4^{1-(f-1)}/100, so the claim for f-1 gives
|<F>_N - <F>_{N^{(1)}}| <= 2.16u + 25(4^{f-1}-1)·4u <= 25(4^f-1)u.
Let i ∈ 𝓓' and M = N°(i,∅). The number d_i that enters u(N°°) is d_i(M'), where M' is M with the side N_j in place of M_j = 2N°_j. We have d_i(M) <= u and E_iM = N^{(1)} = E_jN°(j,∅), so d_j(E_iM) <= 0.6u² by 1.2 (c). The identity in 1.3 gives 2d_j(M) = 2d_i(M) - d_i(E_jM) + d_j(E_iM) <= 2u + 0.6u². So by 1.2 (b) S_j(M) <= 0.55u and S_j(E_iM) <= 0.01u. As N_j < 2M_j, (Cc) gives
d_i(M') <= 2(u + 0.01u) + 1.1u <= 4u. ∎

"""
s=s[:i]+new+s[j:]
a="Both files compile and use only the standard axioms of Lean. The proofs of these hypotheses and Lemma C.6 are not covered."
assert s.count(a)==1
s=s.replace(a,"The induction in Lemma C.6 (b) is in `UniformLimit.lean`, with Lemmas 1.2, 1.3, (Cc) and C.6 (a) as hypotheses. All files compile and use only the standard axioms of Lean. The proofs of these hypotheses, which use operators and traces, are not covered.")
wr('anchor3/s1.md',s)
l=rd('log18.md')
a="Both files compile with the standard axioms only. Lemma C.6 (b) is not formalized.\n"
assert l.count(a)==1
l=l.replace(a,"Both files compile with the standard axioms only. A third file, `lean/UniformLimit.lean`, contains the induction of C.6 (b) for boxes with arbitrary integer sides (theorem `limit`). Writing it gave a shorter proof of C.6 (b), which is now in the text; the referee of version 9 read the longer one. The statement and the constants are the same.\n")
wr('log18.md',l)
b=rd('brief_section.md')
a="(C.2 to C.4, and Steps 1 and 2 of C.7) are checked in Lean."
assert b.count(a)==1
b=b.replace(a,"(C.2 to C.4, C.6 (b), and Steps 1 and 2 of C.7) are checked in Lean.")
wr('brief_section.md',b)
p='lean/UniformLimit.lean'; u=rd(p)
a="The values lie in an arbitrary linearly ordered field K, so the statement covers the real numbers.\n"
assert u.count(a)==1
u=u.replace(a,"Boxes with a side 0 play no role; the hypotheses hold for them too if one puts d = S = E = 0 there and takes loc i >= 1.\n"+a)
wr(p,u)
print('ok')

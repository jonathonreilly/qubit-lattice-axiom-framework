# one-time: the minor points of referee 15
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
s=rd('anchor3/s1.md')
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
# 3: hypotheses in the statement of C.4
rep("**C.4 Proposition (the odd part).** Let k, m >= 1 and max(k,m) <= p <= k+m+1.","**C.4 Proposition (the odd part).** Let q be as in C.3, let k, m >= 1 and max(k,m) <= p <= k+m+1.")
# 4: exchanged form of the induction hypothesis
rep("so the claim is known for B' = [k,m';p',p']: o(B') <= 0.01q^{2^{k+m-2}}.","so the claim is known for B' = [k,m';p',p']: o(B') <= 0.01q^{2^{k+m-2}}. (For m = k this is the claim with the directions 0 and 1 exchanged.)")
# 7: wording
rep("This is more than the claim for p = p'.","This is stronger than the claim for p = p'.")
# 5: hypothesis u <= 1/100 of C.2
rep("So 10x_m <= (q_{k-1}/5)^{2^{m-k+1}} = 5^{-2^{m-k+1}}q_m.","So 10x_m <= (q_{k-1}/5)^{2^{m-k+1}} = 5^{-2^{m-k+1}}q_m. (All numbers x_m, and in (b) all y_p, are <= 1/100, as Lemma C.2 requires, because q_p <= 1/2.)")
# 6: remark on the origin of the errors
rep("All smaller transverse sides, among them those of the tori 2^kn, come from (i): there a side of the plane section is doubled at fixed transverse sides, and this has no additive error.",
    "Apart from the start of the induction, all smaller transverse sides, among them those of the tori 2^kn, come from (i): there a side of the plane section is doubled at fixed transverse sides, and this has no additive error.")
wr('anchor3/s1.md',s)
f=rd('build/fill.txt')
i=f.index("@@@REFEREE15"); j=f.index("@@@REFEREE16")
f=f[:i]+"""@@@REFEREE15
The new proof of Proposition C.4, together with C.1 to C.3 and Theorem 1, was read by a separate referee (work/referee15), who was not told about the Lean files: correct as written, no fatal error, no gap, eight minor points of wording, taken in. Its own tests: a replay of the proof with explicit box indices for k+m <= 12 (ten deliberately wrong variants are rejected), the best bound that follows from the lemmas alone (at most 0.845 of the claim; for p = k+m+2 the lemmas no longer give the claim, so the range of p is sharp for this method), exact Z_2 theories in d = 3 (78,520 checks) and products of them in d = 4 (50,777), Z_2 coupled in all planes of small boxes in d = 4 (18,813), SU(2) with beta_M = 0 (180 theories), and one-site slices for three non-abelian finite groups (9,099); no violation.
"""+f[j:]
wr('build/fill.txt',f)
print('ok')

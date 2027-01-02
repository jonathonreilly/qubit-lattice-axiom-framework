import io,sys
p='work/section3-v7.md'
s=io.open(p,encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old)
    if n!=cnt: sys.exit('expected %d, found %d: %r'%(cnt,n,old[:100]))
    s=s.replace(old,new)
rep("||H' F xi|| <= B_L, and in the same way ||F Omega|| <= B_L WW/NN. Lemma 4 with K = max(1, 2B_L) gives","||H' F xi|| <= K_L, and in the same way ||F Omega|| <= K_L WW/NN. Lemma 4 with K = max(1, 2K_L) gives")
rep("1/2 <= ||F xi|| <= B'_L ||F* Omega|| = B'_L ||F Omega|| <= B'_L B_L WW/NN. So C_L = 2 B'_L B_L will do. QED","1/2 <= ||F xi|| <= K'_L ||F* Omega|| = K'_L ||F Omega|| <= K'_L K_L WW/NN. So C_L = 2 K'_L K_L will do. QED")
rep("K is the constant 2B_L of Lemma 6","K is the constant 2K_L of Lemma 6")
rep("**Lemma 3 (far translates from near ones; the record's AN.2).**","**Lemma 3 (far translates from near ones; the record's AN.2 with (AP.3)).**")
rep("Apply (Q1) with h = h_r >= 0, integral 1, support shrinking to 0, between two projections P_E.","Apply (Q1) with h = h_r >= 0, rotation invariant, integral 1, support shrinking to 0, between two projections P_E.")
io.open(p,'w',encoding='utf-8').write(s)
print('ok')

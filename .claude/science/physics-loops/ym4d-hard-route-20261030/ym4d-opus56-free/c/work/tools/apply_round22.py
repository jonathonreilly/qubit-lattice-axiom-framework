# usage: python3 -I tools/apply_round22.py   (run from work/, once)
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:80])
    return s.replace(a,b)
l=rd('log18.md'); b=rd('brief_section.md')
b=rep(b,"For them the statement is false at some couplings: two independent simulations show two coexisting states",
        "For them the statement seems to be false at some couplings: two independent simulations show two coexisting states")
b=rep(b,"at beta_M close to 1 and large beta_T it does not (numerical).",
        "at beta_M close to 1 and large beta_T it seems to fail (numerical).")
l=rep(l,"*It is false at some couplings (NUMERICAL).*","*It seems to be false at some couplings (NUMERICAL).*")
l=rep(l,"its string tension, 3/(2 beta_L) = 0.003, is as large as 1/length^2 = 0.002 in the ordered state. If the jump",
        "its string tension, 3/(2 beta_L) = 0.003, is larger than 1/length^2 = 0.002 in the ordered state. "
        "At beta_L = 4096, beta_T = 32 on 64 x 64 x 16 x 16 (`run_finite_e.sh`, `run_finite_f.sh`, 8,000 sweeps from each start) the cold start falls to the hot value at beta_M = 1.075 (0.435 against 0.432); at 1.085 it was still falling when I stopped (0.491 against 0.456). There the sides are hardly larger than (2 beta_L/3)^(1/2) = 52, so this test does not decide the question either. If the jump")
new=rd('tools/round22_p.txt').rstrip("\n")+"\n"
mark="- **Versions 6 and 7: the area law from the box test (Theorem 6, Appendix C).**"
assert l.count(mark)==1
l=l.replace(mark,new+mark)
wr('log18.md',l); wr('brief_section.md',b); print("ok")

import pickle,os,collections
d=pickle.load(open('work/refute-c/imp.pkl','rb'))
names='''YM.Push.PRICE_COMPILER.Post
YM.Integration.WilsonMatrixTicketLengthsFares
YM.MergeProof.Snow
YM.PhysicalNext.AFTERNOON_INTERACTING_RANK_COMPARISON.Soft.Postsale
YM.Next.RANK.Brigade
YM.Next.RANK.Possible
YM.Next.RANK.Voucher
YM.Integration.WilsonThermometerWeakMatrixPanels
YM.MergeProof.East.Gran
YM.MergeProof.West.Commerce
YM.MergeProof.West.Shacks
YM.TraceExtension.Prom.Order.State
YM.TraceExtension.Prom.Order.Road
YM.RG12SharpGram.Weak.Panels
YM.RG12SharpGram.Weak.Clock
YM.RG12SharpGram.Weak.Plateau
YM.SharpGram.Dense.Slender
YM.SharpGram.Dense.Cover
YM.PhysicalNext.RG_NEXT_COMPLETE_REPEATABLE_NONLINEAR_STEP.Pane.Divisors'''.split()
print(type(d),len(d))
k=list(d)[:2]; print(k)
rev=collections.defaultdict(set)
for m,imps in d.items():
    for i in imps: rev[i].add(m)
def back(s):
    seen=set(s); st=list(s)
    while st:
        x=st.pop()
        for y in rev.get(x,()):
            if y not in seen: seen.add(y); st.append(y)
    return seen
allb=set()
for n in names:
    ok=n in d
    b=back([n]) if ok else set()
    allb|=b
    print(ok,len(b),n)
print('union',len(allb))

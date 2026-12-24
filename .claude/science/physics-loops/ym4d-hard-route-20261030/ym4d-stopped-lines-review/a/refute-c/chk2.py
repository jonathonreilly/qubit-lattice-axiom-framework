import pickle
imp=pickle.load(open('work/refute-c/imp.pkl','rb')); local=set(imp)
def fwd(roots):
    seen=set(); st=[r for r in roots if r in local]
    while st:
        m=st.pop()
        if m in seen: continue
        seen.add(m); st.extend(x for x in imp[m] if x in local and x not in seen)
    return seen
W='YM.Integration.WilsonGraphPaperCorrelations'
old=fwd([W]); add=['YM.Integration.WilsonReportingAbsoluteInletForecastMarket','YM.Integration.WilsonConditionalTaylorPurchase']
print('direct imports of W', imp[W])
new=fwd(imp[W]+add)
print('cycle?', W in new, 'closure', len(new)+1, 'extra files pulled in', len(new-old))
for x in ['YM.RG12SharpGram.Weak.Panels','YM.Price.Intent','YM.Integration.WilsonWindowJointPurchase','YangMills.WilsonProof.NativeSupport.PhysicalMatching.H7JointWeakBookPrices','YM.Integration.WilsonFundedWindowMenu']:
    print(x, x in local, x in new)
# cheaper route closures
A='YangMills.WilsonProof.NativeSupport.PhysicalMatching.H7JointVisionWeakBookElection'
S='YM.Integration.WilsonThermometerWeakMatrixSchool'
P='YM.RG12SharpGram.Weak.Panels'
C='YM.Integration.WilsonThermometerWeakMatrixClock'
for name,r in [('A: election + Terms + Inventory + DoorRate',[A]+add+[P]),('B: School + Terms + Inventory + DoorRate',[S]+add+[P]),('C: clock alone',[C]),('D: B union C',[S,C]+add+[P])]:
    print(name, len(fwd(r)))

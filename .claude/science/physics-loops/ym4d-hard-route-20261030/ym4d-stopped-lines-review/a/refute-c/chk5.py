import pickle
imp=pickle.load(open('work/refute-c/imp.pkl','rb')); local=set(imp)
def fwd(roots):
    seen=set(); st=[r for r in roots if r in local]
    while st:
        m=st.pop()
        if m in seen: continue
        seen.add(m); st.extend(x for x in imp[m] if x in local and x not in seen)
    return seen
I='YM.Integration.'
P=I+'WilsonFundedWindowMenu'; J=I+'WilsonWindowJointPurchase'
D='YM.RG12SharpGram.Weak.Panels'
T=I+'WilsonReportingAbsoluteInletForecastMarket'; V=I+'WilsonConditionalTaylorPurchase'
H='YangMills.WilsonProof.NativeSupport.PhysicalMatching.H7JointVisionWeakBookElection'
S=I+'WilsonThermometerWeakMatrixSchool'
G=I+'WilsonGraphPaperPublishedCorrelation'
C=I+'WilsonGraphPaperCorrelations'
for n,r in [('slowSchedulePaid alone (window menu + Weak.Panels)',[P,D]),
            ('licences + schedule, i.e. Terms, Inventory, Together, SlowSchedule',[P,J,D,T,V]),
            ('the same + School.withMatrix',[P,J,D,T,V,S]),
            ('the same + H7 election original',[P,J,D,T,V,H]),
            ('published-correlation file',[G]),('Correlations file',[C])]:
    miss=[x for x in r if x not in local]
    print(len(fwd(r)),n,miss)
# modules of the full project NOT in the closure of Correlations
print('not below Correlations:',len(local-fwd([C])))

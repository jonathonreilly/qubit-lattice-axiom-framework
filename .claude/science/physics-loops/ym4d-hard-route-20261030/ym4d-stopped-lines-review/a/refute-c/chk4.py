import pickle
imp=pickle.load(open('work/refute-c/imp.pkl','rb')); local=set(imp)
def fwd(roots):
    seen=set(); st=[r for r in roots if r in local]
    while st:
        m=st.pop()
        if m in seen: continue
        seen.add(m); st.extend(x for x in imp[m] if x in local and x not in seen)
    return seen
side=['YM.Integration.WilsonReportingAbsoluteInletForecastCanonical','YM.Integration.WilsonUniformUnmarkedTensorRows','YM.Integration.WilsonConditionalTaylorCourseLedger','YM.WilsonCoeffUV.Step.Stencils','YM.FullVolume.Gain.Cannon']
for s in side: print(s in local, len(fwd([s])), s)
S='YM.Integration.WilsonThermometerWeakMatrixSchool'
base=[S,'YM.Integration.WilsonReportingAbsoluteInletForecastMarket','YM.Integration.WilsonConditionalTaylorPurchase','YM.RG12SharpGram.Weak.Panels']
print('single new file (School + Terms + Inventory + sidecar imports):',len(fwd(base+side)))
A='YangMills.WilsonProof.NativeSupport.PhysicalMatching.H7JointVisionWeakBookElection'
print('same but with the H7 election theorem:',len(fwd([A]+base+side)))
C='YM.Integration.WilsonGraphPaperCorrelations'
print('matched witness (Correlations) + sidecar imports:',len(fwd([C]+base+side)))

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
side=[I+'WilsonReportingAbsoluteInletForecastCanonical',I+'WilsonUniformUnmarkedTensorRows',I+'WilsonConditionalTaylorCourseLedger','YM.WilsonCoeffUV.Step.Stencils','YM.FullVolume.Gain.Cannon']
base=[I+'WilsonThermometerWeakMatrixSchool',I+'WilsonReportingAbsoluteInletForecastMarket',I+'WilsonConditionalTaylorPurchase','YM.RG12SharpGram.Weak.Panels',I+'WilsonWindowJointPurchase']
for s in ['WilsonEmittedNestedPurchase','WilsonPositionProgramNestedElection','WilsonPositionProgramElection']:
    m=I+s
    print(s, m in local, 'own closure', len(fwd([m])), 'new file with it', len(fwd(base+side+[m])))
print('new file without any ready supply', len(fwd(base+side)))

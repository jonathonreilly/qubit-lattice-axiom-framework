import pickle,sys
imp=pickle.load(open('work/refute-c/imp.pkl','rb'))
local=set(imp)
def fwd(roots):
    seen=set(); st=[r for r in roots if r in local]
    while st:
        m=st.pop()
        if m in seen: continue
        seen.add(m)
        for x in imp[m]:
            if x in local and x not in seen: st.append(x)
    return seen
rev={}
for m,L in imp.items():
    for x in L:
        if x in local: rev.setdefault(x,[]).append(m)
def back(roots):
    seen=set(); st=list(roots)
    while st:
        m=st.pop()
        if m in seen: continue
        seen.add(m)
        st.extend(rev.get(m,[]))
    return seen
targets=['Comparators.Existence.Challenge','Comparators.Existence.Solution','Comparators.Matching.Challenge','Comparators.Matching.Solution']
allT=fwd(targets)
print('local',len(local),'reach from 4 targets',len(allT))
for t in targets: print(t, len(fwd([t])))
changed='''YM.Integration.WilsonGraphPaperCorrelations
YM.Integration.WilsonGraphPaperElectedShapeEstimates
YM.Integration.WilsonGraphPaperPublishedCorrelation
YM.Integration.WilsonOriginalCollarCensusSeats
YM.Integration.WilsonOriginalCollarElection
YM.Integration.WilsonOriginalCollarPhysicalBooks
YM.Integration.WilsonOriginalCollarWidthReceipt
YM.Integration.WilsonOriginalSeparatedCalendar
YM.Integration.WilsonOriginalSeparatedCourse
YM.Integration.WilsonOriginalSeparatedElection
YM.Integration.WilsonThermometerWeakMatrixClock
YM.Integration.WilsonThermometerWeakMatrixDates
YM.Integration.WilsonThermometerWeakMatrixRun
YM.Integration.WilsonThermometerWeakMatrixSchool
YangMills.WilsonProof.NativeSupport.ContinuumConstruction.PreElectedMeasuredPublication
YangMills.WilsonProof.NativeSupport.ContinuumConstruction.PreElectedPublication
YangMills.WilsonProof.NativeSupport.ContinuumConstruction.StageTemplateTariff
YangMills.WilsonProof.NativeSupport.PhysicalMatching.H7JointVisionWeakBookElection'''.split()
for c in changed: assert c in local,c
print('dependents of 18 changed',len(back(changed)))
part1=[c for c in changed if c.startswith('YangMills') or c in('YM.Integration.WilsonGraphPaperCorrelations','YM.Integration.WilsonGraphPaperElectedShapeEstimates','YM.Integration.WilsonGraphPaperPublishedCorrelation')]
print('part1 files',len(part1),'dependents',len(back(part1)))
clock=[c for c in changed if c not in part1]
print('clock files',len(clock),'dependents',len(back(clock)))
print()
for c in changed:
    print('%-100s import closure %6d  dependents %5d'%(c,len(fwd([c])),len(back([c]))))
print('import closure of all 18',len(fwd(changed)))
print('import closure of part1',len(fwd(part1)))
print('import closure of clock files',len(fwd(clock)))
extra=['YM.Integration.WilsonReportingAbsoluteInletForecastMarket','YM.Integration.WilsonConditionalTaylorPurchase']
for e in extra: print(e, e in local, len(fwd([e])) if e in local else None)

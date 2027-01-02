import sys,os,pickle,re,subprocess
sys.argv=[sys.argv[0]]+sys.argv[1:]
here=os.path.dirname(os.path.abspath(__file__))
g=pickle.load(open(os.path.join(here,'graph.pkl'),'rb'))
def clos(ms):
    seen=set();st=list(ms)
    while st:
        m=st.pop()
        if m in seen or m not in g: continue
        seen.add(m); st+=g[m]
    return seen
base=clos(['YM.Integration.WilsonConditionalTaylorPosterior','YM.RG12SharpGram.Weak.Panels'])
print('base closure',len(base))
for m in sys.argv[1:]:
    print(m, m in g, m in base)
print('matching+Terms+Inventory:',len(clos(['YM.Integration.WilsonGraphPaperCorrelations','YM.Integration.WilsonReportingAbsoluteInletForecastMarket','YM.Integration.WilsonConditionalTaylorPurchase'])),
 'plus calendar files:',len(clos(['YM.Integration.WilsonGraphPaperCorrelations','YM.Integration.WilsonReportingAbsoluteInletForecastMarket','YM.Integration.WilsonConditionalTaylorPurchase','YM.Integration.WilsonThermometerWeakMatrixRun','YM.Integration.WilsonThermometerWeakMatrixDates','YM.Integration.WilsonThermometerWeakMatrixSchool'])))
for m in ['YM.Integration.WilsonReportingAbsoluteInletForecastMarket','YM.Integration.WilsonConditionalTaylorPurchase','YM.RG12SharpGram.Weak.Panels','YM.Integration.WilsonThermometerWeakMatrixClock','YM.Integration.WilsonThermometerWeakMatrixRun','YM.Integration.WilsonThermometerWeakMatrixDates','YM.Integration.WilsonThermometerWeakMatrixSchool','YM.Integration.WilsonOriginalSeparatedElection','YM.Integration.WilsonOriginalSeparatedCalendar','YM.Integration.WilsonOriginalSeparatedCourse','YM.Integration.WilsonOriginalCollarElection','YM.Integration.WilsonOriginalCollarPhysicalBooks','YM.Integration.WilsonOriginalCollarCensusSeats','YM.Integration.WilsonOriginalCollarWidthReceipt']:
    print('%6d %s  in GraphPaperCorrelations closure: %s  in original closure: %s'%(len(clos([m])),m,m in clos(['YM.Integration.WilsonGraphPaperCorrelations']),m in clos(['YangMills.WilsonProof.NativeSupport.PhysicalMatching.H7JointVisionWeakBookElection'])))

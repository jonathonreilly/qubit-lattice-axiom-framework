import sys,os,pickle
here=os.path.dirname(os.path.abspath(__file__))
g=pickle.load(open(os.path.join(here,'graph.pkl'),'rb'))
def clos(ms):
    seen=set();st=list(ms)
    for m in ms:
        if m not in g: print('MISSING',m)
    while st:
        m=st.pop()
        if m in seen or m not in g: continue
        seen.add(m); st+=g[m]
    return seen
I='YM.Integration.'
W=I+'WilsonThermometerWeakMatrixSchool'; S=I+'WilsonPositionProgramNestedElection'
three=[I+'WilsonReportingAbsoluteInletForecastMarket',I+'WilsonConditionalTaylorPurchase','YM.RG12SharpGram.Weak.Panels']
O='YangMills.WilsonProof.NativeSupport.PhysicalMatching.H7JointVisionWeakBookElection'
P=I+'WilsonConditionalTaylorPosterior'
def row(t,ms): print('%6d  %s'%(len(clos(ms)),t))
row('withMatrix',[W]); row('withMatrix + three conditions, own Supply still to be written',[W]+three)
row('withMatrix + existing Supply',[W,S]); row('withMatrix + existing Supply + three conditions',[W,S]+three)
row('original + three conditions',[O]+three)
row('ConditionalTaylorPosterior + three',[P]+three)
row('SelectedMarkedHistory + three',[I+'WilsonSelectedMarkedHistory']+three)
row('WeakMatrixRun + three',[I+'WilsonThermometerWeakMatrixRun']+three)
row('WeakMatrixRun + three + Supply',[I+'WilsonThermometerWeakMatrixRun',S]+three)
row('drafted calendar chain without the matching conclusions (CollarWidthReceipt + three)',[I+'WilsonOriginalCollarWidthReceipt']+three)
row('everything drafted (GraphPaperCorrelations)',[I+'WilsonGraphPaperCorrelations']+three)

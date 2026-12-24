import sys,importlib.util,io,contextlib
sys.argv=['closure.py','x']
def load(p,n):
    sp=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(sp)
    with contextlib.redirect_stdout(io.StringIO()): sp.loader.exec_module(m)
    return m
m=load('work/attack2/h4/scripts/closure.py','cl')
b=load('work/attack2/h4/scripts/built.py','bu')
I='YM.Integration.'
P='YangMills.WilsonProof.NativeSupport.'
rows=[
 ('recommended, withMatrix alone',[I+'WilsonThermometerWeakMatrixSchool']),
 ('recommended, withMatrix + the existing Supply',[I+'WilsonThermometerWeakMatrixSchool',I+'WilsonPositionProgramNestedElection']),
 ('recommended, original',[P+'PhysicalMatching.H7JointVisionWeakBookElection']),
 ('ordinary (no Supply needed)',[I+'WilsonThermometerOrdinarySchool']),
 ('cheaper: ConditionalTaylorPosterior.select + Terms + DoorRate',[I+'WilsonConditionalTaylorPosterior',I+'WilsonReportingAbsoluteInletForecastMarket','YM.RG12SharpGram.Weak.Panels']),
 ('  the same without the Terms file (Terms follows from Inventory)',[I+'WilsonConditionalTaylorPosterior','YM.RG12SharpGram.Weak.Panels']),
 ('richer: SingletonRent.selected + DoorRate',[I+'WilsonPhysicalMarkedDefectSelectedHistory','YM.RG12SharpGram.Weak.Panels']),
 ('calendar freedom: WeakMatrixClock',[I+'WilsonThermometerWeakMatrixClock']),
 ('calendar freedom: WeakMatrixRun',[I+'WilsonThermometerWeakMatrixRun']),
 ('calendar freedom: WeakMatrixRun + Terms + Inventory + DoorRate',[I+'WilsonThermometerWeakMatrixRun',I+'WilsonReportingAbsoluteInletForecastMarket',I+'WilsonConditionalTaylorPurchase','YM.RG12SharpGram.Weak.Panels']),
 ('  the same + the existing Supply',[I+'WilsonThermometerWeakMatrixRun',I+'WilsonReportingAbsoluteInletForecastMarket',I+'WilsonConditionalTaylorPurchase','YM.RG12SharpGram.Weak.Panels',I+'WilsonPositionProgramNestedElection']),
 ('matching conclusions: GraphPaperCorrelations',[I+'WilsonGraphPaperCorrelations']),
 ('whole matching theorem',['Comparators.Matching.Solution']),
]
print('%-72s %7s %s'%('what','files','not shown as built in the old logs'))
for n,ms in rows:
    s=m.clos(ms); print('%-72s %7d %d'%(n,len(s),len(s-b.K)))

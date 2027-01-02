# Which release files are known to have been compiled in the old replay (row 2471)?
# A module that compiled has all its imports compiled. Names are taken from the tables of successful builds
# (retry-index.md and restart-index.md with final result 0; "Built X" and "identical X" lines of replay.md and commands.md).
import re,sys,importlib.util
sys.argv=['closure.py','x']
sp=importlib.util.spec_from_file_location('cl','work/attack2/h4/scripts/closure.py'); m=importlib.util.module_from_spec(sp)
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): sp.loader.exec_module(m)
g=m.g
names=set()
D='record/ym4d-lean-replay-astra63/'
for f in ['retry-index.md','restart-index.md']:
    for l in open(D+f,encoding='utf-8',errors='replace'):
        k=re.match(r'^\|\s*2026-[^|]*\|\s*`([^`]+)`\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|',l)
        if k and k.group(3)=='0' and k.group(1) in g: names.add(k.group(1))
for f in ['replay.md','commands.md']:
    for l in open(D+f,encoding='utf-8',errors='replace'):
        k=re.search(r'\] Built ((?:YM|YangMills)[A-Za-z0-9_.]*)',l) or re.match(r'^\s*identical ((?:YM|YangMills)[A-Za-z0-9_./]*)',l)
        if k:
            x=k.group(1).replace('/','.')
            if x in g: names.add(x)
K=m.clos(names)
print('modules named as built:',len(names),' closure of these:',len(K))
W=m.clos(['YM.Integration.WilsonThermometerWeakMatrixSchool'])
N=m.clos(['YM.Integration.WilsonPositionProgramNestedElection'])
H=m.clos(['YangMills.WilsonProof.NativeSupport.PhysicalMatching.H7JointVisionWeakBookElection'])
T=m.clos(['YM.Integration.WilsonReportingAbsoluteInletForecastMarket','YM.Integration.WilsonConditionalTaylorPurchase','YM.RG12SharpGram.Weak.Panels','YM.Qlocal.Ramp'])
P=m.clos(['YM.Integration.WilsonConditionalTaylorPosterior'])
for n,s in [('withMatrix file',W),('withMatrix + Supply',W|N),('original',H),('Ramp + three conditions',T),('ConditionalTaylorPosterior',P)]:
    miss=s-K
    print('%-26s %6d files, not shown as built: %5d'%(n,len(s),len(miss)))
top='YM.Integration.WilsonThermometerWeakMatrixSchool'
print('files of the withMatrix closure not shown as built (last 25 by closure size):')
for x in sorted(W-K,key=lambda q:-len(m.clos([q])))[:25]: print('   ',len(m.clos([x])),x)
print()
sets={
 'ConditionalTaylorPosterior alone (Inventory + free slot + price theorem)':['YM.Integration.WilsonConditionalTaylorPosterior'],
 '  the same + ForecastMarket (Terms) + Panels (DoorRate)':['YM.Integration.WilsonConditionalTaylorPosterior','YM.Integration.WilsonReportingAbsoluteInletForecastMarket','YM.RG12SharpGram.Weak.Panels'],
 'PosteriorProjectionRootedSchedule':['YM.Integration.WilsonPosteriorProjectionRootedSchedule'],
 'SelectedMarkedHistory':['YM.Integration.WilsonSelectedMarkedHistory'],
 'PhysicalMarkedDefectSelectedHistory':['YM.Integration.WilsonPhysicalMarkedDefectSelectedHistory'],
 'Panels (DoorRate)':['YM.RG12SharpGram.Weak.Panels'],
 'ConditionalTaylorThreshold (price theorem)':['YM.Integration.WilsonConditionalTaylorThreshold'],
 'ForecastMarket (Terms)':['YM.Integration.WilsonReportingAbsoluteInletForecastMarket'],
 'ForecastMarket + Panels + Threshold + Ramp':['YM.Integration.WilsonReportingAbsoluteInletForecastMarket','YM.RG12SharpGram.Weak.Panels','YM.Integration.WilsonConditionalTaylorThreshold','YM.Qlocal.Ramp'],
 'ForecastElection':['YM.Integration.WilsonReportingAbsoluteInletForecastElection'],
 'GraphPaperCorrelations (matching conclusions)':['YM.Integration.WilsonGraphPaperCorrelations'],
}
for n,ms in sets.items():
    s=m.clos(ms); miss=s-K
    print('%-76s %6d files, not shown as built: %5d'%(n,len(s),len(miss)), sorted(miss)[:3] if len(miss)<6 else '')
print('upper bound for the old build: 26012 (+424 if the first direct files were not counted) ->','original needs at least',27837-26012,'(',27837-26012-424,') more; matching needs at least',36915-26012,'(',36915-26012-424,') more')

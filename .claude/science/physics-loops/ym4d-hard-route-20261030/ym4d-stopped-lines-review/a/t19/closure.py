# Import closure inside the November release. Own count, written after reading the report of h4 but not its scripts.
import os,re,sys
root='_releases/OpenAI-YM-20261104/lean'
imp=re.compile(r'^(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?([\w.«»\-]+)')
def path(m): return os.path.join(root,m.replace('.','/')+'.lean')
cache={}
def imports(m):
    if m in cache: return cache[m]
    r=[]
    with open(path(m),encoding='utf-8',errors='replace') as f:
        for line in f:
            s=line.strip()
            for part in ([s] if s.startswith(('import','public import','meta import')) else []):
                for name in re.findall(r'([A-Za-z_][\w.]*)',part):
                    if name in('import','public','meta','all'): continue
                    if os.path.exists(path(name)): r.append(name)
            if s.startswith(('namespace','open ','noncomputable','theorem','def ','/-!')) : 
                pass
    cache[m]=r
    return r
def closure(ms):
    seen=set(); st=list(ms)
    while st:
        m=st.pop()
        if m in seen: continue
        seen.add(m); st+=imports(m)
    return seen
sets={
 'select':['YM.Integration.WilsonConditionalTaylorPosterior'],
 'select + DoorRate':['YM.Integration.WilsonConditionalTaylorPosterior','YM.RG12SharpGram.Weak.Panels'],
 'withMatrix':['YM.Integration.WilsonThermometerWeakMatrixSchool'],
 'withMatrix + Supply':['YM.Integration.WilsonThermometerWeakMatrixSchool','YM.Integration.WilsonPositionProgramNestedElection'],
 'original':['YangMills.WilsonProof.NativeSupport.PhysicalMatching.H7JointVisionWeakBookElection'],
 'matching':['YM.Integration.WilsonGraphPaperCorrelations'],
}
for k,v in sets.items():
    print(k,len(closure(v)))

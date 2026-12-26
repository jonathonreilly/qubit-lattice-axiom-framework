import pickle
imp=pickle.load(open('work/refute-c/imp.pkl','rb')); local=set(imp)
def fwd(roots):
    seen=set(); st=[r for r in roots if r in local]
    while st:
        m=st.pop()
        if m in seen: continue
        seen.add(m); st.extend(x for x in imp[m] if x in local and x not in seen)
    return seen
# a new file holding the calendar wrappers up to the School file imports only School
S='YM.Integration.WilsonThermometerWeakMatrixSchool'
c=fwd([S]); print('closure School',len(c),'of',len(local),'not needed',len(local)-len(c))
A='YangMills.WilsonProof.NativeSupport.PhysicalMatching.H7JointVisionWeakBookElection'
c2=fwd([A]); print('closure H7 election',len(c2),'not needed',len(local)-len(c2))
# which of the 121 dependents of Correlations are there
rev={}
for m,L in imp.items():
    for x in L:
        if x in local: rev.setdefault(x,[]).append(m)
def back(r):
    seen=set(); st=[r]
    while st:
        m=st.pop()
        if m in seen: continue
        seen.add(m); st.extend(rev.get(m,[]))
    return seen
b=back('YM.Integration.WilsonGraphPaperCorrelations'); print('dependents incl. itself',len(b))

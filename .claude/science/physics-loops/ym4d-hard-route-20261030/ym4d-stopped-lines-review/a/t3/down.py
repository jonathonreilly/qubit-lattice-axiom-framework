import re
src=open('work/t3/closure2.py').read().split("names='''")[0]
exec(src)
def find(tail):
    c=[m for m in mods if m.endswith(tail)]
    return c
for t in ['Integration.WilsonThermometerWeakMatrixSchool','H7JointVisionWeakBookElection','Integration.WilsonGraphPaperCorrelations','Price.Intent']:
    c=find(t); print(t,c,[len(down([x])) for x in c])
print('dependents of WilsonGraphPaperCorrelations',len(up(find('Integration.WilsonGraphPaperCorrelations'))))

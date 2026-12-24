# For spot checks: every "`file.md` L.." citation in the new sections must point to an existing line of an existing file.
import re,os
rep=open('work/pass2/R38.md',encoding='utf-8').read()
bad=0; n=0
for m in re.finditer(r'`([A-Za-z0-9_./-]+\.md)`((?:[ ,]*(?:and )?L\d+(?:-L\d+)?)+)',rep):
    f,ls=m.group(1),m.group(2)
    c=[f,'record/'+f,'record/library/'+f,'record/ym4d-exercise-1208/committee-snapshot/'+f]
    path=next((x for x in c if os.path.exists(x)),None)
    if not path: print('no file',f); bad+=1; continue
    N=sum(1 for _ in open(path,encoding='utf-8',errors='replace'))
    for l in map(int,re.findall(r'L(\d+)',ls)):
        n+=1
        if l>N: print('beyond end',f,l,N); bad+=1
print('citations checked',n,'problems',bad)

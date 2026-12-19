from inventory import *
import csv
m=(S.parent/'dl/formalization.yaml/formalization.yaml').read_text().splitlines()
man={}
for i,l in enumerate(m):
 match=re.search(r'comparator_config: ComparatorChallenges/(.+?)\.json$',l)
 if not match: continue
 name=m[i+1].partition('declaration: ')[2];p=m[i+2].partition('file: ')[2]
 man.setdefault((match[1]+'.lean',name),[]).append((p,i+1))
n=0
with (S/'lean_hooks.tsv').open() as f,(S/'lean_checked.tsv').open('w') as t:
 for file,name,hooks in csv.reader(f,delimiter='\t'):
  ms=man.get((file,name),[])
  x=[]
  for p,j in ms:
   if p.endswith('.lean'):
    h=[h for h in hooks.split(' | ') if h.split(':')[0]==p[:-5].replace('/','.')]
    for a in h:
     i=int(a.split(':')[1])
     stmt=(A/'lean'/p).read_text().splitlines()[i-1].strip()
     if name.split('.')[-1] in stmt: x.append((p,j,i,stmt))
  if len(x)!=1:print(file,name,ms,hooks[:320],x)
  else:
   p,j,i,stmt=x[0]
   print(file,name,j,p,i,stmt,sep='\t',file=t)
   n+=1
print('matched',n)

"""Look for additional leads in the application notes only after screening core statements."""
from pathlib import Path
import re, csv
judge={r['file'] for r in csv.DictReader(open('work/judgments.tsv'),delimiter='\t')}
cues=re.compile('high priority|serious|first choice|promising|worth testing|recommended|strong candidate|crux|order.one|crossover|midpoint (?:swap|exchange|law)|commutator (?:law|gain)|endpoint rotations|compressed residual|flowed grid|physical flow|turned doubling|half.shift|half.period translation|periodic excess',re.I)
found=[]
outside=0
for r in csv.DictReader(open('drafts/new-tools.tsv'),delimiter='\t'):
 if r['file'] in judge: continue
 p=Path('_tools/tools')/r['file']
 s=p.read_text().partition("## Tried on")[2]
 outside+=1
 if (m:=cues.search(s)):
  found.append([len(found)+1,p.name,r['does'],m[0],s[max(0,m.start()-70):m.end()+120].replace('\n',' ')])
with open('work/extra.tsv','w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow(['id','file','does','trigger','context'])
 w.writerows(found)
print(outside, 'outside',len(found),'hits')

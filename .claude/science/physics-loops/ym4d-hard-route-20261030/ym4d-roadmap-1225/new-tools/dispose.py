import csv
groups=[
 ("repaired", "Prompted the small-correction and menu test in §10.2.",[34,58,99]),
 ("slit","Needs a bounded analytic continuation with enough gain. See §11.",[3,13,20,77]),
 ("pressure","Needs calibrated pressure, cutoff or two-sided recursion estimates. See §11.",[1,14,19,23,39,56,57,59,61,69,87,94,101]),
 ("tails","Needs coefficient, tail, spectral count or truncation estimates at physical size.",[8,12,17,22,28,38,42,44,46,47,63,65,66,67,78,79,85,88]),
 ("local","Local response, twist or commutator estimate missing a transfer comparison.",[2,6,11,18,21,27,48,50,76,80,92,98]),
 ("transport","Needs a uniform conditional, dissipative or sensitivity estimate on the interacting path.",[5,7,10,16,24,25,26,31,32,36,49,52,55,71,72,75,81,82,90,91,93,97]),
 ("labels","Needs recoverability from finite labels, label mixing or a uniform conditional error bound.",[15,29,30,37,51,54,60,62,68,83,86,95,96,100]),
 ("other","Requires another representation, observable or ensemble. No direct path to the seed identified.",[4,9,33,35,40,41,43,45,53,64,70,73,74,84,89])]
rows=list(csv.DictReader(open('work/extra.tsv'),delimiter='\t'))
vs={}
for g,r,ids in groups:
 for n in ids:
  assert n not in vs,n
  vs[n]=(g,r)
assert set(vs)==set(range(1,len(rows)+1)),set(vs)^set(range(1,len(rows)+1))
with open('work/extra-judgments.tsv','w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow(['id','file','disposition','test or missing input'])
 for row in rows: w.writerow([row['id'],row['file'],*vs[int(row['id'])]])
print(len(rows),"additional dispositions")

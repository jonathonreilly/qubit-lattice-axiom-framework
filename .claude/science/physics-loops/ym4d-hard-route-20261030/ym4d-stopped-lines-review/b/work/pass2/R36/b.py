# fast search in the large run files: python3 b.py 'REGEX' [width] [max per file]
import re,sys,os
pat=re.compile(sys.argv[1]); w=int(sys.argv[2]) if len(sys.argv)>2 else 300; m=int(sys.argv[3]) if len(sys.argv)>3 else 30
files=['ym4d-fresh-attack-astra63/build.md','ym4d-fresh-attack-b-astra63/build.md','ym4d-method-transfer-astra63/transfer.md','ym4d-method-transfer-1214-astra63/transfer.md','ym4d-two-slab-astra63/solution.md','ym4d-two-slab-b-astra63/solution.md','ym4d-cube-attack-astra63/solution.md','ym4d-link-cov-astra63/solution.md']
for f in files:
    n=0; tot=0
    for i,l in enumerate(open('record/'+f,errors='replace'),1):
        k=pat.search(l)
        if k:
            tot+=1
            if n<m:
                n+=1; a=max(0,k.start()-w//2); print(f'{f.split("/")[0][5:]}:{i}: {l[a:a+w].rstrip()}')
    print(f'## {f}: {tot} hits')

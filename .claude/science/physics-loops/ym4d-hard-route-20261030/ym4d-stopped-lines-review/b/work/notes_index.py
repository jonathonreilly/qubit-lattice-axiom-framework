import json,re,os
idx=json.load(open('work/rows.json'))
lib='record/library'
out={}
for n in range(1924,2441):
    for k in (str(n),str(n)+'a',str(n)+'b'):
        if k not in idx: continue
        t=idx[k]
        files=[]
        for m in re.findall(r'library/([A-Za-z0-9_.\-]+?\.md)',t):
            if m not in files: files.append(m)
        out[k]=[f for f in files if os.path.exists(os.path.join(lib,f))]
json.dump(out,open('work/row_files.json','w'),indent=0)
miss=[k for k,v in out.items() if not v]
print(len(out),'rows; without an existing note:',len(miss))
print(miss)

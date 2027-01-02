# For every "`file.md` line(s) a-b" style citation in review.md: does the file exist, and is it long enough?
import re,os
s=open('review.md',encoding='utf-8').read()
alias={'MT':'record/ym4d-method-transfer-astra63/transfer.md','FB':'record/ym4d-fresh-attack-b-astra63/build.md','FA':'record/ym4d-fresh-attack-astra63/build.md'}
n={k:sum(1 for _ in open(v,encoding='utf-8',errors='replace')) for k,v in alias.items()}
bad=0
for k in alias:
    for m in re.finditer(r'\b'+k+r' (?:lines? )?(\d{3,5})(?:-(\d{3,5}))?',s):
        a=int(m.group(1)); b=int(m.group(2) or a)
        if b>n[k] or b<a: bad+=1; print('BAD',m.group(0),n[k])
files=sorted(set(re.findall(r'`([A-Za-z0-9_./<>-]+\.(?:md|lean|patch|py|c|log|txt))`',s)))
for f in files:
    c=[f,'record/library/'+f,'record/'+f,'_releases/OpenAI-YM-20261104/lean/'+f,'_releases/OpenAI-YM-20261028/'+f,'work/'+f,'record/ym4d-lean-replay-astra63/'+f,'record/ym4d-method-transfer-b-astra63/'+f]
    if not any(os.path.exists(x) for x in c):
        hits=[os.path.join(r,f.split('/')[-1]) for r,d,fs in os.walk('record') if f.split('/')[-1] in fs][:3]
        print('NOT DIRECT',f,hits)
print('files checked',len(files),'bad ranges',bad)

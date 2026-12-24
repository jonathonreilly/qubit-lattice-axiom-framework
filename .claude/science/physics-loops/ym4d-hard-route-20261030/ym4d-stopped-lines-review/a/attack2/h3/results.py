import os,re
root='record/library'
fs=[f for f in sorted(os.listdir(root)) if re.match(r'(plan-|next-plan)',f) and f.endswith('.md') and 'check' not in f]
for f in fs:
    t=open(os.path.join(root,f),encoding='utf-8',errors='replace').read().split('\n')
    print('=====',f,len(t))
    for n,l in enumerate(t,1):
        if l.startswith('RESULT') or 'RESULT:' in l[:12]:
            print(f'  {n}: {l[:1500]}')

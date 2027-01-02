import random,re
rows=[]
for i in range(1,7):
    for l in open(f'work/tab{i}.md',encoding='utf-8'):
        if l.startswith('| ') and not l.startswith('| **') and not l.startswith('| Rows') and not l.startswith('|---'):
            c=[x.strip() for x in l.strip().strip('|').split(' | ')]
            if len(c)>=5 and not re.match(r'(Not a line|Not lines|Finished)',c[-1]): rows.append((c[0],c[1],c[2],' | '.join(c[3:-1]),c[-1]))
print(len(rows))
random.seed(20261223)
s=random.sample(rows,22)
with open('work/claims_table.md','w',encoding='utf-8') as f:
    for n,(a,b,c,d,e) in enumerate(s,1):
        f.write(f'{n}. Rows {a}. What: {b}\n   Claimed stop: {c}\n   Claimed reason: {d}\n   Claimed verdict: {e}\n\n')

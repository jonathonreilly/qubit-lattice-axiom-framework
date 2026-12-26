import json,re
R=json.load(open('work/rows.json'))
it=R.items() if isinstance(R,dict) else [(e.get('n') or e.get('row'),e) for e in R]
tab=''.join(open(f'work/tab{i}.md',encoding='utf-8').read() for i in range(1,7))
for k,v in it:
    m=re.match(r'\d+',str(k))
    if not m or not 1924<=int(m.group())<=2440: continue
    t=v if isinstance(v,str) else json.dumps(v,ensure_ascii=False)
    name=re.search(r'`([^`]+)`',t); name=name.group(1) if name else ''
    head=t[:900]
    if re.search(r'neon|carbon|argon|agy|grok',name,re.I) or re.search(r'(?i)(on|to|for|by) (google )?(gemini|neon|carbon|argon|grok|agy)',head):
        d=re.search(r'(DONE|KILL|RESULT)[^|]{0,260}',t)
        print(k,'|',name,'|',(d.group(0) if d else '')[:260].replace('\n',' '))

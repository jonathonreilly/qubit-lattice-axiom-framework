import sys,re
p=sys.argv[1]; a=int(sys.argv[2]); b=int(sys.argv[3])
txt=open(p,encoding='utf-8',errors='replace').read()
parts=re.split(r'(?m)^\[\[page (\d+)\]\]\s*$',txt)
# parts[0]=pre, then num, body
d={}
for i in range(1,len(parts),2):
    d[int(parts[i])]=parts[i+1]
for n in range(a,b+1):
    print("=====[page %d]====="%n)
    print(d.get(n,"(missing)").strip())

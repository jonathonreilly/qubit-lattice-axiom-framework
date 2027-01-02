import re,sys
rows={}
with open('(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record/FINISH.md',encoding='utf-8') as f:
    for i,l in enumerate(f,1):
        m=re.match(r'^\| (\d+)([a-z]?) \|',l)
        if m: rows.setdefault(int(m.group(1)),[]).append((i,l))
def grep(pat,lo,hi,w=140,maxper=4):
    r=re.compile(pat)
    for n in range(lo,hi+1):
        for i,l in rows.get(n,[]):
            ms=list(r.finditer(l))
            if ms:
                nm=re.match(r'^\| \d+[a-z]? \| `?([^`|]*)`?',l)
                print(f'--- {n} L{i} {nm.group(1) if nm else ""} [{len(ms)}]')
                last=-1000
                c=0
                for m in ms:
                    if m.start()<last+w: continue
                    last=m.end(); c+=1
                    if c>maxper: break
                    print('    ...'+l[max(0,m.start()-w):m.end()+w].replace('\n',' '))
if __name__=='__main__':
    if sys.argv[1]=='row':
        n=int(sys.argv[2]); a=int(sys.argv[3]) if len(sys.argv)>3 else 0; b=int(sys.argv[4]) if len(sys.argv)>4 else 6000
        for i,l in rows.get(n,[]): print(f'[{n} L{i} len {len(l)}]',l[a:b])
    else:
        grep(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]) if len(sys.argv)>5 else 140,int(sys.argv[6]) if len(sys.argv)>6 else 4)

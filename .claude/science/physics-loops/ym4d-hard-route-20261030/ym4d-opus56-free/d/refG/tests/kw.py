import re,sys
t=open(sys.argv[1]).read().replace('\n',' ');t=re.sub(r'\s+',' ',t);w=int(sys.argv[3]) if len(sys.argv)>3 else 300;n=int(sys.argv[4]) if len(sys.argv)>4 else 12
last=-10**9;c=0
for m in re.finditer(sys.argv[2],t,re.I):
    if m.start()-last<w: continue
    last=m.start();c+=1
    if c>n: break
    print('['+str(m.start())+'] ...'+t[max(0,m.start()-w):m.end()+w]+'...\n')

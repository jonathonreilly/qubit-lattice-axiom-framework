# print sentences of a note that name something undone (to cross-check the report entries)
import re,sys,io
p=sys.argv[1]
rx=re.compile(r"(not carried out|not done|did not|do not know|don't know|not proved|unproved|not computed|not checked|not tested|untested|not attempted|not tried|remains? (open|undetermined|unproved|unknown)|is open|are open|stays? open|OPEN|would need|would require|would have to|needs? (a|an|the|control|to)|requires?|I have no|I know no|no proof|I found no|could|not decided|not established|unknown|GUESSED|not known|not followed|not pursued|not used|left open|missing|further|separate(ly)? (result|question|estimate)|not estimated|not bound|not run|not search|cheapest|one could|one can (also|instead)|alternative|instead|should|next step|natural)",re.I if False else 0)
t=io.open(p,encoding='utf-8').read().split('\n')
out=[]
for i,l in enumerate(t,1):
    if not rx.search(l): continue
    # split into sentences, keep matches
    ss=re.split(r'(?<=[\.\!\?])\s+(?=[A-Z\*\[\$\(`])',l)
    for x in ss:
        if rx.search(x):
            x=x.strip()
            if len(x)>420: 
                m=rx.search(x); a=max(0,m.start()-210); x=('…' if a else '')+x[a:a+420]+'…'
            out.append('%d: %s'%(i,x))
print(p, len(t),'lines;',len(out),'sentences;',sum(map(len,out)),'chars')
a=int(sys.argv[2]) if len(sys.argv)>2 else 0
b=int(sys.argv[3]) if len(sys.argv)>3 else 10**9
c=0
for o in out:
    if c>=a and c<b: print(o)
    c+=len(o)+1

import sys, re, html
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True); s.out=[]; s.skip=0; s.math=0
    def handle_starttag(s,t,a):
        a=dict(a)
        if t in('script','style'): s.skip+=1
        if t=='math':
            s.math+=1
            if s.math==1: s.out.append(' $'+(a.get('alttext') or '')+'$ ')
        if t in('p','div','h1','h2','h3','h4','h5','li','tr','section'): 
            if not s.math: s.out.append('\n')
    def handle_endtag(s,t):
        if t in('script','style'): s.skip-=1
        if t=='math': s.math-=1
        if t in('p','h1','h2','h3','h4','h5'): 
            if not s.math: s.out.append('\n')
    def handle_data(s,d):
        if s.skip or s.math: return
        s.out.append(d)
p=P(); p.feed(open(sys.argv[1],encoding='utf-8').read())
t=''.join(p.out); t=re.sub(r'[ \t]+',' ',t); t=re.sub(r'\n\s*\n+','\n\n',t)
open(sys.argv[2],'w').write(t)
print(len(t))

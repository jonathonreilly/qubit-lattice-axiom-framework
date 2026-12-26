import sys,re,html
from html.parser import HTMLParser
class T(HTMLParser):
    def __init__(s): super().__init__(); s.o=[]; s.skip=0
    def handle_starttag(s,t,a):
        a=dict(a)
        if t in('script','style'): s.skip+=1
        if t=='math' and a.get('alttext'): s.o.append(' $'+a['alttext']+'$ '); s.skip+=1
        if t in('p','div','section','h1','h2','h3','h4','li','tr'): s.o.append('\n')
    def handle_endtag(s,t):
        if t in('script','style','math') and s.skip: s.skip-=1
    def handle_data(s,d):
        if not s.skip: s.o.append(d)
src,dst=sys.argv[1:3]
p=T(); p.feed(open(src,encoding='utf-8',errors='replace').read())
x=re.sub(r'[ \t]+',' ',''.join(p.o)); x=re.sub(r'\n\s*\n+','\n',x)
open(dst,'w').write(x); print(dst,len(x))

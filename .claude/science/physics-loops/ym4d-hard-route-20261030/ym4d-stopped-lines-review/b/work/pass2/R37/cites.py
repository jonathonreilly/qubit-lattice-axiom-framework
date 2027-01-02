# list every citation of one of my 15 notes in review.md with the text around it
import re,io
names=['cmteg-windingcol-opus','cmteh-nexito-astra62','cmtei-windowcov-opus','cmtei-formLnoise-astra62','cmtei-noisevertex-opus','cmtej-cruxledger-anthropic','cmtej-loop-transfer','cmtej-flux-average','cmtek-crossover-openai','cmtel-october-anchor','cmtel-wall-current','cmtem-spatial-trace','cmtep-boundary-influence','cmtep-periodic-return-tail','cmteq-low-energy-complement']
t=io.open('review.md',encoding='utf-8').read().split('\n')
for n in names:
    print('==',n)
    for i,l in enumerate(t,1):
        for m in re.finditer(re.escape(n),l):
            a=max(0,m.start()-230); b=min(len(l),m.end()+110)
            print('  review L%d: …%s…'%(i,l[a:b]))

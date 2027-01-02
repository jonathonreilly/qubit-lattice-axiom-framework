import os,re,sys,glob
pats=[('Hellinger',r'Hellinger'),('affinity',r'affinit'),('cond.information',r'conditional (?:mutual )?information'),('Shannon',r'Shannon'),('separable majorant',r'separable'),('product state',r'product.state'),('two strips',r'\bstrips?\b'),('trace budget',r'trace budget|trace mass|∫ ?m\^?\{?-?4'),('a-theorem',r'a-theorem|a_\{?\\?(?:rm )?(?:uv|UV)|31/18|31c'),('ANEC/null energy',r'ANEC|null.energy'),('phase space',r'phase.space'),('field completeness',r'point field|Bostelmann|local field'),('three-stress',r'three-stress|three stress|<TTT>|TTT'),('Maxwell UV three',r'three-point'),('rare phase / realized phase',r'receding plane|empirical|conditioned phase|extremal phase|extreme phase'),('small volume',r'small.volume|femto|small box|toron'),('negative covariance',r'negative covariance|covariance sign|negative plaquette')]
cp=[(a,re.compile(b,re.I)) for a,b in pats]
fs=sorted(glob.glob('record/library/plan-*-astra63.md')+glob.glob('record/library/next-plan*-astra63.md'))
fs=[f for f in fs if 'stopped-lines' not in f]
print('%-44s'%'',' '.join(a[:9].rjust(9) for a,_ in pats))
for f in fs:
    t=open(f,encoding='utf-8',errors='replace').read()
    print('%-44s'%os.path.basename(f),' '.join(str(len(c.findall(t))).rjust(9) for _,c in cp))

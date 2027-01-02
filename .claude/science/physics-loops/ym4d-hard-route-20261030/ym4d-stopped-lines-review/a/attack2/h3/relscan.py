import os,re,sys
root='_releases'
pats=[('rho2',r'rho.?2|rho₂|ρ₂|ρ_2'),('spin2',r'[Ss]pin.?[Tt]wo|spinTwo|spin2\b'),('kallen',r'[Kk][aä]ll|Lehmann|spectralDensity|spectral density'),('gap',r'massGap|MassGap|mass gap'),('infrared',r'[Ii]nfrared|longDistance|long.?distance|large.?distance'),('cuv',r'c_uv|cUV|c_UV|centralCharge|central charge'),('pressure',r'[Pp]ressure'),('curl',r'\bcurl\b|Curl'),('anec',r'ANEC|nullEnergy|null energy|null.?energy'),('decay',r'\bdecay\b|Decay'),('cluster',r'[Cc]lustering')]
cp=[(a,re.compile(b)) for a,b in pats]
tot={a:0 for a,_ in pats}; fil={a:{} for a,_ in pats}; n=0
for d,_,fs in os.walk(root):
    for f in fs:
        p=os.path.join(d,f)
        if os.path.getsize(p)>2e7 or not f.endswith(('.lean','.md','.txt','.json','.tex')): continue
        n+=1
        t=open(p,encoding='utf-8',errors='replace').read()
        for a,c in cp:
            k=len(c.findall(t))
            if k: tot[a]+=k; fil[a][p]=k
print('files',n)
for a,_ in pats:
    print(a,tot[a],len(fil[a]),sorted(fil[a].items(),key=lambda x:-x[1])[:12])

import os,hashlib,collections
A='_releases/OpenAI-YM-20261028'; B='_releases/OpenAI-YM-20261104'
names="Slabs Pack Mixture Spectrum Stress Differential Words Schwinger Kolmogorov Dynamics Projection HeadlineSpec Closed Null Lift Centered Construction Frequencies HeatLift MinkGeometry WilsonTrace MainConstruction Almanac Register Jet Action Spreads Rad CampaignAccepted Endpoint Global Last PithWall ExchangeRegime TraceExclusions".split()
def idx(R):
    d=collections.defaultdict(list)
    for r,ds,fs in os.walk(R):
        for f in fs:
            if f.endswith('.lean') and f[:-5] in names:
                p=os.path.join(r,f); b=open(p,'rb').read()
                d[f[:-5]].append((p[len(R)+1:],hashlib.sha256(b).hexdigest()[:10],len(b)))
    return d
a=idx(A); b=idx(B)
for n in names:
    ha={h for _,h,_ in a[n]}; hb={h for _,h,_ in b[n]}
    print(n,'oct',len(a[n]),'nov',len(b[n]),'identical',len(ha&hb), 'oct-only',[p for p,h,_ in a[n] if h not in hb][:4])

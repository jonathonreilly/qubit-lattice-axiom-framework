# bare names such as heat26 (without .md): do they exist as followup files?
import re,os
B="(SSD)/Mac Storage/Work/Codex/ym4d/review-a/"
F=B+"_astra-thread/research/mass-gap/ym4d-20261215/followup/"
ex=set(f[:-3] for f in os.listdir(F) if f.endswith('.md'))
for fn in ('data1.py','data2.py','rest.md'):
    s=open(B+'work/sweepH/'+fn).read()
    for m in sorted(set(re.findall(r'(?<![A-Za-z0-9_/-])([a-z]+[0-9]+[a-z]?)(?![A-Za-z0-9_])',s))):
        print(fn,m,'ok' if m in ex else 'NOT A FILE')

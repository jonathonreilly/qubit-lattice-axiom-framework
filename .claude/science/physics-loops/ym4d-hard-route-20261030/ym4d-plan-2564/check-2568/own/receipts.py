# Compare the run texts used with the bodies printed in PLAN.  Plain text comparison only.
import re,hashlib,io
L='.claude/science/physics-loops/ym4d-hard-route-20261030/'
rd=lambda p: open(p,encoding='utf-8').read()
plan=rd(L+'library/next-plan-2564-astra63.md')
S=rd(L+'ym4d-plan-2564/briefs/S.txt').strip()
C=rd(L+'ym4d-plan-2564/briefs/C.txt').strip()
b67=rd(L+'committee-Y/BRIEF-2567.txt'); b68=rd('BRIEF.txt'); b68l=rd(L+'committee-Y/BRIEF-2568.txt')
bodies=[b.strip() for b in re.findall(r'```text\n(.*?)```',plan,flags=re.S)]
print('S body in PLAN:', S in bodies, ' S body in BRIEF-2567:', S in b67)
print('C body in PLAN:', C in bodies, ' C body in BRIEF.txt:', b68.startswith(C), ' BRIEF.txt = BRIEF-2568:', b68==b68l)
app=lambda t: t[t.index('Process appendix'):t.index('---\nLogistics')]
print('process appendix identical in both briefs:', app(b67)==app(b68))
inp=rd(L+'library/plan-2564-S-astra63.md')
for i in (1,2,3):
    log=rd(L+f'ym4d-plan-2564/S-2567/strip-{i}.log').strip()
    print(f'strip-{i}.log embedded verbatim in INPUT:', log in inp)
print('INPUT lines', inp.count('\n'), 'last line starts RESULT:', inp.strip().split('\n')[-1].startswith('RESULT:'))

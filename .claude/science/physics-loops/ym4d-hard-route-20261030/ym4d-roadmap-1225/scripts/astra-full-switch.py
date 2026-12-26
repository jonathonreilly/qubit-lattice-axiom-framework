# adds the "full" switch to pace.py: a file "full" beside it holds the reset time of the week in which Astra runs without the line
import sys,os
p=sys.argv[1]; s=open(p).read()
if 'full' not in s:
    a='u,r,c=map(float,sys.argv[1:4]);'
    b='''import os
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),"full")   # owner 2026-12-26: full use of Astra until the announced reset; holds only for the week whose reset time is in the file
if os.path.exists(F) and abs(float(open(F).read())-float(sys.argv[2]))<3600 and time.time()<float(sys.argv[2]): print("GO 100 "+sys.argv[1]); sys.exit()
'''
    assert s.count(a)==1; s=s.replace(a,b+a); open(p,'w').write(s)

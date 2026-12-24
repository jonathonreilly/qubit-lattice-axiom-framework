import os,importlib.util
here=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location("refK_growth_exact",os.path.join(here,"refK_growth_exact.py"))
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
src=open(os.path.join(here,"refK_growth_exact.py")).read()
import re
rows=re.findall(r'\("(row\d)",\'([0-9.]+)\',\'([0-9.]+)\',"([0-9, ]+)"\)',src)
best={'row1':'0.1817','row2':'0.0604','row3':'0.0854','row4':'0.0640','row5':'0.1026','row6':'0.0873'}
ok=True
for n,y,r,s in rows:
    o=m.run(n+" better rate",m.parse(s),y,best[n],verbose=False); ok=ok and o[1]
print("ALL PROVED:",ok)

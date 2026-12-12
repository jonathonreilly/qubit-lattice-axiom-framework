from inventory import *
from pypdf import PdfReader
import resource
def extract(p,d):
 with p.open('rb') as f, (S/d).open('w') as g:
  r=PdfReader(f)
  for i,page in enumerate(r.pages,1):
   print('--- p.',i,'---',file=g)
   print(page.extract_text(),file=g)
   if hasattr(r,'resolved_objects'):r.resolved_objects.clear()
  print(d, len(r.pages),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
if __name__=='__main__':
 extract(R/'remark.pdf','remark.txt')
 extract(W,'jw.txt')

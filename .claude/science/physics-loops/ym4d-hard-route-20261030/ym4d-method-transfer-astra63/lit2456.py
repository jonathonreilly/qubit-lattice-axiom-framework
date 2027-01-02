from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlparse
from hashlib import sha256
from pypdf import PdfReader
import re,sys,resource
s=Path(__file__).resolve().parent
for paper in sys.argv[1:]:
 assert re.fullmatch(r'\d{4}\.\d{4,5}|hep-th/\d{7}|gr-qc/\d{7}|math-ph/\d{7}',paper)
 slug=paper.replace('/','-')
 d=s.parent/'dl'/('lit-'+slug)
 d.mkdir()
 path=d/'paper.pdf'
 try:
  with urlopen('https://arxiv.org/pdf/'+paper,timeout=45) as r:
   assert urlparse(r.url).scheme=='https'
   depth=0
   digest=sha256()
   with path.open('xb') as f:
    while True:
     b=r.read(65536)
     if not b:break
     if depth==0:assert b.startswith(b'%PDF-')
     depth+=len(b)
     assert depth<40000000
     f.write(b)
     digest.update(b)
  print(slug,depth,digest.hexdigest())
  with path.open('rb') as f,(s/('lit-'+slug+'.txt')).open('x') as out:
   pdf=PdfReader(f)
   for j,page in enumerate(pdf.pages,1):
    print('---- page',j,'----',file=out)
    print(page.extract_text(),file=out)
    pdf.resolved_objects.clear()
   print(len(pdf.pages),'pages',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
 except Exception as err:
  print(slug,'failure',type(err).__name__,getattr(err,'code',''))
  sys.exit(1)

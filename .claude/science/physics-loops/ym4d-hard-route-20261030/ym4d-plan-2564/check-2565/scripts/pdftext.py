import sys,pypdf
r=pypdf.PdfReader(sys.argv[1]); out=open(sys.argv[2],'w')
for i,p in enumerate(r.pages): out.write('\n\f[[page %d]]\n'%(i+1)); out.write(p.extract_text() or '')
print(sys.argv[2],len(r.pages),'pages')

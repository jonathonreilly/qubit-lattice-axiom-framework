import sys
src,dst=sys.argv[1],sys.argv[2]
try:
    import fitz
    d=fitz.open(src)
    with open(dst,'w') as f:
        for i,p in enumerate(d):
            f.write(f"\n=====PAGE {i+1}=====\n"); f.write(p.get_text())
    print('fitz',len(d))
except Exception as e:
    print('fitz failed',e)
    from pypdf import PdfReader
    r=PdfReader(src)
    with open(dst,'w') as f:
        for i,p in enumerate(r.pages):
            f.write(f"\n=====PAGE {i+1}=====\n"); f.write(p.extract_text())
    print('pypdf',len(r.pages))

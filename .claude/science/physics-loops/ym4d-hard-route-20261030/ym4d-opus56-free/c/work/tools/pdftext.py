# crude text extraction from a PDF with Flate streams: python3 -I tools/pdftext.py file.pdf > out.txt
import sys,re,zlib
d=open(sys.argv[1],'rb').read()
print("size",len(d),"fonts:",sorted(set(re.findall(rb"/BaseFont\s*/([A-Za-z0-9+\-]+)",d)))[:40],"images:",d.count(b"/Subtype /Image")+d.count(b"/Subtype/Image"))
n=0
for m in re.finditer(rb"stream\r?\n",d):
    i=m.end(); j=d.find(b"endstream",i); raw=d[i:j]
    try: t=zlib.decompress(raw)
    except Exception:
        try: t=zlib.decompressobj().decompress(raw)
        except Exception: continue
    if b"BT" not in t or (b"Tj" not in t and b"TJ" not in t): continue
    n+=1; out=[]
    for a in re.finditer(rb"\[((?:\\.|[^\]])*)\]\s*TJ|\(((?:\\.|[^()\\])*)\)\s*Tj|(-?[\d.]+)\s+(-?[\d.]+)\s+T[dD]|T\*|ET",t):
        g=a.group(0)
        if a.group(1) is not None:
            s=b""
            for b in re.finditer(rb"\(((?:\\.|[^()\\])*)\)|(-?[\d.]+)",a.group(1)):
                if b.group(1) is not None: s+=b.group(1)
                elif float(b.group(2))<-200: s+=b" "
            out.append(s.decode('latin1'))
        elif a.group(2) is not None: out.append(a.group(2).decode('latin1'))
        elif a.group(3) is not None: out.append("\n" if abs(float(a.group(4)))>0.5 else " ")
        else: out.append("\n")
    print("\n=== page stream",n); print("".join(out))

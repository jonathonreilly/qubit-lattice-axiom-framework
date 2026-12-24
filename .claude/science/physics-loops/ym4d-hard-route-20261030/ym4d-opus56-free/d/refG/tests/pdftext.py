# minimal text extraction from a PDF (FlateDecode content streams, TJ/Tj operators); usage: python3 -I pdftext.py in.pdf > out.txt
import re,zlib,sys
data=open(sys.argv[1],'rb').read()
out=[]
lig={0x0b:'ff',0x0c:'fi',0x0d:'fl',0x0e:'ffi',0x0f:'ffl',0x1b:'ff',0x1c:'fi',0x1d:'fl',0x1e:'ffi',0x1f:'ffl',0x7b:'-',0x7c:'-',0x22:'"',0x5c:'"'}
def unesc(b):
    r=[];i=0
    while i<len(b):
        c=b[i]
        if c==0x5c and i+1<len(b):
            d=b[i+1]
            if 0x30<=d<=0x37:
                j=i+1;v=0
                while j<len(b) and j<i+4 and 0x30<=b[j]<=0x37: v=v*8+b[j]-0x30;j+=1
                r.append(v&255);i=j;continue
            m={0x6e:10,0x72:13,0x74:9,0x62:8,0x66:12}
            r.append(m.get(d,d));i+=2;continue
        r.append(c);i+=1
    s=''
    for c in r:
        if c in lig and c<0x20: s+=lig[c]
        elif 0x20<=c<0x7f: s+=chr(c)
        else: s+='~'
    return s
tok=re.compile(rb'\((?:\\.|[^\\()]|\((?:\\.|[^\\()])*\))*\)|<[0-9A-Fa-f\s]+>|-?\d*\.?\d+|\[|\]|[A-Za-z\'"*]+',re.S)
for m in re.finditer(rb'stream\r?\n',data):
    st=m.end();en=data.find(b'endstream',st)
    raw=data[st:en]
    try: d=zlib.decompressobj().decompress(raw)
    except Exception: continue
    if b'TJ' not in d and b'Tj' not in d: continue
    line='';arr=None;stack=[]
    for t in tok.finditer(d):
        w=t.group(0)
        if w==b'[': arr=[];continue
        if w==b']': continue
        if w[:1]==b'(':
            s=unesc(w[1:-1])
            if arr is not None: arr.append(s)
            else: stack.append(s)
            continue
        if w[:1]==b'<' : 
            h=re.sub(rb'\s','',w[1:-1]) if False else w[1:-1].replace(b' ',b'').replace(b'\n',b'')
            try: s=unesc(bytes.fromhex(h.decode()).replace(b'\\',b'\\\\'))
            except Exception: s=''
            (arr if arr is not None else stack).append(s);continue
        if re.fullmatch(rb'-?\d*\.?\d+',w):
            if arr is not None and float(w)<-200: arr.append(' ')
            stack.append(float(w));continue
        if w in(b'TJ',b'Tj'):
            if arr is not None: line+=''.join(arr);arr=None
            else: line+=''.join(x for x in stack if isinstance(x,str))
            stack=[];continue
        if w in(b'Td',b'TD'):
            nums=[x for x in stack if isinstance(x,float)]
            if len(nums)>=2 and abs(nums[-1])>4: line+='\n'
            else: line+=' '
        elif w in(b'Tm',b"T*"): line+='\n'
        stack=[];
        if w!=b'TJ': arr=None
    out.append(line)
sys.stdout.write('\n=====PAGE=====\n'.join(out))

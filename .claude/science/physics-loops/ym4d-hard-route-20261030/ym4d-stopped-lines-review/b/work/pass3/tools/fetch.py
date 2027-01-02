# GET of public files of the pinned commit; checks each git blob id. usage: fetch.py tree.json outdir regex...
import json,sys,re,subprocess,hashlib,os,urllib.parse
d=json.load(open(sys.argv[1])); out=sys.argv[2]; pats=sys.argv[3:]
base="https://raw.githubusercontent.com/ethanwsussman/Yang--Mills-LLM-experiment/3932084a9b82fc79466b4a2faad9ec032b637445/"
done=set()
for e in d["tree"]:
    if e["type"]!="blob": continue
    b=e["path"].split("/")[-1]
    if not any(re.fullmatch(p,b) for p in pats): continue
    if e["path"] in done: continue
    done.add(e["path"])
    f=os.path.join(out,b)
    if os.path.exists(f): print("have",b); continue
    r=subprocess.run(["curl","-sS","-L","--max-time","120","-o",f,"-w","%{http_code}",base+urllib.parse.quote(e["path"])],capture_output=True,text=True)
    s=open(f,"rb").read()
    h=hashlib.sha1(b"blob %d\0"%len(s)+s).hexdigest()
    print(r.stdout,b,len(s),"ID OK" if h==e["sha"] else "ID MISMATCH",e["path"].split("/")[-2])

"""Finite tables for a second checker. The checker rebuilds all local transitions."""
from array import array
from fractions import Fraction as F
from pathlib import Path
import json
from math import ceil

from gram import cached_pricing,GQ
from child_delete import HUB, nb, normalize, prep, raw_history, incoming, subset_choice
from source_first import cavity_prices, root_weights
from mass_certificate import SCALE as S, PRICE_SCALE as P, expand
from local_certificate import guard

FLOW=10**18
PACK=128

def enc(k,j):
    return 1 if j[0]<k[0] else 2 if j[0]>k[0] else 3+j[1]

def raw_graph(mem):
    count=8**mem
    keys=list(range(0,5*count,count)); done=set(keys)
    for key in keys:
        i,h=divmod(key,count);k=(0,i)
        hist=raw_history(i,h,mem)
        for j in nb(k):
            if j in hist: continue
            new=j[1]*count+enc(j,k)+8*(h%(count//8))
            if new not in done:
                done.add(new);keys.append(new)
    keys.sort(); idx={v:i for i,v in enumerate(keys)}
    rows=[]; histlist=[]
    for key in keys:
        i,h=divmod(key,count); k=(0,i); hist=raw_history(i,h,mem)
        dest=[]
        for j in nb(k):
            if j in hist:continue
            h1=enc(j,k)+8*(h%(count//8))
            dest.append((idx[j[1]*count+h1],j[0]))
        rows.append(dest);histlist.append(hist)
    return keys,idx,rows,histlist

def packed(vals,size=PACK):
    return [vals[k:k+size] for k in range(0,len(vals),size)]

def dedup(signatures):
    seen={};ids=[];rows=[]
    for signature in signatures:
        sig=tuple(signature)
        if sig not in seen:
            seen[sig]=len(rows);rows.append(sig)
        ids.append(seen[sig])
    return ids,rows

def form_tables(d):
    guard();mem=d["memory"];mod=8**mem
    pr,states,ids,homrows=prep(d)
    keys,lookup,edges,hists=raw_graph(mem);K=len(keys)
    nr=len(d["lower"])-1
    # The pin cannot be reached by fewer than |t| axial steps.
    T=max(d["saveDepth"]+pr.cut+1,2*nr+1)
    W=2*T+1
    uTable=[[d["uniform"][kind][up][j] for j in range(len(states))]
            for kind in range(2) for up in range(2)]
    uMap=[];u0=[];u1=[];hop=[];target=[]
    for j,key0 in enumerate(keys):
        lab=key0//mod;k=(0,lab);idx=ids[normalize(k,hists[j])]
        uMap.append(idx);u0.append(uTable[0][idx]);u1.append(uTable[2][idx])
        hop.append(pr.quote(k,hists[j]));target.append(int(lab==HUB))
    # Each physical pin price is checked by lookup of a finite deletion set.
    local=[]
    for t in range(-T,T+1):
        charges=[]
        for j,raw in enumerate(keys):
            k=(0,raw//mod)
            charges.append(hop[j] if abs(t)>pr.cut else pr.quote(k,hists[j],(-t,HUB)))
        local.append(charges)
    nbase=[int(k==0)*S+sum(u0[v] for v,dt in dest) for k,dest in zip(target,edges)]
    pbase=[int(k==1)*S+sum(u1[v] for v,dt in dest) for k,dest in zip(target,edges)]
    init=lambda:[array("Q",[0])*K for _ in range(W)]
    sn=init();sp=init()
    for j,raw in enumerate(keys):
        if raw//mod==HUB: sn[T][j]=u0[j];sp[T][j]=u1[j]
    for _ in range(d["saveDepth"]):
        an=init();ap=init()
        for a,t in enumerate(range(-T,T+1)):
            for j,dest in enumerate(edges):
                if t==0 and target[j]:
                    an[a][j]=u0[j];ap[a][j]=u1[j];continue
                p=local[a][j];delta=hop[j]-p
                snext=pnext=0
                for v,dt in dest:
                    q=a+dt
                    if 0<=q<W: snext+=sn[q][v];pnext+=sp[q][v]
                an[a][j]=(delta*nbase[j]+p*snext)//P
                ap[a][j]=(delta*pbase[j]+p*pnext)//P
        sn,sp=an,ap
    start=lookup[0]
    # Use exactly these lower savings in the mass test (not a floating estimate).
    best=[[sn[T+t][start],sp[T+t][start]] for t in range(2*nr+1)]
    h=expand(d["lower"],lambda n:F(n,S));r={t:F(d["rung"][abs(t)],S) for t in range(-nr,nr+1)}
    wh=incoming(h,r,2*nr)
    H,B=(F(n,S) for n in d["caps"])
    for kind,v in enumerate((H,B)):
        loss=sum(g*F(best[abs(t)][kind],S) for (t,i),g in wh.items())
        assert F(uTable[2*kind+1][uMap[start]],S)*(1+H*(H+4*B)) <= v+loss
    saveMap,saveRows=dedup(tuple(sn[t][j] for t in range(W))+tuple(sp[t][j] for t in range(W)) for j in range(K))
    # A forward lower flow. Each move rounds down. The source persists every round.
    # Recompute it in the whole compact window until the supplied lower profile fits.
    A=2*nr+1
    wh=incoming(h,r,nr)
    emit=[[0]*K for _ in range(A)]
    for t in range(-nr,nr+1):
        for i in range(4): emit[t+nr][lookup[i*mod]]=int(FLOW*wh[t,i])
    lo=[row[:] for row in emit]
    for _ in range(80):
        out=[row[:] for row in emit]
        for a,t in enumerate(range(-nr,nr+1)):
            for j,flo in enumerate(lo[a]):
                if not flo or (t==0 and target[j]):continue
                paid=flo*local[t+T][j]//P
                for v,dt in edges[j]:
                    at=a+dt
                    if 0<=at<A and not (at==nr and target[v]):
                        out[at][v]+=paid
        if out==lo: break
        lo=out
    lowTotals={}
    for a,t in enumerate(range(-nr,nr+1)):
        vals=[0]*5
        for j,raw in enumerate(keys): vals[raw//mod]+=lo[a][j]*local[t+T][j]
        for i in range(5):lowTotals[t,i]=F(vals[i],FLOW*P)
    assert all(v<=lowTotals[k] for k,v in h.items()) and all(v<=lowTotals[t,HUB] for t,v in r.items())
    # Reconstruct each incoming edge from the new suffix, independently of the
    # forward flow. Check a one-step subsolution, so a fixed iteration count is
    # never a premise of the exported inequalities.
    predecessor_count = 0
    for j, key0 in enumerate(keys):
        label, history = divmod(key0, mod)
        parents = []
        if history:
            previous = hists[j][0]
            here = (-previous[0], label)
            for digit in range(8):
                old = history//8 + digit*(mod//8)
                code = previous[1]*mod + old
                v = lookup.get(code)
                if v is not None and here not in hists[v]:
                    assert (j,-previous[0]) in edges[v]
                    parents.append((v,previous[0]))
        predecessor_count += len(parents)
        for a,t in enumerate(range(-nr,nr+1)):
            if t==0 and target[j]:
                assert lo[a][j]==0
                continue
            total = emit[a][j]*P
            for v,offset in parents:
                prev = t+offset
                if -nr<=prev<=nr and not (prev==0 and target[v]):
                    total += local[prev+T][v]*lo[prev+nr][v]
            assert lo[a][j]*P <= total
        for a,t in enumerate(range(-T,T+1)):
            if t==0 and target[j]:
                assert sn[a][j]<=u0[j] and sp[a][j]<=u1[j]
                continue
            charge = local[a][j]
            assert charge <= hop[j]
            succ = [(a+dt,v) for v,dt in edges[j] if 0<=a+dt<W]
            for saved,base in ((sn,nbase),(sp,pbase)):
                rhs = (hop[j]-charge)*base[j] + charge*sum(saved[b][v] for b,v in succ)
                assert saved[a][j]*P <= rhs
    assert predecessor_count == sum(map(len,edges))
    print("raw predecessor and stopped-row inequalities passed;",K,"states,",
          predecessor_count,"directed edges,",W,"saving sections,",A,"flow sections",flush=True)
    flowMap,flowRows=dedup(tuple(lo[t][j] for t in range(A)) for j in range(K))
    return dict(keys=keys,uMap=uMap,uTable=uTable,T=T,saveMap=saveMap,saveRows=saveRows,
                flowMap=flowMap,flowRows=flowRows),pr

def price_data(obj):
    keys=sorted(obj.cert)
    vals=[];alphas=[];sub=[]
    width=5*(2*obj.cut+1)
    for raw in keys:
        quote,al=obj.cert[raw]
        typ=HUB if raw>>width else 0
        B=tuple((a//5-obj.cut,a%5) for a in range(width) if raw&(1<<a))
        mask=obj.mask((0,typ),B)
        vals.append(quote);alphas.append(al)
        sub.append(subset_choice(typ,mask) if obj.wheel else mask)
    return [obj.cut,obj.greens,packed(keys),packed(vals),packed(sub),alphas,len(keys)]

def literal(x):
    if isinstance(x,(list,tuple)):return "#["+ ",".join(map(literal,x))+"]"
    return str(x)

def write(file,d,power):
    b=F(*d["beta"])
    misc,child=form_tables(d)
    k=len(misc["keys"]);rad=len(d["lower"])-1;T=misc["T"]
    # Fill every root prefix price sampled by the upper root test before export.
    root_weights(d)
    rt=cached_pricing(b,False,d["rootGreens"],d["gramRounds"],d["gramCut"])
    cp, rp=price_data(child),price_data(rt)
    z=d["z"];far=d["zFar"];H,B=d["caps"]
    core=[*d["beta"],0,1,d["lower"],d["rung"],[H,0,B],[0,far,far],[[0,0,0] for v in z],z]
    common=[d["depth"],d["inverseRoots"],cavity_prices(b,d["inverseRoots"]),d["messages"],d["messageFar"]]
    extras=[d["memory"],d["rootGramMemory"],k,packed(misc["keys"]),packed(misc["uMap"]),misc["uTable"],
            T,packed(misc["saveMap"]),misc["saveRows"],packed(misc["flowMap"]),misc["flowRows"]]
    args=lambda params:",\n ".join(map(literal,params))
    base="WindowWitnessData"
    text=["import Window","namespace WindowCertificate","open PlanarProfile",
          "set_option Elab.async false","set_option maxHeartbeats 0","set_option maxRecDepth 65536",
          "def a : Data := ⟨"+args(core)+"⟩","def root : SourceFirst.Witness := ⟨a,"+args(common)+"⟩",
          "def cg : Gram.Data := ⟨"+args(cp)+"⟩","def rg : Gram.Data := ⟨"+args(rp)+"⟩",
          "def w : Window.Data := ⟨root,cg,rg,"+args(extras)+"⟩","end WindowCertificate",""]
    (file.parent/(base+".lean")).write_text("\n".join(text))
    tests=[("shape","Window.shape w"),("rootScalar","SourceFirst.priceCheck root"),("finiteSquare",f"edgeCheck a {power}"),
           ("mass","Window.massTest w"),("farRoot","Window.rootFar w")]
    for label,gdata,wheelflag,var in [("child",cp,"true","cg"),("normal",rp,"false","rg")]:
        inverse_tables=gdata[1]
        for ix,g in enumerate(inverse_tables):
            for t in range(len(g[0])):
                tests.append((f"{label}Green{ix}_{t}",f"Gram.greenRow {var} (q a.betaN a.betaD/4) {wheelflag} {ix} {t}"))
        for j in range(0,gdata[-1],8):
            tests.append((f"{label}Price{j}",f"Window.slice {gdata[-1]} {j} 8 (Gram.priceTest {var} (q a.betaN a.betaD) {wheelflag})"))
    for j in range(0,k,12):
        tests.append((f"state{j}",f"Window.slice {k} {j} 12 (Window.row w)"))
    for t in range(-rad,rad+1):
        for i in range(5):
            tests.append((f"terminal{t+rad}_{i}",f"Window.terminal w ({t} : Int) {i}"))
    for t in range(len(d["messages"])):
        tests.append((f"msg{t}",f"SourceFirst.messageRow root {t}"))
    for t in range(len(z)):
        for i in range(3):tests.append((f"root{t}_{i}",f"Window.rootNear w {t} {i}"))
    # Independent parts can be checked in separate single-threaded invocations.
    names=[]
    for j in range(0,len(tests),36):
        part="WindowWitnessPart"+str(j//36)
        lines=["import "+base,"namespace WindowCertificate","open PlanarEdge PlanarProfile",
               "set_option Elab.async false","set_option maxHeartbeats 0","set_option maxRecDepth 65536"]
        for name,term in tests[j:j+36]:
            lines.extend([f"theorem {name} : {term} = true := by decide +kernel",f"#print axioms {name}"])
        (file.parent/(part+".lean")).write_text("\n".join(lines+["end WindowCertificate",""]))
        names.append(part)
    file.write_text("\n".join(["import "+name for name in names]+[""]))
    print("witness",k,"raw states",len(misc["saveRows"]),"saving profiles",len(misc["flowRows"]),"flow profiles",
          cp[-1],rp[-1],"price shapes",len(tests),"closed tests",len(names),"parts",flush=True)

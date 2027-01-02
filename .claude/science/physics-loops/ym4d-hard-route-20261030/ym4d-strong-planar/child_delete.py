"""Finite-memory source deletion in the child front. One process under numeric-lock."""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
import json
from math import ceil, floor
from pathlib import Path
from local_certificate import leaf_defect, finite_loss, guard, susceptibility, through_cap
from mass_certificate import SCALE as S, PRICE_SCALE as P, all_sites, expand, reduced, shrink
from source_first import K_SCALE, green_caps, key, root_weights, root_step, message_table

HUB=4

@lru_cache(maxsize=8192)
def nb(k):
    t,i=k
    cross=range(4) if i==HUB else ((i-1)%4,(i+1)%4,HUB)
    return ((t-1,i),(t+1,i))+tuple((t,j) for j in cross)

def symrow(row,i):
    return row[3 if i==HUB else min(i,4-i)]

def upper_green(x,src):
    period=12
    sites=[(t,i) for t in range(period) for i in range(5)]
    nbs={k:[(t%period,i) for t,i in nb(k)] for k in sites}
    vals=dict.fromkeys(sites,10*S)
    for step in range(110):
        vals={k:S*int(k==(0,src))+ceil(x*sum(vals[j] for j in nbs[k])) for k in vals}
    rows=[[vals[t,i] for i in (0,1,2,HUB)] for t in range(period//2+1)]
    if src==HUB:
        for row in rows:
            row[0]=row[1]=row[2]=max(row[:3])
    return rows

def check_green(x,src,rows):
    period=2*(len(rows)-1)
    assert period>=6 and all(len(row)==4 for row in rows)
    def at(k):
        t,i=k
        n=t%period
        return symrow(rows[min(n,period-n)],i)
    for t in range(len(rows)):
        for i in range(5):
            k=(t,i)
            assert S*int(k==(0,src))+x*sum(at(j) for j in nb(k)) <= at(k)
    return F(at((0,src)),S)

@lru_cache(maxsize=4)
def first_returns(src,order):
    j=(0,src)
    nbs=nb(j)
    counts=[[0]*(order+1) for _ in range(1<<len(nbs))]
    # Label the first and last neighbour. The centre is forbidden between them.
    for first,neighbour in enumerate(nbs):
        frontier={neighbour:1}
        for n in range(2,order+1):
            for last,target in enumerate(nbs):
                counts[(1<<first)|(1<<last)][n]+=frontier.get(target,0)
            new=defaultdict(int)
            for k,count in frontier.items():
                for u in nb(k):
                    if u!=j:
                        new[u]+=count
            frontier=new
    # Subset zeta transform: both ends of a contributing path lie in the mask.
    for bit in range(len(nbs)):
        for mask in range(len(counts)):
            if mask & (1<<bit):
                prev=counts[mask^(1<<bit)]
                counts[mask]=[a+b for a,b in zip(counts[mask],prev)]
    return counts

@lru_cache(maxsize=128)
def independent(src,mask):
    nbs=nb((0,src))
    allowed=[k for n,k in enumerate(nbs) if mask&(1<<n)]
    for m in range(min(4,len(allowed)),0,-1):
        if any(all(a not in nb(b) for a,b in combinations(group,2))
               for group in combinations(allowed,m)):
            return m
    return 0

def price_table(b,greens,order):
    x=b/4
    D=leaf_defect(b)
    Ds=b*b*(b+F(3,4))**2/96
    A=[susceptibility(n,D) for n in range(5)]
    C=[F(0)]
    for m in range(1,5):
        n=m-1
        err=b*b*n*D/(4*(1-n*D))
        assert D+err<=F(1,16) and susceptibility(1,D,err)<=F(100,99)
        C.append(through_cap(b,m,A[n]*susceptibility(1,Ds,err)))
    assert 4*D<=F(1,16)
    result=[]
    for a,src in enumerate((0,HUB)):
        G=check_green(x,src,greens[a])
        ct=first_returns(src,order)
        out=[]
        for mask,cnt in enumerate(ct):
            lost=sum((u-v)*x**n for n,(u,v) in enumerate(zip(ct[-1],cnt)))
            f=1-1/G-lost
            m=independent(src,mask)
            assert f>=m*x*x and f<1
            val=x if mask==0 else x*A[m]/(1-max(A[m],C[m])*(f-m*x*x))
            assert val>0
            # A sparser free graph could leave any subset of the visible mask.
            rounded=ceil(P*val)
            out.append(max([rounded]+[out[mask^(1<<q)] for q in range(mask.bit_length())
                                       if mask&(1<<q)]))
        result.append(out)
    return result

def normalize(k,hist):
    t,i=k
    # Hist entries are newest first, expressed in this site's coordinates.
    rel=tuple((s-t,j) for s,j in hist)
    return canon(i,rel)

@lru_cache(maxsize=4096)
def canon(i,rel):
    # Rotation sends the first available normal label to zero.
    chosen=next((v for _,v in ((0,i),)+rel if v!=HUB),0)
    def label(j,sign):
        return HUB if j==HUB else (sign*(j-chosen))%4
    return min((label(i,a),tuple((b*t,label(j,a)) for t,j in rel))
               for a in (1,-1) for b in (1,-1))

def scalar(k,blocked,prices,pin=None):
    if hasattr(prices,"quote"):
        return prices.quote(k,blocked,pin)
    if pin is not None:
        blocked=blocked+(pin,)
    t,i=k
    # Use the actual labelling for a hub. At a normal, order is axial -,+,
    # azimuthal -,+,hub, and rotating all directions changes none of these.
    mask=sum(1<<a for a,j in enumerate(nb(k)) if j not in blocked)
    return prices[int(i==HUB)][mask]

def model(prices,memory):
    states=[normalize((0,0),()),normalize((0,HUB),())]
    ids={st:i for i,st in enumerate(states)}
    rows=[]
    for i,hist in states:
        k=(0,i)
        dest=[]
        for j in nb(k):
            if j in hist:
                continue
            state=normalize(j,((k,)+hist)[:memory])
            if state not in ids:
                ids[state]=len(states)
                states.append(state)
            dest.append(ids[state])
        rows.append((scalar(k,hist,prices),dest,i==HUB))
    return states,ids,rows

def uniform_tables(rows):
    tables=[]
    for kind in (False,True):
        low=[0]*len(rows)
        hi=[4*S]*len(rows)
        for _ in range(210):
            low=[p*(S*int(hub==kind)+sum(low[j] for j in dest))//P for p,dest,hub in rows]
            hi=[(p*(S*int(hub==kind)+sum(hi[j] for j in dest))+P-1)//P for p,dest,hub in rows]
        tables.append((low,hi))
    return tables

def check_uniform(rows,tables):
    for kind,(lo,hi) in enumerate(tables):
        for n,(p,dest,hub) in enumerate(rows):
            terminal=S*int(kind==hub)
            assert 0<=lo[n]<=hi[n]
            assert lo[n]*P <= p*(terminal+sum(lo[j] for j in dest))
            assert hi[n]*P >= p*(terminal+sum(hi[j] for j in dest))
    # The row sums away from a first source are strictly contracting.
    assert max(p*len(dest) for p,dest,hub in rows)<P

def canonical_step(k,hist):
    t,i=k
    rel=tuple((s-t,j) for s,j in hist)
    pivot=next((v for _,v in ((0,i),)+rel if v!=HUB),0)
    def rot(j,a):
        return HUB if j==HUB else a*(j-pivot)%4
    options=[((rot(i,a),tuple((b*s,rot(v,a)) for s,v in rel)),b)
             for a in (1,-1) for b in (1,-1)]
    # Either isometry at a symmetric state gives the same hitting mass.
    return min(options,key=lambda q:q[0])


def finite_savings(tmax,depth,prices,memory,states,ids,rows,tables):
    from array import array
    pad=max(tmax,depth+getattr(prices,"cut",1)+1)
    width=2*pad+1
    places=len(states)
    jump=[]
    for i,hist in states:
        k=(0,i); nexthist=((k,)+hist)[:memory]
        out=[]
        for j in nb(k):
            if j in hist:
                continue
            new,sign=canonical_step(j,nexthist)
            out.append((ids[new],j[0],sign))
        jump.append(out)
    loN,loP=tables[0][0],tables[1][0]
    baseN=[S*int(not hub)+sum(loN[j] for j in dest) for _,dest,hub in rows]
    baseP=[S*int(hub)+sum(loP[j] for j in dest) for _,dest,hub in rows]
    # Precompute physical prices and destination slots; no state is expanded twice per layer.
    own=[row[0] for row in rows]
    charges=[]; edges=[]
    for ix,r in enumerate(range(-pad,pad+1)):
        for j,(i,hist) in enumerate(states):
            charges.append(scalar((0,i),hist,prices,(r,HUB)))
            edges.append([v+places*(pad+sgn*(r-ax)) for v,ax,sgn in jump[j] if abs(r-ax)<=pad])
    size=places*width
    a=array("Q",[0])*size; b=array("Q",[0])*size
    for j,(i,hist) in enumerate(states):
        if i==HUB:
            a[pad*places+j]=loN[j];b[pad*places+j]=loP[j]
    for _ in range(depth):
        c=array("Q",[0])*size; d=array("Q",[0])*size
        for ij,other in enumerate(edges):
            j=ij%places
            if ij//places==pad and states[j][0]==HUB:
                c[ij]=loN[j];d[ij]=loP[j];continue
            v=charges[ij];diff=own[j]-v
            aa=bb=0
            for z in other:
                aa+=a[z];bb+=b[z]
            c[ij]=(diff*baseN[j]+v*aa)//P
            d[ij]=(diff*baseP[j]+v*bb)//P
        a,b=c,d
    return [(a[(pad-t)*places],b[(pad-t)*places]) for t in range(tmax+1)]


def savings(tmax,depth,prices,memory,states,ids,rows,tables):
    if hasattr(prices,"quote"):
        return finite_savings(tmax,depth,prices,memory,states,ids,rows,tables)
    pin=(0,HUB)
    @lru_cache(maxsize=None)
    def solve(n,k,hist):
        idx=ids[normalize(k,hist)]
        if k==pin:
            return tables[0][0][idx],tables[1][0][idx]
        if n==0:
            return 0,0
        full,dest_all,_=rows[idx]
        price=scalar(k,hist,prices,pin)
        inc=[0,0]
        for j in nb(k):
            if j in hist:
                continue
            next_hist=((k,)+hist)[:memory]
            if j==pin:
                nxt=ids[normalize(j,next_hist)]
                for typ in (0,1):
                    inc[typ]+=tables[typ][0][nxt]
            else:
                sv=solve(n-1,j,next_hist)
                inc[0]+=sv[0]
                inc[1]+=sv[1]
        answer=[]
        for typ in (0,1):
            terms=S*int((k[1]==HUB)==typ)+sum(tables[typ][0][j] for j in dest_all)
            answer.append(((full-price)*terms+price*inc[typ])//P)
        return tuple(answer)
    return [solve(depth,(t,0),()) for t in range(tmax+1)]

def local_kernel(rad,length,prices,memory):
    # Lower comparison weights inside the window, truncated in row-path length.
    kern={}
    # The variational price takes the orbit of the whole deletion set. The
    # centred window and the rung pin preserve circle rotations and axial
    # reflection. Compute one column per orbit, then rotate its terminals.
    symmetric=hasattr(prices,"quote")
    starts=[(t,0) for t in range(rad+1)] if symmetric else all_sites(rad)
    for start in starts:
        frontier={(start,()):K_SCALE}
        total=defaultdict(int)
        for _ in range(length):
            new=defaultdict(int)
            for (k,hist),w in frontier.items():
                blocked=hist+((0,HUB),)
                cost=w*scalar(k,hist,prices,(0,HUB))//P
                total[k]+=cost
                newhist=((k,)+hist)[:memory]
                for j in nb(k):
                    if j not in blocked and abs(j[0])<=rad:
                        new[j,newhist]+=cost
            frontier=new
        kern[start]=dict(total)
    if symmetric:
        for t,i in all_sites(rad):
            if (t,i) in kern:
                continue
            sign=-1 if t<0 else 1
            column=kern[abs(t),0]
            kern[t,i]={(sign*s,HUB if j==HUB else (j+i)%4):val for (s,j),val in column.items()}
    return kern

def incoming(h,rung,rad):
    v={k:val+rung.get(k[0],0) for k,val in h.items()}
    return {k:int(k==(0,0))+sum(val*v.get((k[0]-t,(k[1]-i)%4),0)
                                 for (t,i),val in h.items()) for k in all_sites(rad)}

def small_map(h,rung,kern,rad):
    w=incoming(h,rung,rad)
    ans=defaultdict(int)
    for k,vals in kern.items():
        for j,val in vals.items():
            ans[j]+=w[k]*val
    return ({k:ans[k]/K_SCALE for k in h},{t:ans[t,HUB]/K_SCALE for t in rung})

def get_low(kern,rad):
    h=dict.fromkeys(all_sites(rad),0.)
    b=dict.fromkeys(range(-rad,rad+1),0.)
    for _ in range(65):
        u,v=small_map(h,b,kern,rad)
        h={k:max(0,floor(val*S-.01))/S for k,val in u.items()}
        b={t:max(0,floor(val*S-.01))/S for t,val in v.items()}
    return shrink(h,rad,lambda v:round(v*S)),[round(b[t]*S) for t in range(rad+1)]

def prep(data):
    b=F(*data["beta"])
    if "gramGreens" in data:
        from gram import cached_pricing
        prices=cached_pricing(b,True,data["gramGreens"],data["gramRounds"],data["gramCut"])
    else:
        prices=price_table(b,data["greens"],data["returnOrder"])
    states,ids,rows=model(prices,data["memory"])
    return prices,states,ids,rows

def aggregate(data,parts,check=True):
    p,states,ids,rows=parts
    n=len(data["lower"])-1
    tab=data["uniform"]
    check_uniform(rows,tab)
    H0,B0=(F(t[1][0],S) for t in tab)
    h=expand(data["lower"],lambda n:F(n,S))
    br={t:F(data["rung"][abs(t)],S) for t in range(-n,n+1)}
    assert br[0]==0
    if check:
        kern=local_kernel(n,data["lowerDepth"],p,data["memory"])
        hm,bm=small_map(h,br,kern,n)
        assert all(0<=h[k]<=hm[k] for k in h) and all(0<=br[t]<=bm[t] for t in br)
    w=incoming(h,br,2*n)
    loss=savings(2*n,data["saveDepth"],p,data["memory"],states,ids,rows,tab)
    dH,dB=(sum(F(loss[abs(t)][i],S)*val for (t,j),val in w.items()) for i in (0,1))
    return H0,B0,dH,dB,h,br

def make_child(b,rad,mem,dep,save,order,gram=False,cut=4):
    data=dict(beta=[b.numerator,b.denominator],memory=mem,lowerDepth=dep,
              saveDepth=save,returnOrder=order,greens=[upper_green(b/4,src) for src in (0,HUB)])
    if gram:
        from gram import make_greens
        data["gramGreens"]=make_greens(b,True)
        data["gramRounds"]=6
        data["gramCut"]=cut
    parts=prep(data)
    prices,states,ids,rows=parts
    data["uniform"]=uniform_tables(rows)
    kernel=local_kernel(rad,dep,prices,mem)
    data["lower"],data["rung"]=get_low(kernel,rad)
    H0,B0,dH,dB,h,br=aggregate(data,parts,False)
    H=B=0.
    for _ in range(100):
        W=1+H*(H+4*B)
        H,B=float(H0)*W-float(dH)+1e-9,float(B0)*W-float(dB)+1e-9
    data["caps"]=[ceil(S*H),ceil(S*B)]
    return data

def check_child(data,check=True):
    H0,B0,dH,dB,h,b=aggregate(data,prep(data),check)
    H,B=(F(v,S) for v in data["caps"])
    W=1+H*(H+4*B)
    assert 0<=sum(h.values())<=H and 0<=sum(b.values())<=B
    assert H>=H0*W-dH and B>=B0*W-dB
    return [H,F(0),B],{k:v+b[k[0]] for k,v in h.items()}

def with_root(data,r,depth):
    # Fill the same source-first root certificate as for a checkerboard child.
    caps,low=check_child(data,False)
    data["inverseRoots"]=green_caps(F(*data["beta"]))
    if "rootGramMemory" in data and "rootGreens" not in data:
        from gram import make_greens
        data["rootGreens"]=make_greens(F(*data["beta"]),False)
    data["depth"]=depth
    data["z"]=[[0,0,0] for _ in range(r+1)]
    far_mass,near=root_weights(data)
    mass=caps[0]+caps[1]+4*caps[2]
    assert 2*mass*far_mass<1
    far=F(ceil(S*far_mass/(1-2*mass*far_mass))+5,S)
    data["zFar"]=int(far*S)
    nf={k:({j:float(v) for j,v in row.items()},float(tail)) for k,(row,tail) in near.items()}
    cf=list(map(float,caps)); lf={k:float(v) for k,v in low.items()}
    z=dict.fromkeys(near,float(far));z[0,0]=0.
    for _ in range(50):
        out=root_step(z,float(far),cf,lf,nf)
        z={k:min(float(far),v+1e-9) if k!=(0,0) else 0. for k,v in out.items()}
    data["z"]=[[min(int(far*S),ceil(z[t,i]*S)) for i in range(3)] for t in range(r+1)]
    data["messages"],data["messageFar"]=message_table(data,caps,low)
    return data

def verify(data,power):
    caps,lo=check_child(data)
    far_mass,near=root_weights(data)
    far=data["zFar"]
    messages,mfar=message_table(data,caps,lo)
    assert messages==data["messages"] and mfar==data["messageFar"]
    assert far_mass*mfar<=far
    assert all(0<=n<=far for row in data["z"] for n in row) and data["z"][0][0]==0
    for k,(vals,tail) in near.items():
        assert sum(w*messages[j[0]][j[1]] for j,w in vals.items())+tail*mfar<=data["z"][k[0]][k[1]]
    H,_,B=caps
    u=F(data["z"][0][1],S);a=F(data["z"][1][0],S)
    assert H<1 and 0<u<=2*a<=3*u
    q=(2*u*(1+H)+8*a*B)/(1-H)
    b=F(*data["beta"])
    eps=finite_loss(b,power)
    guard()
    return q,eps


def subset_choice(src,mask):
    nbs=nb((0,src))
    allowed=[i for i,k in enumerate(nbs) if mask&(1<<i)]
    for size in range(min(4,len(allowed)),0,-1):
        for group in combinations(allowed,size):
            if all(nbs[i] not in nb(nbs[j]) for i,j in combinations(group,2)):
                return sum(1<<i for i in group)
    return 0

def raw_history(i,code,memory):
    k=(0,i)
    seen=[k]
    for _ in range(memory):
        if not code:
            return tuple(seen[1:])
        digit=code%8
        if digit==0:
            return None
        j=(k[0]-1,k[1]) if digit==1 else (k[0]+1,k[1]) if digit==2 else (k[0],digit-3)
        if j in seen or j not in nb(k):
            return None
        seen.append(j)
        k=j
        code//=8
    return None if code else tuple(seen[1:])

def write_lean(file,data,power):
    from mass_certificate import array_literal
    from source_first import cavity_prices
    b=F(*data["beta"])
    z=data["z"]; far=data["zFar"]
    n=len(data["lower"])-1
    p,states,ids,rows=prep(data)
    mem=data["memory"]
    raw=[[0]*(5*8**mem) for _ in range(4)]
    for i in range(5):
        for code in range(8**mem):
            hist=raw_history(i,code,mem)
            if hist is None:
                continue
            idx=ids[normalize((0,i),hist)]
            for target in range(2):
                for upper in range(2):
                    raw[2*target+upper][i*8**mem+code]=data["uniform"][target][upper][idx]
    savings_table=savings(2*n,data["saveDepth"],p,mem,states,ids,rows,data["uniform"])
    subsets=[[subset_choice(src,mask) for mask in range(1<<len(nb((0,src))))] for src in (0,HUB)]
    H,B=data["caps"]
    core=[*data["beta"],0,1,data["lower"],data["rung"],[H,0,B],
          [0,far,far],[[0,0,0] for _ in z],z]
    common=[data["depth"],data["inverseRoots"],cavity_prices(b,data["inverseRoots"]),
            data["messages"],data["messageFar"]]
    extra=[mem,data["returnOrder"],data["lowerDepth"],data["saveDepth"],
           data["greens"],p,subsets,raw,[v[0] for v in savings_table],[v[1] for v in savings_table]]
    lines=["import Wheel","namespace WheelWitness","open PlanarProfile","set_option Elab.async false",
           "set_option maxHeartbeats 0","set_option maxRecDepth 32768",
           "def a : Data := ⟨"+",\n  ".join(map(array_literal,core))+"⟩",
           "def main : SourceFirst.Witness := ⟨a,"+",\n  ".join(map(array_literal,common))+"⟩",
           "def wheel : Wheel.Witness := ⟨main,"+",\n  ".join(map(array_literal,extra))+"⟩"]
    tests=[("shape","Wheel.shape wheel"),("rootPrices","SourceFirst.priceCheck main")]
    for j,src in enumerate((0,HUB)):
        tests += [(f"green{j}_{t}",f"Wheel.greenRow wheel {src} {t}") for t in range(len(data["greens"][j]))]
        tests += [(f"price{j}_{mask}",f"Wheel.scalarTest wheel {src} {mask}") for mask in range(len(p[j]))]
    for i in range(5):
        for base in range(0,8**mem,8):
            tests.append((f"uni{i}_{base}",f"((List.range 8).all fun k => Wheel.uniformTest wheel {i} ({base}+k))"))
    tests += [(f"low{t}_{i}",f"Wheel.lowSite wheel {t} {i}") for t in range(n+1) for i in (0,1,2,HUB)]
    tests += [(f"gain{t}_{target}",f"Wheel.saveTest wheel {t} {target}")
              for t in range(2*n+1) for target in range(2)]
    tests.append(("masses","Wheel.massTest wheel"))
    tests += [(f"message{t}",f"SourceFirst.messageRow main {t}") for t in range(len(data["messages"]))]
    tests.append(("farResponse","SourceFirst.fullRow main"))
    tests += [(f"root{t}_{i}",f"SourceFirst.nearSite main {t} {i}") for t in range(len(z)) for i in range(3)]
    tests.append(("edge",f"edgeCheck a {power}"))
    for name,condition in tests:
        lines += [f"theorem {name} : {condition} = true := by decide +kernel", f"#print axioms {name}"]
    file.write_text("\n".join(lines+["end WheelWitness",""]))

def main():
    p=argparse.ArgumentParser()
    p.add_argument("file",type=Path);p.add_argument("--generate",type=F)
    p.add_argument("--rad",type=int,default=2);p.add_argument("--memory",type=int,default=2)
    p.add_argument("--lower",type=int,default=5);p.add_argument("--savings",type=int,default=6)
    p.add_argument("--return-order",type=int,default=6)
    p.add_argument("--root-radius",type=int,default=4);p.add_argument("--root-depth",type=int,default=7)
    p.add_argument("--power",type=int,default=48)
    p.add_argument("--gram", action="store_true", help="use finite-deletion Green bounds")
    p.add_argument("--cut", type=int, default=5)
    p.add_argument("--root-memory", type=int, default=4)
    p.add_argument("--lean",type=Path)
    p.add_argument("--check-rows",action="store_true",
                   help="reconstruct raw predecessor flows and stopped savings")
    a=p.parse_args();guard()
    if a.generate is not None:
        data=make_child(a.generate,a.rad,a.memory,a.lower,a.savings,a.return_order,a.gram,a.cut)
        if a.gram:
            data["rootGramMemory"]=a.root_memory
        with_root(data,a.root_radius,a.root_depth)
    else:
        data=json.loads(a.file.read_text())
    q,eps=verify(data,a.power)
    if a.generate is not None:
        a.file.write_text(json.dumps(data,indent=2)+"\n")
    if a.generate is None and q+eps >= 1:
        raise ArithmeticError("finite-square criterion failed")
    if a.lean is not None:
        assert q+eps<1
        if "gramGreens" in data:
            from witness_data import write
            write(a.lean,data,a.power)
        else:
            write_lean(a.lean,data,a.power)
    elif a.check_rows:
        if "gramGreens" not in data:
            raise ValueError("the raw flow checker requires finite deletion bounds")
        from witness_data import form_tables
        form_tables(data)
    print("wheel",float(q),"q",q,"physical allowance",eps,"margin",1-q-eps,"strict",q+eps<1,"caps",data["caps"],
          "states",len(data["uniform"][0][0]),flush=True)

if __name__=="__main__": main()


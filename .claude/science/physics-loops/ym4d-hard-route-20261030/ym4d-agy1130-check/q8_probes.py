"""Emit kernel-checkable Q8 witnesses from the pinned proposal routine.

Usage: python3 -I -B q8_probes.py SCRATCH. Geometry, dual inequalities,
child returns and exterior event payments are tested separately in Lean.
"""
from fractions import Fraction
from pathlib import Path
import inspect
import json
import sys

here = Path(__file__).resolve().parent
lane = here.parent
scratch = Path(sys.argv[1])
source = lane/"agy-attack/verify_front1_and_front2.py"
systems, roots, widths, events = {}, {}, {}, {}
D = 10**18

def scaled(x, scale):
    a = Fraction(x)*scale
    assert a.denominator == 1
    return a.numerator

def collect_dual(links, partners, zs, ws, cost):
    frame = inspect.currentframe().f_back.f_back
    loc = frame.f_locals
    root = frame.f_code.co_name == "get_root"
    depth = loc["r0"] if root else loc["w"]
    pin = loc["pin_c"] if root else loc["pin_rg"]
    key = root,depth,pin,tuple(len(links) if p is None else p for p in partners)
    rec = systems.setdefault(key,{"links":list(links),"solutions":{}})
    index = 0 if cost == loc["term_vec"] else 1 + loc["parent_spokes"].index(loc["s"])
    rec["solutions"][index] = [scaled(x,10**9) for x in zs], [scaled(x,D) for x in ws]

def collect_root(r,pin,links,pairs,vi):
    partners = tuple(vi[pairs[k]] if k in pairs else len(links) for k in links)
    key = True,r,pin,partners
    assert key in systems
    roots[id(vi)] = key

def collect_width(w,values,shields):
    widths[w] = (values,shields)

def collect_event(e,route,val):
    axis,key = route
    events[e] = (axis, roots[key], scaled(val,D))

def replace_once(source_text, original, replacement):
    if source_text.count(original) != 1:
        raise ValueError("Pinned capture anchor changed: " + original)
    return source_text.replace(original, replacement)


def expose(source_text, anchor, capture):
    return replace_once(source_text, anchor, anchor + capture)

src = source.read_text()
src = replace_once(src,"        return v_idx, W_z","        collect_dual(free_vars,p_idx,z_up,W_z,C_vec)\n        return v_idx, W_z")
src = expose(src,"        root_cache[key] = res","\n        collect_root(r0,pin_c,free_vars,p_map,res[0])")
src = expose(src,"        child_W_links[w] = w_used","\n        collect_width(w,res_w,w_used)")
src = expose(src,"                    best = val","\n                    best_route = (ax,id(vi))")
src = expose(src,"        sums_d[e_ev[1]] += best","\n        collect_event(e_ev,best_route,best)")
env = dict(globals(),__name__="untrusted_proposer",__file__=str(source))
exec(compile(src,str(source),"exec"),env)
res = env["verify_q8x8_0p4838_compact"]()
print(len(systems),len(events),sum(len(v['solutions']) for v in systems.values()),flush=True)

def link_id(e):
    x,mu = e
    assert all(0 <= v+4 < 16 for v in x)
    return 4*sum((v+4)*16**(3-j) for j,v in enumerate(x))+mu

def spoke_list(r):
    out = []
    for t in range(8):
        out.extend([((t,r,0,0),2),((t,r,0,0),3),((t,r,-1,0),2),((t,r,0,-1),3)])
    return out+[ ((-1,r,0,0),0), ((7,r,0,0),0)]

# Save proposed data for the standalone generator. All scalar/vector values
# in this intermediate are untrusted until their corresponding checks pass.
keys = sorted(systems)
system_id = {k:i for i,k in enumerate(keys)}
db = {"hull":[[scaled(a,10**9),scaled(b,10**9)] for a,b in res["H"]], "widths":{}, "systems":[], "events":[]}
for w,(values,shields) in widths.items():
    sp = spoke_list(-1)
    db["widths"][w]={"costs":[[scaled(values[a][1],D)]+[scaled(values[a][0].get(b,0),D) for b in sp] for a in sp],
                     "shields":sorted(link_id(e) for e in shields)}
for key in keys:
    root,r,pin,partners=key
    v=systems[key]
    db["systems"].append({"root":root,"row":r,"pin":link_id(pin),"links":list(map(link_id,v["links"])),
                          "partners":partners,"solutions":v["solutions"]})
for e,(ax,key,n) in sorted(events.items()):
    db["events"].append([link_id(e),ax,system_id[key],n])
(scratch/"q8-witness.json").write_text(json.dumps(db,separators=(',',':')))

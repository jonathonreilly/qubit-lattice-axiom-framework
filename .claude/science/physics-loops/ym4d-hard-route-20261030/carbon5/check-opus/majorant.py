"""Corrected Section-2 majorant for the 2L nested rule (Opus check).
Least fixed point by monotone iteration from 0 (floats as a guide), then an exact
Fraction check of a rounded-up table."""
from fractions import Fraction as Fr
def solve(cp, y, iters=200000, exact_check=True):
    An=Ae=P=O=0.0
    for _ in range(iters):
        rn = cp*An; re = y*Ae; kick = max(cp*An, y*Ae)
        An2 = max(1+3*cp*An+y*P+max(y*O, rn*kick), 1+2*cp*An+y*Ae+y*P+max(y*O, rn*kick))
        Ae2 = 1+4*cp*An+y*P+max(y*O, re*kick)
        P2 = 5+4*cp*An+y*Ae+2*y*P
        O2 = 4*cp*An+y*Ae+2*y*O
        if max(An2,Ae2,P2,O2) > 1e9: return None
        if abs(An2-An)+abs(Ae2-Ae)+abs(P2-P)+abs(O2-O) < 1e-13: break
        An,Ae,P,O = An2,Ae2,P2,O2
    rn = cp*An; re = y*Ae
    Un=Ue=Up=Uo=0.0
    for _ in range(iters):
        Ln = cp*Un; Le = y*Ue; uk = max(cp*Un, y*Ue)
        Un2 = max(1+3*cp*Un+y*Up+max(y*Uo, Ln+rn*uk), 1+2*cp*Un+y*Ue+y*Up+max(y*Uo, Ln+rn*uk))
        Ue2 = 1+4*cp*Un+y*Up+max(y*Uo, Le+re*uk)
        Up2 = 1+4*cp*Un+y*Ue+2*y*Up
        Uo2 = 1+4*cp*Un+y*Ue+2*y*Uo
        if max(Un2,Ue2,Up2,Uo2) > 1e9: return None
        if abs(Un2-Un)+abs(Ue2-Ue)+abs(Up2-Up)+abs(Uo2-Uo) < 1e-13: break
        Un,Ue,Up,Uo = Un2,Ue2,Up2,Uo2
    Ln = cp*Un; Le = y*Ue
    Rn=Re=Ro=0.0
    for _ in range(iters):
        R = max(Rn,Re,Ro); rk = max(cp*Rn, y*Re)
        cands_n=[]; cands_e=[]
        for c in (0,1,2):  # number of children present; 2-c missing sides give outer rungs
            cands_n.append(1+3*cp*R+(2-c)*y*Ro+c*(Ln+rn*rk))
            cands_e.append(1+4*cp*R+(2-c)*y*Ro+c*(Le+re*rk))
        Rn2=max(cands_n); Re2=max(cands_e)
        Ro2=1+4*cp*R+y*Re+2*y*Ro
        if max(Rn2,Re2,Ro2)>1e9: return None
        if abs(Rn2-Rn)+abs(Re2-Re)+abs(Ro2-Ro)<1e-13: break
        Rn,Re,Ro=Rn2,Re2,Ro2
    R=max(Rn,Re,Ro)
    return dict(An=An,Ae=Ae,P=P,O=O,rn=rn,re=re,Un=Un,Ue=Ue,Up=Up,Uo=Uo,Rn=Rn,Re=Re,Ro=Ro,cap=3*max(cp,y)*R)

cp = 0.129953077407+0.01656901737; y = 51/400
print("corrected 2L majorant at beta'=51/100:", solve(cp,y))
print("same system, 1L (cp=y) at 51/400:", solve(y,y))
# coarse system exactly as in the note but with x' replaced by c+ where a paired normal is fed

def exact_check(sol, cp, y, delta):
    from math import ceil
    F = lambda v: Fr(ceil(v*(1+delta)*1000), 1000)
    An,Ae,P,O = F(sol['An']),F(sol['Ae']),F(sol['P']),F(sol['O'])
    rn = cp*An; re = y*Ae; kick = max(cp*An, y*Ae)
    ok = []
    ok.append(An >= 1+3*cp*An+y*P+max(y*O, rn*kick))
    ok.append(An >= 1+2*cp*An+y*Ae+y*P+max(y*O, rn*kick))
    ok.append(Ae >= 1+4*cp*An+y*P+max(y*O, re*kick))
    ok.append(P >= 5+4*cp*An+y*Ae+2*y*P)
    ok.append(O >= 4*cp*An+y*Ae+2*y*O)
    Un,Ue,Up,Uo = F(sol['Un']),F(sol['Ue']),F(sol['Up']),F(sol['Uo'])
    Ln = cp*Un; Le = y*Ue; uk = max(cp*Un, y*Ue)
    ok.append(Un >= 1+3*cp*Un+y*Up+max(y*Uo, Ln+rn*uk))
    ok.append(Un >= 1+2*cp*Un+y*Ue+y*Up+max(y*Uo, Ln+rn*uk))
    ok.append(Ue >= 1+4*cp*Un+y*Up+max(y*Uo, Le+re*uk))
    ok.append(Up >= 1+4*cp*Un+y*Ue+2*y*Up)
    ok.append(Uo >= 1+4*cp*Un+y*Ue+2*y*Uo)
    Rn,Re,Ro = F(sol['Rn']),F(sol['Re']),F(sol['Ro'])
    R = max(Rn,Re,Ro); rk = max(cp*Rn, y*Re)
    for c in (0,1,2):
        ok.append(Rn >= 1+3*cp*R+(2-c)*y*Ro+c*(Ln+rn*rk))
        ok.append(Re >= 1+4*cp*R+(2-c)*y*Ro+c*(Le+re*rk))
    ok.append(Ro >= 1+4*cp*R+y*Re+2*y*Ro)
    cap = 3*max(cp,y)*R
    return all(ok), ok, dict(An=An,Ae=Ae,P=P,O=O,Un=Un,Ue=Ue,Up=Up,Uo=Uo,Rn=Rn,Re=Re,Ro=Ro), cap

cpF = Fr(129953077407,10**12)+Fr(1656901737,10**11); yF = Fr(51,400)
sol = solve(float(cpF), float(yF))
for d in (0.005,0.01,0.02,0.05):
    allok, ok, vals, cap = exact_check(sol, cpF, yF, d)
    print("delta",d,"all exact ok:",allok, "cap=%.4f"%float(cap), {k:str(v) for k,v in vals.items()} if allok else ok)

def solve_slack(cp, y, eps, iters=100000):
    v = dict(An=0.,Ae=0.,P=0.,O=0.,Un=0.,Ue=0.,Up=0.,Uo=0.,Rn=0.,Re=0.,Ro=0.)
    for _ in range(iters):
        An,Ae,P,O,Un,Ue,Up,Uo,Rn,Re,Ro = (v[k] for k in ('An','Ae','P','O','Un','Ue','Up','Uo','Rn','Re','Ro'))
        rn=cp*An; re=y*Ae; kick=max(cp*An,y*Ae)
        Ln=cp*Un; Le=y*Ue; uk=max(cp*Un,y*Ue)
        R=max(Rn,Re,Ro); rk=max(cp*Rn,y*Re)
        w = dict(
          An=eps+max(1+3*cp*An+y*P+max(y*O,rn*kick), 1+2*cp*An+y*Ae+y*P+max(y*O,rn*kick)),
          Ae=eps+1+4*cp*An+y*P+max(y*O,re*kick),
          P=eps+5+4*cp*An+y*Ae+2*y*P, O=eps+4*cp*An+y*Ae+2*y*O,
          Un=eps+max(1+3*cp*Un+y*Up+max(y*Uo,Ln+rn*uk), 1+2*cp*Un+y*Ue+y*Up+max(y*Uo,Ln+rn*uk)),
          Ue=eps+1+4*cp*Un+y*Up+max(y*Uo,Le+re*uk),
          Up=eps+1+4*cp*Un+y*Ue+2*y*Up, Uo=eps+1+4*cp*Un+y*Ue+2*y*Uo,
          Rn=eps+max(1+3*cp*R+(2-c)*y*Ro+c*(Ln+rn*rk) for c in (0,1,2)),
          Re=eps+max(1+4*cp*R+(2-c)*y*Ro+c*(Le+re*rk) for c in (0,1,2)),
          Ro=eps+1+4*cp*R+y*Re+2*y*Ro)
        if max(w.values())>1e9: return None
        if sum(abs(w[k]-v[k]) for k in v)<1e-12: v=w; break
        v=w
    return v
for eps in (1e-3, 1e-2, 5e-2):
    s2 = solve_slack(float(cpF), float(yF), eps)
    allok, ok, vals, cap = exact_check(s2, cpF, yF, 1e-6)
    print("slack",eps,"all exact ok:",allok,"cap(exact)=%.4f"%float(cap), {k:float(v) for k,v in vals.items()})

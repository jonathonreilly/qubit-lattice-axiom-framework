# Python mirror of Repair2126.lean pair arithmetic (truncated Nat subtraction), to pre-check the statements.
def qadd(a,b): return (a[0]*b[1]+b[0]*a[1], a[1]*b[1])
def qsub(a,b): return (max(a[0]*b[1]-b[0]*a[1],0), a[1]*b[1])
def qmul(a,b): return (a[0]*b[0], a[1]*b[1])
def qdiv(a,b): return (a[0]*b[1], a[1]*b[0])
def qpow(a,k): return (a[0]**k, a[1]**k)
def qlt(a,b): return a[0]*b[1] < b[0]*a[1]
qn=lambda n:(n,1); one=(1,1)
xw=(87,500); dw=qsub(one,qmul(qn(25),qpow(xw,2)))
Sw=qmul(qn(2),qadd(qadd(qmul(qn(4),qpow(xw,4)),qmul(qn(170),qpow(xw,6))),qadd(qmul(qn(1430),qpow(xw,8)),qdiv(qmul(qn(73630),qpow(xw,10)),dw))))
Zs=qadd(qadd(qmul(qn(48),qpow(xw,6)),qmul(qn(8),qpow(xw,8))),qadd(qmul(qn(2000),qpow(xw,10)),qdiv(qmul(qn(324000),qpow(xw,12)),dw)))
Zu=qadd(qadd(qmul(qn(48),qpow(xw,6)),qmul(qn(16),qpow(xw,8))),qadd(qmul(qn(24000),qpow(xw,10)),qdiv(qmul(qn(648000),qpow(xw,12)),dw)))
Hw=qadd(qmul(qn(4),qadd(qadd(qmul(qn(4),qpow(xw,4)),qmul(qn(170),qpow(xw,6))),qadd(qmul(qn(1430),qpow(xw,8)),qmul(qn(73630),qpow(xw,10))))),qdiv(qmul(qn(648000),qpow(xw,12)),dw))
Dw=qdiv(qmul(Sw,Hw),qsub(one,qmul(qn(2),Sw)))
tau=(169,1600); A1lo=qadd(one,qdiv(tau,qn(2))); A2up=qadd(one,qdiv(qdiv(tau,qn(3)),qsub(one,qdiv(tau,qn(8)))))
r1up=qmul((13,80),qdiv(A2up,A1lo))
zc=qadd(qadd(qmul(qn(3),(43,10000)),(77,10000)),(101,1800))
def expLo(w):
    return qadd(qadd(qadd(one,w),qadd(qdiv(qpow(w,2),qn(2)),qdiv(qpow(w,3),qn(6)))),qadd(qadd(qdiv(qpow(w,4),qn(24)),qdiv(qpow(w,5),qn(120))),qdiv(qpow(w,6),qn(720))))
def nec(bn,bd):
    beta=(bn,bd); ta=qdiv(qmul(beta,beta),qn(4))
    a2lo=qadd(one,qdiv(ta,qn(3))); a1up=qadd(one,qdiv(qdiv(ta,qn(2)),qsub(one,qdiv(ta,qn(6)))))
    tlo=qmul(qdiv(beta,qn(4)),qdiv(a2lo,a1up)); r2lo=qmul(tlo,qdiv(beta,qadd(qn(6),qdiv(qmul(beta,beta),qn(8)))))
    el=qadd(one,(101,1800))
    return qlt((231,1000),qmul(qmul(tlo,el),expLo(qmul(qn(48),qmul(r2lo,el)))))
checks={'haar_tenth':(1*3*5*7*9)*512==21*(4*6*8*10*12),'d_pos':qlt(qmul(qn(25),qpow(xw,2)),one),
'twoS_lt_one':qlt(qmul(qn(2),Sw),one),'selected_mass':qlt(qadd(Zs,Dw),(43,10000)),
'unselected_mass':qlt(qadd(Zu,qmul(qn(2),Dw)),(77,10000)),'z_lt_one':qlt(zc,one),
'final_comparison':qlt(qdiv(r1up,qsub(one,zc)),xw),'y_le_x':13*500<=87*80,
'nec_13_20':nec(13,20),'nec_13_25':nec(13,25),'nec_51_100_not':not nec(51,100)}
for k,v in checks.items(): print(k,v)
print('digits of largest numeral:', max(len(str(v)) for v in [Dw[0],Dw[1],Zs[1]]))
assert all(checks.values())

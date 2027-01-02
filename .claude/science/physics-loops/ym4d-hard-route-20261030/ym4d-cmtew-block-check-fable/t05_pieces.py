"""Control 5: the pieces of the submission's exact bulk formula for the
elliptic determinant and of its completed-square upper test.
Criteria (before the run):
  (a) D_0 = V_1 + K'_{,12} skew-Hermitian and V_0 = -2i K'_{,2} (or the
      conjugate sign convention) pointwise (submission L521);
  (b) zone averages satisfy  <g'> = t(A_0') + I' - |H_s|^2 - |Z+D'|^2  (L741-L745)
      and  <g'> = t(A_src) + c_L + I' - |H_s|^2 - |Z+D'-T|^2  (L881-L884);
  (c) <|D_0|_F^2> = 1301474140704/405000^2 and
      <tr K' D_0^* K' D_0> = 85528850243413063680/(1250*405000)^2  (L829-L832),
      hence c_L = -318290781191359/1687500000000000;
  (d) t(A_src) within 154/100000 of T = -838409094408605067181849/1391569403904000000000000 (L861-L864);
  (e) q'(F)/4 <= |C'F|^2/4 <= i_* = 2715764769/3906250000 (L864).
"""
import sys, time, numpy as np
import sys2, integ
F = sys2.System('full', 'c')
lam = 3/128
names = ['g_sum','tA0','Ip','JE','Hs2','ZD2','tAsrc','D0sq','KDKD','ZDT2','qFp','qFm','CF2','CC2','Dp2','Z2','skew','v0err']
def pieces(k):
    K = F.Kmat(k); C = np.linalg.inv(K)
    K1 = F.Kmat(k,(0,)); K2 = F.Kmat(k,(1,))
    K11 = F.Kmat(k,(0,0)); K22 = F.Kmat(k,(1,1)); K12 = F.Kmat(k,(0,1)); K1122 = F.Kmat(k,(0,0,1,1))
    V0 = -1j*F.Vcal(0,k); V1 = -1j*F.Vcal(1,k)
    U2 = F.Ucal(2,k); dV2 = F.Vcal(2,k,(1,))        # i d_2 V_2
    D0 = V1 + K12
    skew = np.abs(D0 + D0.conj().T).max()
    v0err = min(np.abs(V0 + 2j*K2).max(), np.abs(V0 - 2j*K2).max())
    A0 = -U2 + 2*(dV2 + dV2.conj().T) + K1122
    A0h = (A0 + A0.conj().T)/2
    tA0 = np.trace(C @ A0h).real
    CK1 = C @ K1; CK2 = C @ K2
    Ip = np.trace(C @ K11 @ C @ K22).real
    JE = np.trace(C @ K12 @ C @ K12).real
    K1CK2 = K1 @ CK2; K2CK1 = K2 @ CK1
    M = K1CK2 + K2CK1 - K12
    Hs2 = np.trace(C @ M @ C @ M).real
    Zm = K1CK2 - K2CK1
    N = Zm + D0
    ZD2 = -np.trace(C @ N @ C @ N).real
    Z2 = -np.trace(C @ Zm @ C @ Zm).real
    Asrc = A0h + 2*lam*(K2 @ D0 @ K1 - K1 @ D0 @ K2)
    Asrc = (Asrc + Asrc.conj().T)/2
    tAsrc = np.trace(C @ Asrc).real
    D0sq = (np.abs(D0)**2).sum()
    KD = K @ D0
    KDKD = np.trace(K @ D0.conj().T @ KD).real
    Nl = N - lam*(KD @ K)
    ZDT2 = -np.trace(C @ Nl @ C @ Nl).real
    Fp = K11 + K22; Fm = K11 - K22
    CFp = C @ Fp
    qFp = np.trace(CFp @ CFp).real
    qFm = np.trace(C @ Fm @ C @ Fm).real
    CF2 = (np.abs(CFp)**2).sum()
    CC2 = (np.abs(C)**2).sum()
    Dp2 = np.trace(C @ D0.conj().T @ C @ D0).real
    g = F.g_parts(k).sum()
    return np.array([g,tA0,Ip,JE,Hs2,ZD2,tAsrc,D0sq,KDKD,ZDT2,qFp,qFm,CF2,CC2,Dp2,Z2,skew,v0err])
for L in [int(a) for a in sys.argv[1:]]:
    t0 = time.time()
    v = integ.average(pieces, L)
    d = dict(zip(names, v))
    cL = lam**2*d['KDKD'] - 2*lam*d['D0sq']
    print('L', L, 'secs', round(time.time()-t0,1))
    for n in names: print('   %-6s % .10f' % (n, d[n]))
    print('   identity1: g - (tA0 + Ip - Hs2 - ZD2)        = % .3e' % (d['g_sum'] - (d['tA0'] + d['Ip'] - d['Hs2'] - d['ZD2'])))
    print('   identity2: g - (tAsrc + cL + Ip - Hs2 - ZDT2) = % .3e' % (d['g_sum'] - (d['tAsrc'] + cL + d['Ip'] - d['Hs2'] - d['ZDT2'])))
    print('   Hs2 vs (JE + 2 Ip - Z2)/3                     = % .3e' % (d['Hs2'] - (d['JE'] + 2*d['Ip'] - d['Z2'])/3))
    print('   c_L = % .10f   target % .10f' % (cL, -318290781191359/1687500000000000))
    print('   D0sq target % .10f   KDKD target % .10f' % (1301474140704/405000**2, 85528850243413063680/(1250*405000)**2))
    print('   t(A_src) = % .8f   T = % .8f   diff % .3e   (allowed 1.54e-3)' % (d['tAsrc'], -838409094408605067181849/1391569403904000000000000, d['tAsrc'] + 838409094408605067181849/1391569403904000000000000))
    print('   q(F+)/4 = %.8f   |C F+|^2/4 = %.8f   i_* = %.8f' % (d['qFp']/4, d['CF2']/4, 2715764769/3906250000))
    print('   upper test: tAsrc + cL + CF2/4 = % .8f ; with certified numbers: % .8f' % (d['tAsrc'] + cL + d['CF2']/4, -838409094408605067181849/1391569403904000000000000 + 154/100000 - 318290781191359/1687500000000000 + 2715764769/3906250000), flush=True)

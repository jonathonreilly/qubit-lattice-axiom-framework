import subprocess,sys
src=open('replay.py').read().replace("K=9\n","K=5\n")
muts=[
 ("no mutation","",""),
 ("p up to k+m+2","for p in range(mm,s+2):","for p in range(mm,s+3):"),
 ("claim 0.01 -> 0.008","assert r.le(F('0.01'),Qe),(k,m,p,r)","assert r.le(F('0.008'),Qe),(k,m,p,r)"),
 ("exponent 2^(k+m-1) -> 2^(k+m-1)+1","assert r.le(F('0.01'),Qe),(k,m,p,r)","assert r.le(F('0.01'),Qe+1),(k,m,p,r)"),
 ("C.3(c) 0.0041 -> 0.0039","const=F('0.0041') if m>=k","const=F('0.0039') if m>=k"),
 ("C.3(c) 0.0201 -> 0.0199","else F('0.0201')\n","else F('0.0199')\n"),
 ("C.3(b) 0.001 -> 0.0009","assert b.le(F('0.02') if p==m-1 else F('0.001'),2**p)","assert b.le(F('0.02') if p==m-1 else F('0.0009'),2**p)"),
 ("C.3(b) exponent q_p -> q_{p+1}","assert b.le(F('0.02') if p==m-1 else F('0.001'),2**p)","assert b.le(F('0.02') if p==m-1 else F('0.001'),2**(p+1))"),
 ("C.1(d) with n=E_i-shifted box (d_i at current side)","dj=P.d[(j,n)]; assert","n=E(n,j,-1); dj=P.d[(j,n)]; assert"),
 ("eps<=1/50 instead of 1/100 (q<=1)","def half(n): return F(1, 1<<min(n,CLIP))","def half(n): return F(1)"),
 ("induction without the exchanged case","lo,hi=(0,1) if m>=k else (1,0)","if m<k: continue\n            lo,hi=(0,1)"),
]
for name,a,b in muts:
    assert (not a) or src.count(a)>=1,name
    s=src.replace(a,b) if a else src
    open('_mut.py','w').write(s)
    r=subprocess.run([sys.executable,'-I','_mut.py'],capture_output=True,text=True)
    last=(r.stderr.strip().splitlines() or ['-'])[-1]
    print("%-55s -> %s %s"%(name,"accepted" if r.returncode==0 else "REJECTED",'' if r.returncode==0 else last[:110]))

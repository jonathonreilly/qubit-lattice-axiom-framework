#!/bin/zsh
# slope of Phi at one point: slope.sh group D beta u nsmall nbig seed
g=$1; D=$2; b=$3; u=$4; n1=$5; n2=$6; s=$7
a=$(./path $g $D $b $u $((n1/20)) $n1 $s 1)
c=$(./path $g $((2*D)) $b $u $((n2/10)) $n2 $((s+1)) 1)
/usr/local/bin/python3 -I - "$g" "$D" "$b" "$u" "$a" "$c" <<'P'
import sys
g,D,b,u,a,c=sys.argv[1:]
D=int(D);x=a.split();y=c.split()
def f(z): i=z.index('f'); return float(z[i+1]),float(z[i+2])
(p,dp),(q,dq)=f(x),f(y)
V=(2*D)**4
s=V*(p-q);e=V*(dp*dp+dq*dq)**0.5
print("g %s D %d beta %s u %s slope %.4f +- %.4f  (%.1f sigma)"%(g,D,b,u,s,e,s/e if e else 0),flush=True)
P

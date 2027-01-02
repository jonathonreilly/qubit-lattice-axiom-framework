# Corrected: s=0 node for D=1 (nonzero); quadrature cross-check with half-step nodes where run.
{split($0,q,/[ =]+/); L=q[2];b=int(q[4]*16+.5)/16;D=q[6];s=q[8]+0; match($0,/ds=.*/); r=substr($0,RSTART+3); split(r,z," "); v=z[1]; e=z[3];
 if(L==0){V[D,b]=v/b;E[D,b]=e/b;W[D,b]=1}else{k=int(s*16+.5);Y[L,D,b,k]=v;R[L,D,b,k]=e;H[L,D,b,k]=1}}
function wil(T,b,st,h,  x,S,w,n){S=0;GG=0;for(x=st;x<=b+1e-9;x+=h){if(!((T,x) in W))return "NA";w=(x>=b-1e-9)?h/2:h;S+=w*V[T,x];GG+=(w*E[T,x])^2}return S}
function mk(L,D,b,st,  k,S,w,n){S=0;FF=0;n=16/st;for(k=0;k<=16;k+=st){if(!((L,D,b,k) in H)){if(k==0&&D>1)continue;return "NA"}j=k/st;w=(j==0||j==n)?1:((j%2)?4:2);w*=1/(3*n);S+=w*Y[L,D,b,k];FF+=(w*R[L,D,b,k])^2}return S}
END{split("2 1 3 1 2 2",c," ");print "b D beta | Wilson side bD | MK side D | difference | sigma | MK half-step";
 for(i=1;i<=6;i+=2){L=c[i];D=c[i+1];T=L*D;for(b=1.5;b<=3.01;b+=.25){S=wil(T,b,(T==4)?1.25:.25,.125);if(S=="NA"){print L,D,b,"NA";continue}g=GG;m=mk(L,D,b,2);if(m=="NA"){print L,D,b,"NA mk";continue}f=FF;m2=mk(L,D,b,1);d=m-S;e=sqrt(f+g);
  printf "%d %d %.2f | %7.2f(%.2f) | %7.2f(%.2f) | %7.2f(%.2f) | %.1f | %s\n",L,D,b,S,sqrt(g),m,sqrt(f),d,e,d/e,(m2=="NA")?"-":sprintf("%.2f(%.2f)",m2,sqrt(FF))}}
 # Wilson side 4: trapezoid h=.125 against h=.0625 on [1.875,2.75]
 a=0;for(x=1.875;x<2.75-1e-9;x+=.125)a+=.0625*(V[4,x]+V[4,x+.125]); a2=0;ok=1;for(x=1.875;x<2.75-1e-9;x+=.0625){if(!((4,x) in W)||!((4,x+.0625) in W)){ok=0;continue}a2+=.03125*(V[4,x]+V[4,x+.0625])}
 printf "Wilson side 4 on [1.875,2.75]: h=1/8 %.2f, h=1/16 %s\n",a,ok?sprintf("%.2f",a2):"NA"}

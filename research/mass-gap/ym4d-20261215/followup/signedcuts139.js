// node signedcuts139.js. V8 control with enumeration and independent formulas.
// No field draws, empirical Wilson premises or package dependencies.
"use strict";
function check(x) { if (!x) throw new Error("diagnostic failed"); }
function close(x,y) { check(Math.abs(x-y)<1e-10*(1+Math.abs(y))); }
function walk(p,t,b) {
  // Include zero only for walks which have never accepted.
  let live=new Map([[0,1]]);
  for(let j=0;j<b;j++) {
    const next=new Map();
    function add(i,x) { next.set(i,(next.get(i)||0)+x); }
    for(const [i,x] of live) {
      add(i,x*(1-t));
      if(i!==-1) add(i+1,x*t*p);
      if(i!==1) add(i-1,x*t*(1-p));
    }
    live=next;
  }
  let plus=(live.get(0)||0)*p, minus=(live.get(0)||0)*(1-p);
  for(const [i,x] of live) {
    if(i>0) plus+=x;
    if(i<0) minus+=x;
  }
  return [plus,minus,Math.max(0,1-plus-minus)];
}
function score(probs,k) {
  // Enumerate by sum of signs and number of nonzero marks.
  const side=2*k+1;
  let a=new Map([[k,1]]);
  for(let i=0;i<k;i++){
    const next=new Map();
    for(const [index,mass] of a)
      for(const [j,change] of [side+1,side-1,0].entries())
        next.set(index+change,(next.get(index+change)||0)+mass*probs[j]);
    a=next;
  }
  let mean=0,kill=0,advance=0,same=0,neg=0;
  for(const [index,mass] of a) {
    const S=index%side-k, n=Math.floor(index/side);
    const T=(S*S-n)/(k*(k-1));
    check(T<=1 && T>=-1/(k-1)-1e-14);
    mean+=mass*T;
    if(T<0) { neg+=mass; advance+=mass*(1-T); }
    else {kill+=mass*T; same+=mass*(1-T);}
  }
  close(advance+same,1-mean);
  return {mean,kill,advance,same,neg};
}
const ex=score(walk(.5,1,2),4);
close(ex.neg,51/128); close(ex.kill,9/128); close(ex.advance,15/32);
const alt=walk(.75,1,2);
close((alt[0]-alt[1])**2,1/4);
close((alt[0]+alt[1])**2,25/64);
const gates=[[.5,.4],[.75,1],[.125,.25],[.93,.1]];
let runs=0;
for(const b of [1,2,5,10,21,101]) {
  let W=[1],prod=1;
  for(const [p,t] of gates) {
    const prob=walk(p,t,b),a=2*p-1;
    close(prob[0]-prob[1],a);
    const next=Array(W.length+1).fill(0);
    for(let j=0;j<4;++j) {
      const k=(j+2)**2, out=score(prob,k);
      close(out.mean,a*a);
      check(out.neg<=k*(k-1)/(t*(b+1))+1e-12);
      if(j<W.length) {
        next[j]+=W[j]*out.same;
        next[j+1]+=W[j]*out.advance;
      }
      runs++;
    }
    W=next;prod*=1-a*a;
  }
  close(W.reduce((x,y)=>x+y,0),prod);
  close(prod,.08544375);
}
function g(z) { return z<=1?Math.sqrt(z):1.5-.5/z; }
function dg(z) { return z<=1?.5/Math.sqrt(z):.5/(z*z); }
for(let i=1;i<=20;++i) for(let j=0;j<=10;++j) for(const first of [false,true]) {
  const a=i/20,v=j/5,z=first?1+v:a*a,w=first?a*a:1+v;
  const raw=(first?z:w)*(3*(z-w)**2-2*z*(z+w)*(g(z)+dg(z)*(w-z)-g(w)));
  const co=first?[2*(1-a)**2*(1+3*a+a*a),(1-a)*(4+10*a-7*a*a-3*a**3),
    2+6*a-9*a*a+2*a**3,2*a]:[(1-a)**2*(3+5*a+3*a*a-a**3),
    (1-a)*(9+6*a-a*a-5*a**3+a**4),9-3*a-3*a*a-2*a**3,3-a];
  check(co.every(x=>x>=-1e-12));
  close(raw,co.reduce((s,c,k)=>s+c*v**k,0));
}
check(4*88**2<5*79**2);
for(let j=-300;j<=300;j++) {
  const r=Math.exp(j/10), w=r/Math.sqrt(1+r);
  const cross=-r*r/(2*(1+r)**1.5), wpp=-(1+r/4)/(1+r)**2.5;
  const k=(3*r+4)/((r+4)*Math.sqrt(1+r));
  close((w-2*cross**2/(r*r*wpp))/r,k);
  check(k<=1+1e-12 && (1+r)**2.5/(2*r)>8/3);
}
// Integrate m' by midpoint quadrature, compare to the analytic primitive.
function m(b) {
  const y=Math.sqrt(1+b);
  return 2*Math.log((y-1)/(y+1)*(1+Math.SQRT2)**2)+4*(Math.SQRT2-1)-4/(y+1);
}
for(const b of [1.25,1.5,2,4]) {
  let val=0;
  const h=(b-1)/100000;
  for(let j=0;j<100000;j++) {
    const z=1+(j+.5)*h;
    val+=4*h/(z*(1+Math.sqrt(1+z)));
  }
  close(val,m(b));
}
check(m(1.25)>.36 && m(1.5)>.64 && m(2)>1);
console.log("walk tests",runs,"negative probability",ex.neg,"conditional kill",ex.kill);
console.log("two-cut lower at 5/4,3/2,2",...[1.25,1.5,2].map(x=>m(x).toFixed(8)));

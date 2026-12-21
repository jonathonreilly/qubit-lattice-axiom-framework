// Run with node polynomial139.js. Floating-point diagnostics on finite examples.
"use strict";
function requireTrue(ok) { if (!ok) throw new Error("control failed"); }
const sum = a => a.reduce((s, z) => s + z, 0);
const normalized = p => p.map(x => x/sum(p));
function rootDist(p, q) {
  return Math.sqrt(sum(p.map((x,i) => (Math.sqrt(x)-Math.sqrt(q[i]))**2)));
}
// Decompose powers of the fundamental using the two allowed neighboring spins.
function weights(b) {
  let a = [1], prob = Math.exp(-b);
  const out = Array(241).fill(0);
  for (let k=0; k<=240; ++k) {
    const next = Array(k+2).fill(0);
    a.forEach((x,j) => {
      out[j] += prob*x;
      next[j+1] += x*(j+2)/(2*j+2);
      if (j) next[j-1] += x*j/(2*j+2);
    });
    a=next;
    prob*=b/(k+1);
  }
  return out;
}
let negative=0;
for (const b of [0.25,1,5,16,32]) {
  const a=weights(b);
  requireTrue(Math.abs(sum(a)-1)<1e-13);
  for (const L of [1,2,5,12,22,40,75]) {
    const delta=4*Math.exp(-Math.min((L+1)**2/(16*b),(L+1)/4));
    requireTrue(sum(a.slice(L+1))<=delta+1e-14);
    for (let i=0; i<=100; ++i) {
      const t=i/50-1;
      let u=0, v=1, approx=0, full=0;
      for (let j=0; j<a.length; ++j) {
        const term=a[j]*v/(j+1);
        if (j<=L) approx+=term;
        full+=term;
        [u,v]=[v,2*t*v-u];
      }
      const actual=Math.exp(-b*(1-t));
      requireTrue(Math.abs(full-actual)<1e-12);
      const e=approx+2*delta-actual;
      requireTrue(e>=delta-1e-12 && e<=3*delta+1e-12);
      if (approx< -1e-7) ++negative;
    }
  }
}
requireTrue(negative>0); // Omitting the upward shift makes some paths signed.
// Index = (X,Y_1,...,Y_4) in binary. Include X in f, discard it in h.
function prefix(p, level, withX) {
  const n=1<<level, q=Array(withX ? 2*n : n).fill(0);
  p.forEach((v,i)=>q[(i>>(4-level))%q.length]+=v);
  return q;
}
function cond(a,j) {
  return [a[2*j],a[2*j+1]].map(x=>x/(a[2*j]+a[2*j+1]));
}
function score(p, mask=15) {
  const cost=p.map(()=>0);
  for (let l=1;l<=4;l++) {
    if (!(mask & (1<<(l-1)))) continue;
    const A=prefix(p,l,true), B=prefix(p,l,false);
    p.forEach((_,i)=>{
      const k=i>>(5-l), u=cond(A,k), v=cond(B,k%(B.length/2));
      cost[i]+=sum(u.map((x,j)=>(x-v[j])**2/(2*(x+v[j]))));
    });
  }
  return sum(cost.map((s,i)=>p[i]*Math.min(1,s)));
}
function affinityTest(p,q,withX) {
  let prev=prefix(p,0,withX), alt=prefix(q,0,withX);
  let sq=rootDist(prev,alt)**2;
  for(let l=1;l<=4;l++) {
    const cur=prefix(p,l,withX), other=prefix(q,l,withX);
    for(let j=0;j<prev.length;j++)
      sq+=Math.sqrt(prev[j]*alt[j])*rootDist(cond(cur,j),cond(other,j))**2;
    prev=cur; alt=other;
  }
  requireTrue(Math.abs(sq-rootDist(prev,alt)**2)<1e-12);
}
let seed=15941;
function law() {
  return normalized(Array.from({length:32},()=>{
    seed=(16807*seed)%2147483647;
    return Math.exp(-30*seed/2147483647);
  }));
}
let maxRatio=0;
for(let j=0;j<160;j++) {
  const p=law(), r=law(), t=(j+1)/161;
  const q=p.map((x,i)=>x*(1-t)+t*r[i]);
  affinityTest(p,q,true); affinityTest(p,q,false);
  for(const mask of [3,5,8,15]) {
    const ratio=Math.abs(Math.sqrt(score(p,mask))-Math.sqrt(score(q,mask)))/rootDist(p,q);
    maxRatio=Math.max(maxRatio,ratio);
    requireTrue(ratio<=3+1e-12);
  }
}
// X = Y1 xor Y2 with a small independent error. No one-bit dependence.
const parity=normalized(Array.from({length:32},(_,i)=>((i>>4)^(i>>3)^(i>>2))&1 ? 1:99));
requireTrue(score(parity,1)<1e-12 && score(parity,2)>0.30);
// A single low-energy level with tiny support survives both signs and long waits.
const eta=1e-9, a=.999, z=1+a*a;
const hot=(eta+a*(1-eta))**2/z;
requireTrue(hot>.49 && eta*eta<1e-17);
for (const k of [1,5,20,100]) {
  const odds=(2**k-1)*(k/(k+1))**(2*k*k);
  requireTrue(odds<Math.exp(-.25*k));
}
console.log("negative unshifted samples",negative,"max root ratio",maxRatio.toFixed(6));
console.log("second pinned parity score",score(parity,2).toFixed(6),"thermal rare diagonal",hot.toFixed(8));

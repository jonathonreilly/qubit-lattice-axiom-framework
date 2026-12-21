// node comparison139.js. Exact scalar margins, no empirical gauge data.
"use strict";
function check(ok) { if (!ok) throw new Error("comparison failed"); }
check(148n**2n>21675n && 159n**2n>25025n);
const d=11675n*248n, e=15025n*259n;
check(335n*4000000n*(d+e)>800n*d*e);
check(67n**32n*4n**9n<100n**32n);
check(4n**8n<4n**9n); // 1/4 powered through only eight periods falls short.
// Signed mark +1,-1,0 at two accepted steps and p=3/4, masses in sixteenths.
const marks=[1n,-1n,0n], numer=[9n,1n,6n];
let independent=0n,shared=0n;
for(let i=0;i<3;++i) {
  shared+=numer[i]*marks[i]**2n;
  for(let j=0;j<3;++j) independent+=numer[i]*numer[j]*marks[i]*marks[j];
}
check(independent===64n && shared===10n && independent!==16n*shared);
// MA59. At rare mass 1/10^8 and c=1/64, enumerate crossed rejection.
const m=100000000n, den=64n*m*m, p=[m-1n,1n];
const joint=p.map((x,i)=>p.map((y,j)=>63n*x*y+(i===j?m*x:0n)));
for(let i=0;i<2;i++) for(let j=0;j<2;j++) {
  let loss=0n;
  for(let a=0;a<2;a++) for(let b=0;b<2;b++) {
    const z=joint[i][j]*joint[a][b]-joint[i][b]*joint[a][j];
    if(z>0n) loss+=z;
  }
  const target=i===j?p[i]*p[1-i]:0n;
  check(loss*64n*m*m===target*den*den);
}
console.log("EC140 covariance thresholds, fresh pairs and rare rejection passed");

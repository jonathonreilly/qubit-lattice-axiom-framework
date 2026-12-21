// node interval139.js. Margin checks use exact integer comparisons.
// These are tests of the inequalities, not a computation at the Wilson crossing.
"use strict";
function check(ok) { if (!ok) throw new Error("margin failed"); }
// e^2 > sum through degree 7, so (9/2)/(1-e^-2) < 5.21.
let t=1n, s=1n;
for(let i=1n;i<=7n;i++) { t*=i; s=i*s+2n**i; }
check(900n*s<1042n*(s-t));
check(2n*521n*1000n**2n < 64n**2n*255000n);
check(3n*521n*100n**4n < 28n**4n*255000n);
check(8n*255000n**2n<9n*(255000n-521n)**2n);
// .353 < 1/sqrt(8) < .354 and (1+c)^2 < 4 c (1.14)^2.
check(8n*353n**2n<1000n**2n && 8n*354n**2n>1000n**2n);
check(1354n**2n*10000n<4n*353n*1000n*114n**2n);
check(114n*100000n<123n*(100000n-64n*114n));
check(1354n*(100000n+64n*123n)<1461n*100000n);
// The branches meet at u=2.7. The second bound decreases from that point.
check(756n*100n<61n*1244n && 14610n<2n*353n*27n);
check(1461n*270n-353n*27n**2n-100000n<61n**2n*10n);
// Expand the centered cubic in the note in units 10^-6, u=2.5+z.
const scaled=[-750000n,1461000n,-353000n];
const [a,b,c]=scaled;
check(20n*a+50n*b+125n*c===8n*1740625n);
check(4n*a+20n*b+75n*c===-4n*63750n);
check(b+6n*c===-657000n);
check(63750n**2n<4n*657000n*(1750000n-1740625n));
check(28n*175n<50n*100n);
// Relaxing the common u separately would lose the 3M/2 test.
check(.61*(1.23**2-1)>.25);
check(3n*5n*7n*16n===14n*2n*4n*15n);
check(17n<6n*4n && 384n*64n===24576n);
// Compactness iteration and sign of the perturbation control.
check(17n**3n*3n**10n<8n**10n);
check(17n**2n*10n**7n<10n**12n);
for(let j=0n;j<=32n;j++) check(160n+32n*j<=256n*2n**j);
for(const eta of [.1,.001,1e-8]) {
  const diag=[1-eta,0,0,eta];
  const prod=[(1-eta)**2,eta*(1-eta),eta*(1-eta),eta*eta];
  const tv=diag.reduce((s,x,i)=>s+Math.abs(x-prod[i]),0)/2;
  check(Math.abs(tv-2*eta*(1-eta))<1e-14);
  check(diag[3]/eta-prod[3]/eta>.89);
}
// GA30: compare the growing massless-mode count to log length scaling.
for(const L of [1e4,1e6,1e8]) {
  const tau=3*Math.log(L), n=Math.floor(L/(12*tau));
  check(2*Math.PI*Math.sqrt(3)*n*tau/L<1);
  check(((2*n+1)**3-1)*(-Math.log1p(-Math.exp(-1)))>L);
}
for(const m of [10,100,1000]) {
  const logOdds=m*Math.log(2)+Math.log1p(-(2**(-m)))-2*m*m*Math.log1p(1/m);
  check(logOdds<-m);
  check((1-1/(m*m))**m>.8);
}
console.log("exact interval and propagation margins passed");
console.log("rare L2, massless gas, hidden level and waiting controls passed");

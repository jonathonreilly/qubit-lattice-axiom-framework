// Run from the staged task root. Checks artifacts and pins only, no physics.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import assert from 'node:assert/strict';
const d='ym4d-plan-2569', L='.claude/science/physics-loops/ym4d-hard-route-20261030';
const N='_releases/OpenAI-YM-20261104/lean/YangMills';
const src='next-plan-2569.md';
const read=f=>fs.readFileSync(f,'utf8');
const sha=f=>crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex');
const out=read(src);
assert(out.startsWith('**Expert prompt'));
assert.equal(out.match(/^RESULT:/gm)?.length,1);
assert(out.trimEnd().split('\n').at(-1).startsWith('RESULT:'));
assert.deepEqual(Array.from(out.matchAll(/^## (\d)\./gm),m=>m[1]),['1','2','3','4','5']);
for (const [a,b] of [['\\[','\\]'],['\\(','\\)']]) {
  assert.equal(out.split(a).length,out.split(b).length);
}
assert.equal(out.match(/^~~~(?:sh|text)$/gm).length,out.match(/^~~~$/gm).length);
const part=out.split('## 2. Literal texts')[1].split('## 3. Rule after returns')[0];
const byName=new Map(Array.from(part.matchAll(/^### (\w+) · [^\n]+\n\n~~~text\n([\s\S]*?\n)~~~$/gm),m=>[m[1],m[2]]));
assert.deepEqual(Array.from(byName.keys()),['L','0','E','P','Continue','C','R','N']);
const dir=path.join(d,'briefs');
fs.mkdirSync(dir,{recursive:true});
for(const [k,body] of byName){
  if(['L','E','P','R'].includes(k)) assert.deepEqual(body.split('\n').slice(0,3).map(x=>x.split(' ')[0]),["G1'",'G2','G3']);
  const f=path.join(dir,k+'.txt');
  if(process.argv.includes('--extract')) fs.writeFileSync(f,body);
  assert.equal(read(f),body);
  assert(!/\b(TODO|TBD|FIXME)\b/.test(body));
  console.log(k,body.length,'characters',sha(f));
}
assert.equal(fs.readdirSync(dir).length,byName.size);
for (const [file,job,count] of [['Rows','rows-1',12],['Iteration','iteration-2',5]]){
  const prefix=d+'/'+job, lean=read(d+'/'+file+'.lean'), log=read(prefix+'.log');
  assert.equal(read(prefix+'.source'),lean);
  assert.equal(read(prefix+'.exit').trim(),'0');
  assert(!/\b(sorry|admit|native_decide|unsafe|axiom)\b/.test(lean));
  assert(!/sorryAx|warning:|error:/.test(log));
  const names=[...lean.matchAll(/^theorem (\w+)/gm)].map(m=>m[1]);
  assert.equal(names.length,count);
  assert.deepEqual(names,[...lean.matchAll(/^#print axioms (\w+)/gm)].map(m=>m[1]));
  assert.deepEqual(names,[...log.matchAll(/^'\w+\.(\w+)'/gm)].map(m=>m[1]));
  assert(out.includes(log));
  console.log('kernel',file,count,sha(d+'/'+file+'.lean'));
}
const prereqs=read(d+'/preflight.log')+read(d+'/iteration-preflight.log');
for(const row of prereqs.trim().split('\n')){
  const f=row.split(' ');
  assert(f[1]==='0'&&+f[2]>1&&f[3]==='0'&&f[4]==='0'&&+f[5]>=40&&f[6]==='clear');
}
const pins=new Set(['BRIEF.txt',L+'/FINISH.md',L+'/GOAL.md',L+'/library/cmtev-contract-r8.md',
  L+'/library/cmteq-owner-decisions-neon.md',L+'/library/next-plan-2564-astra63.md',
  L+'/library/next-plan-2524-astra63-check.md',L+'/library/plan-2514-T-astra63.md',
  L+'/library/plan-2514-T-astra63-check.md',L+'/library/plan-2533-H-astra63-check.md',
  L+'/library/cmtev-skeleton-r1.md', L+'/ym4d-fresh-attack-astra63/build.md',
  L+'/committee-Y/opus/report.md','_astra-thread/research/mass-gap/ym4d-20261215/README.md',
  d+'/sources/jw2.txt']);
for (const m of out.matchAll(/\bN\/(\w+)/g)) pins.add(N+'/'+m[1]+'.lean');
for(const k of ['CorrelationHierarchy','VacuumReconstruction','Wightman','StressTensor',
                   'CutoffTrajectory','FiniteVolume','Phases']) pins.add(N+'/'+k+'.lean');
for (const m of out.matchAll(/\b((?:next-plan|plan|prior\/arxiv-scan|cmteq|gap-obstruction|test-registry|check-november|opus56)[\w-]*\.md)\b/g))
  pins.add(L+'/library/'+m[1]);
for (const a of ['plan-2545-K','plan-2545-S','plan-2545-V','plan-2533-J','plan-2533-M','plan-2533-H','next-plan-2524','plan-2524-I','plan-2524-D','plan-F-reopened']){
  for (const b of ['', '-check']) pins.add(L+'/library/'+a+'-astra63'+b+'.md');
}
assert.equal(sha(L+'/library/cmtev-contract-r8.md'),'4a527a761560b4b5e5fa822d74d0c0dd1a409834c079bdf6c975b5ad81357f11');
const hashes=Array.from(pins).sort().map(f=>sha(f)+'  '+f+'\n').join('');
fs.writeFileSync(d+'/source-pins.sha256',hashes);
console.log('source snapshot files',pins.size);
console.log('answer',src,out.trimEnd().split('\n').length,'lines',sha(src));
console.log('PASS artifacts only');

// For functions.exec. Run runWindow(trial) with a fresh positive integer, using await.
const runWindow=async i=>{
if(!Number.isSafeInteger(i)||i<1)throw Error('trial')
let d='ym4d-plan-2564',l='window-'+i+'.log'
if((await tools.exec_command({cmd:'test ! -e '+d+'/'+l})).exit_code)throw Error('log already present')
let [p,m]=await Promise.all(['ps -A -o ucomm=','memory_pressure'].map(cmd=>tools.exec_command({cmd,max_output_tokens:26000})))
let list=p.output.trim().split('\n').map(t=>t.trim()),n=list.filter(t=>/(^|\/)lean$/.test(t)).length,f=Number(m.output.match(/System-wide memory free percentage: (\d+)%/)?.[1])
let ok=p.exit_code===0 && !p.output.includes('truncated') && list.includes('ps') && list.length>1 && n===0 && m.exit_code===0 && f>=40
let fields=[i,p.exit_code,list.length,n,m.exit_code,f,ok?'clear':'wait']
text(fields)
let r=await tools.exec_command({cmd:"printf '%s\\n' '"+fields.join('\t')+"' >> "+d+"/preflight.tsv"})
if(!ok||r.exit_code!==0)return
let o=await tools.exec_command({cmd:'cd '+d+' && ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Window.lean >'+l+' 2>&1',yield_time_ms:20000})
text(o)
}

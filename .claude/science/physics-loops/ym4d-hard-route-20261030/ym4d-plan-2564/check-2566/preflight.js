// Run in functions.exec with await runArithmetic(trial)
async function runArithmetic(trial) {
  if (!Number.isSafeInteger(trial)||trial<1) throw Error("invalid trial")
  const log='arithmetic-'+trial+'.log'
  const check=await tools.exec_command({cmd:'test ! -e check-2566/'+log})
  if(check.exit_code!==0) throw Error("existing log")
  const [p,m] = await Promise.all(['ps -A -o ucomm=','memory_pressure'].map(cmd=>tools.exec_command({cmd,max_output_tokens:32000})))
  const list=p.output.trim().split('\n').map(t=>t.trim())
  const lean=list.filter(t=>/(^|\/)lean$/i.test(t)).length
  const free=Number(m.output.match(/System-wide memory free percentage: (\d+)%/)?.[1])
  const ok=p.exit_code===0 && !p.output.includes('truncated') && list.includes('ps') && list.length>1 && !lean && m.exit_code===0 && free>=40
  const fields=[trial,p.exit_code,list.length,lean,m.exit_code,free,ok?'clear':'wait']
  text(fields)
  const r=await tools.exec_command({cmd:"printf '%s\\n' '"+fields.join('\t')+"' >> check-2566/preflight.tsv"})
  if (!ok||r.exit_code!==0) return
  const result=await tools.exec_command({cmd:'cd check-2566 && ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Arithmetic.lean >'+log+' 2>&1',yield_time_ms:20000})
  text(result)
}

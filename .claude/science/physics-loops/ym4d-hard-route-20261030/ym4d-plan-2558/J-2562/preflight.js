// Run in functions.exec. Separate inventory, memory reading, and compiler command.
// Supply a fresh positive integer trial number to the call.
const runTrial=async trial=>{
if(!Number.isSafeInteger(trial)||trial<1)throw new Error("A positive trial number is required")
const dir="ym4d-J-2562"
if((await tools.exec_command({cmd:"test ! -e "+dir+"/lean-"+trial+".log"})).exit_code!==0)throw new Error("Trial log already exists or could not be checked")
const p=await tools.exec_command({cmd:'ps -A -o ucomm=',max_output_tokens:25000})
const rows=p.output.trim().split('\n').map(s=>s.trim())
const mem=await tools.exec_command({cmd:'memory_pressure',max_output_tokens:3000})
const free=Number(mem.output.match(/System-wide memory free percentage: (\d+)%/)?.[1])
const matches=rows.filter(s=>s==="lean" || s.endsWith("/lean")).length
const ok=(p.exit_code===0 && !p.output.includes("truncated") && rows.length>1 && rows.includes("ps") && matches===0 && free>=40 && mem.exit_code===0)
const fields=[trial, p.exit_code, rows.length,matches,mem.exit_code,free, ok?'clear':'wait']
text(fields)
const log=await tools.exec_command({cmd:"printf '%s\\n' '"+fields.join("\t")+"' >> "+dir+"/preflight.tsv"})
if(!ok||log.exit_code!==0)return
const o=await tools.exec_command({cmd:"cd ym4d-J-2562 && ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Price.lean > lean-"+trial+".log 2>&1",yield_time_ms:15000})
text(o)
}


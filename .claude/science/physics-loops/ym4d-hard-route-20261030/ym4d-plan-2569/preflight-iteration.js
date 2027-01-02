// functions.exec. Supply a fresh positive integer to await runIteration(i).
const runIteration=async i=>{
 if(!Number.isSafeInteger(i)||i<1)throw Error("job number")
 const d="ym4d-plan-2569",l="iteration-"+i
 const b=await tools.exec_command({cmd:"cd "+d+" && test ! -e "+l+".log && cp Iteration.lean "+l+".source"})
 if(b.exit_code!==0)throw Error("source backup")
 const [p,m]=await Promise.all(["ps -A -o ucomm=","memory_pressure"].map(cmd=>tools.exec_command({cmd,max_output_tokens:27000})))
 const list=p.output.trim().split("\n").map(x=>x.trim()),n=list.filter(x=>/(^|\/)lean$/.test(x)).length,f=Number(m.output.match(/System-wide memory free percentage: (\d+)%/)?.[1])
 const ok=p.exit_code===0&&!p.output.includes('truncated')&&list.includes('ps')&&list.length>1&&n===0&&m.exit_code===0&&f>=40
 const row=[i,p.exit_code,list.length,n,m.exit_code,f,ok?"clear":"wait"].join(" ")
 text(row)
 const r=await tools.exec_command({cmd:"printf '%s\\n' '"+row+"' >> "+d+"/iteration-preflight.log"})
 if(!ok||r.exit_code!==0){if(p.exit_code!==0)text(p.output.slice(0,120));return}
 const run=await tools.exec_command({cmd:"cd "+d+" && ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Iteration.lean >"+l+".log 2>&1; status_rows=$?; printf '%s\\n' \"$status_rows\" >"+l+".exit; cat "+l+".log; exit \"$status_rows\"",yield_time_ms:25000,max_output_tokens:700})
 text(run)
}

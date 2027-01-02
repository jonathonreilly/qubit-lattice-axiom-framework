async function runStrip(trial) {
  if (!Number.isSafeInteger(trial) || trial < 1) throw Error("bad trial");
  const path = "ym4d-S-2567";
  const log = "strip-" + trial + ".log";
  const check = await tools.exec_command({cmd:"test ! -e "+path+"/"+log});
  if (check.exit_code !== 0) throw Error("log already exists");
  const [processes,memory] = await Promise.all(["ps -A -o ucomm=", "memory_pressure"].map(cmd=>tools.exec_command({cmd,max_output_tokens:32000})));
  const list=processes.output.trim().split("\n").map(t=>t.trim());
  const matches=list.filter(t=>/(^|\/)lean$/i.test(t)).length;
  const free=Number(memory.output.match(/System-wide memory free percentage: (\d+)%/)?.[1]);
  const ok=processes.exit_code===0 && !processes.output.includes("truncated") && list.includes("ps") && list.length>1 && matches===0 && memory.exit_code===0 && free>=40;
  const fields=[trial,processes.exit_code,list.length,matches,memory.exit_code,free,ok?"clear":"wait"];
  text(fields);
  const rec=await tools.exec_command({cmd:"printf '%s\\n' '"+fields.join("\t")+"' >> "+path+"/preflight.tsv"});
  if (!ok || rec.exit_code !== 0) return;
  const result=await tools.exec_command({cmd:"cd "+path+" && ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Strip.lean >"+log+" 2>&1",yield_time_ms:25000});
  text(result);
}

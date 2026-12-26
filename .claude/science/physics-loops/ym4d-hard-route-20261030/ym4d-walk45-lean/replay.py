"""Regenerate witnesses and check one Lean source at a time in a fresh scratch directory."""
import argparse
import csv
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
LEAN = Path.home()/".elan"/"bin"/"lean"


def run_guarded(command, cwd, env, logfile):
    start = time.monotonic()
    peak = 0
    with logfile.open("w") as log:
        proc = subprocess.Popen(["nice","-n","10",*map(str,command)],cwd=cwd,env=env,
                                stdout=log,stderr=subprocess.STDOUT)
        while proc.poll() is None:
            stat = subprocess.run(["ps","-o","rss=","-p",str(proc.pid)],capture_output=True)
            if stat.stdout.strip():
                peak=max(peak,int(stat.stdout)*1024)
                if peak > 4_200_000_000:
                    proc.kill()
            time.sleep(0.10)
    if proc.returncode:
        raise SystemExit(f"{command[-1]} exited {proc.returncode}. See {logfile}.")
    return round(time.monotonic()-start,3),peak


def compile_file(name, folder, env, timing):
    log=folder/"logs"/(name+".log")
    seconds, rss=run_guarded([LEAN,"-j1","-M","5000","-o",name+".olean",name+".lean"],folder,env,log)
    receipt=log.read_text()
    if any(t in receipt for t in ("sorryAx","Lean.ofReduceBool","error:","PANIC","uses 'sorry'")):
        raise SystemExit(f"Rejected receipt {name}")
    expected=(folder/(name+".lean")).read_text().count("#print axioms")
    if sum("axioms" in line for line in receipt.splitlines()) != expected:
        raise SystemExit(f"Incomplete axiom receipt {name}")
    timing.writerow([name,seconds,rss])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scratch",type=Path)
    args=parser.parse_args()
    folder=args.scratch.resolve()
    folder.mkdir(exist_ok=True)
    if any(folder.iterdir()):
        raise SystemExit("Supply an empty scratch directory.")
    (folder/"logs").mkdir()
    env=dict(os.environ,LEAN_PATH=str(folder),PYTHONDONTWRITEBYTECODE="1",OMP_NUM_THREADS="1",
             OPENBLAS_NUM_THREADS="1",MKL_NUM_THREADS="1",VECLIB_MAXIMUM_THREADS="1")
    for name in ["Packed","Direct","Witness","Geometry","Short","Prices","Falsifier","Conclusion"]:
        src=HERE/(name+".lean")
        shutil.copyfile(src,folder/src.name)
    with (folder/"timing.tsv").open("w",buffering=1) as f:
        timing=csv.writer(f,delimiter='\t')
        timing.writerow(["module","seconds","peak_sampled_rss_bytes"])
        run_guarded([LEAN,"--version","-j1","-M","5000"],folder,env,folder/"logs"/"version.log")
        if "version 4.36.0," not in (folder/"logs"/"version.log").read_text():
            raise SystemExit("Expected Lean 4.36.0")
        secs,rss=run_guarded([sys.executable,"-B",HERE/"make_receipts.py",folder],folder,env,folder/"logs"/"generator.log")
        timing.writerow(["generator",secs,rss])
        for name in ("Board.lean","Tables.lean","Basis.lean"):
            if (folder/name).read_bytes() != (HERE/name).read_bytes():
                raise SystemExit(f"Regenerated data differ in {name}")
        for name in ["Packed","Direct","Witness","Board","Tables","Basis","Geometry"]:
            compile_file(name,folder,env,timing)
        for fam in range(4):
            for j in range(48):
                compile_file(f"H{fam}_{j:02}",folder,env,timing)
            for j in range(32):
                compile_file(f"N{fam}_{j:02}",folder,env,timing)
            compile_file(f"R{fam}",folder,env,timing)
            compile_file(f"Family{fam}",folder,env,timing)
        for name in ["Short","Prices","Falsifier","Conclusion"]:
            compile_file(name,folder,env,timing)
    with (folder/"axioms.txt").open("w") as output:
        with (folder/"timing.tsv").open() as log:
            for row in csv.DictReader(log, delimiter="\t"):
                module = row["module"]
                for line in (folder/"logs"/(module+".log")).read_text().splitlines():
                    if line.startswith("'") and "axioms" in line:
                        print(line, file=output)


if __name__=="__main__":
    main()

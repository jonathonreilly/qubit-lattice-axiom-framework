"""Check one Fourier sector at a time. All transient files stay in scratch."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
LEAN = Path.home()/".elan"/"bin"/"lean"
for var in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","VECLIB_MAXIMUM_THREADS"):
    os.environ[var] = "1"
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
from certificates import COVERS, data_file, make_sector, ordinary_slices, short_mark_data, corner_data


def check(folder, label, module, compile=False):
    logpath = folder/"logs"/(label+".log")
    start = time.monotonic()
    peak = 0
    args = [str(LEAN),"-j1","-M","5000"]
    if compile:
        args.extend(["-o",module+".olean"])
    with logpath.open("w") as out:
        with subprocess.Popen(["nice","-n","10",*args,module+".lean"], cwd=folder,
                              env=dict(os.environ,LEAN_PATH=str(folder)),
                              stdout=out,stderr=subprocess.STDOUT) as proc:
            while proc.poll() is None:
                rss = subprocess.run(["ps","-o","rss=","-p",str(proc.pid)],
                                     capture_output=True).stdout.strip()
                if rss:
                    peak = max(peak,int(rss)*1024)
                    if peak > 3_900_000_000:
                        proc.kill()
                        raise SystemExit(f"RSS guard in {label}, see {logpath}")
                time.sleep(.08)
    lines = logpath.read_text().splitlines()
    receipts = [line for line in lines if line.startswith("'") and "axioms" in line]
    expected = (folder/(module+".lean")).read_text().count("#print axioms")
    if (proc.returncode or len(receipts) != expected or
        any(token in line for token in ("sorryAx","sorry'","ofReduceBool","error:","PANIC") for line in lines)):
        raise SystemExit(f"Failed {label}, see {logpath}")
    with (folder/"timing.tsv").open("a") as out:
        print(label, f"{time.monotonic()-start:.2f}", peak, sep="\t", file=out)
    with (folder/"axioms.log").open("a") as out:
        for line in receipts:
            print(line,file=out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scratch",type=Path)
    parser.add_argument("--phase",choices=("all","base","coarse","sectors","price"),default="all")
    parser.add_argument("--only",choices=("O","M","C"))
    parser.add_argument("--start",type=int,default=0)
    args = parser.parse_args()
    folder = args.scratch.resolve()
    folder.mkdir(exist_ok=True)
    if "version 4.36.0," not in subprocess.check_output([LEAN,"--version"],text=True):
        raise SystemExit("Lean 4.36.0 is required")
    if args.phase in ("all","base"):
        if any(folder.iterdir()):
            raise SystemExit("The base phase requires an empty directory")
        (folder/"logs").mkdir()
        (folder/"timing.tsv").write_text("module\tseconds\tpeak_sampled_rss_bytes\n")
        old = HERE.parent/"ym4d-walk45-lean"
        for module in ("Packed","Board","Direct","Tables","Prices","Witness"):
            shutil.copy(old/(module+".lean"),folder)
            check(folder,module,module,True)
        shutil.copy(HERE/"Transfer.lean",folder)
        check(folder,"Transfer","Transfer",True)
        data_file(folder)
        check(folder,"Counts","Counts",True)
    if args.phase in ("all","coarse"):
        data_file(folder,coarse=True)
        check(folder,"Coarse","Coarse",True)
    if args.phase in ("all","sectors"):
        for name in ("M","C","O"):
            if args.only and args.only != name:
                continue
            if name == "O":
                shutil.copy(HERE/"Ordinary.lean", folder)
                check(folder, "Ordinary", "Ordinary", True)
                ordinary_slices(folder, check)
                continue
            for chi in range(args.start,1<<COVERS[name][2]):
                make_sector(folder,name,chi)
                check(folder,f"{name}{chi:03}","Sector")
    if args.phase in ("all","price"):
        old = HERE.parent/"ym4d-walk45-lean"
        for module in ("Basis","Geometry","Short"):
            shutil.copy(old/(module+".lean"),folder)
            check(folder,module,module,True)
        short_mark_data(folder)
        check(folder,"MarkData","MarkData",True)
        for lo in range(0,336,16):
            check(folder,f"MarkPart{lo}",f"MarkPart{lo}")
        for module in ("ShortMarks","Endpoint","Corner"):
            shutil.copy(HERE/(module+".lean"),folder)
            check(folder,module,module,True)
        corner_data(folder)
        check(folder,"CornerData","CornerData",True)


if __name__=="__main__":
    main()

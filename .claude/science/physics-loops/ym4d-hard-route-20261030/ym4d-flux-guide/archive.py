"""Store block averages with chain diagnostics. No Monte Carlo configurations."""
from zipfile import ZipFile, ZIP_DEFLATED
import hashlib
from pathlib import Path
import sys

scratch, output = map(Path, sys.argv[1:])
dest = output / "blocks"
dest.mkdir(exist_ok=True)
manifest = ["beta1000\tpinfile_sha256"]
for path in sorted((scratch / "pinfields").iterdir()):
    manifest.append(f"{path.name}\t{hashlib.sha256(path.read_bytes()).hexdigest()}")
(output / "pins.tsv").write_text("\n".join(manifest)+"\n")
archives = {}
for path in sorted((scratch / "blocks").glob("*")):
    if path.suffix:
        continue
    header = path.with_suffix(".log").read_text()
    data = path.read_bytes()
    if len(data.splitlines()) != 64 or "elapsed " not in header:
        raise ValueError(f"incomplete chain {path.name}")
    key = path.name.split("_")[0]
    archives.setdefault(key, []).append((path.name, header, data))
for key, streams in archives.items():
    with ZipFile(dest / (key+".zip"), "w", compression=ZIP_DEFLATED) as z:
        for name, header, data in streams:
            z.writestr(name, ("# "+header).encode() + data)

with ZipFile(output / "sums-batches.zip", "w", compression=ZIP_DEFLATED) as z:
    for path in sorted((scratch / "global").iterdir()):
        if path.suffix:
            continue
        key = path.name.split("_")[0]
        group = "full" if key in ("2300","3000","4000","6000") else "blocks"
        log = (scratch / group / (path.name+".log")).read_bytes()
        data = path.read_bytes()
        if len(data.splitlines()) != 16:
            raise ValueError(f"incomplete spatial-sum blocks {path.name}")
        z.writestr(path.name, b"# " + log + data)

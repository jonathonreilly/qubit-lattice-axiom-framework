"""Extend the two fixed path buffers for the requested side-ten winding loop."""
from pathlib import Path
import subprocess
import sys

here = Path(__file__).resolve().parent
scratch = Path(sys.argv[1])
source = (here.parent / "ym4d-gbn-guide/guide.cpp").read_text()
for old, new in [("std::array<int,8> edge", "std::array<int,10> edge"),
                 ("Q u[8],pre[9]", "Q u[10],pre[11]")]:
    if source.count(old) != 1:
        raise ValueError("unexpected row 2008 path layout")
    source = source.replace(old, new)
# The inherited command-line entry point is unused in this sampler.
entry = "int main(int argc,char** argv){"
if source.count(entry) != 1:
    raise ValueError("unexpected row 2008 entry point")
(scratch / "guide.hpp").write_text(source.split(entry)[0])
subprocess.run(["clang++", "-O3", "-std=c++17", "-I", str(scratch),
                str(here / "search.cpp"), "-o", str(scratch / "search")], check=True)

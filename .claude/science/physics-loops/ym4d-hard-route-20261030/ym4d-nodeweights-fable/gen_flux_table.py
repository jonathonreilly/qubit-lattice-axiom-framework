# Writes flux_table.h for bridges_flux.c from flux_tau.py (the table that flux_tau.py checks).
# Run: python3 -I gen_flux_table.py
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flux_tau import nb_tau
from graph import colour
rows = []
sel = []
for a in range(16):
    z = tuple((a >> k) & 1 for k in range(4))
    for i in range(4):
        if colour(z, i) in (0, 1):
            sel.append(1)
            r = []
            for (w, i2), t in nb_tau(z, i):
                r.append("{%d,%d,%d,%d,%d,%d}" % (w[0]-z[0], w[1]-z[1], w[2]-z[2], w[3]-z[3], i2, t))
            rows.append("{" + ",".join(r) + "}")
        else:
            sel.append(0)
            rows.append("{" + ",".join(["{0,0,0,0,0,0}"] * 6) + "}")
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "flux_table.h"), "w") as f:
    f.write("static const int SEL[64] = {" + ",".join(map(str, sel)) + "};\n")
    f.write("static const int NB[64][6][6] = {\n" + ",\n".join(rows) + "};\n")
print("written")

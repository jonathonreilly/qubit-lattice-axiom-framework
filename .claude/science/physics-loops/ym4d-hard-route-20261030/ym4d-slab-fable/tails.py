"""Tail losses 4 D sum_{x outside cube R} |mu_{D,n}(x)|^2 for a list of (D,n); also ball windows."""
import json, sys, time
import numpy as np
import schur
out = json.load(open("tails.json")) if len(sys.argv) > 1 and sys.argv[1] == "resume" else {}
cases = []
for D in (1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 16):
    for n in sorted({4 * D, 6 * D, 8 * D, 12 * D, 16 * D, 24 * D, 32 * D, 64, 96, 128}):
        if n < 4 * D or n > 128 or n < 8:
            continue
        cases.append((D, n))
t0 = time.time()
for (D, n) in cases:
    key = "%d,%d" % (D, n)
    if key in out:
        continue
    sigf, rhof, tot = schur.channels(D, n, chunk=2000)
    mu_k, mu_x = schur.mu_real_space(sigf, rhof)
    Rs = list(range(0, n // 2 + 1))
    cube = schur.tail_loss(D, n, mu_x, Rs, "cube")
    ball = schur.tail_loss(D, n, mu_x, Rs, "ball")
    out[key] = {"Tu": tot[0], "Tsig": tot[1], "mu2": tot[2], "neutral": tot[3],
                "cube": cube.tolist(), "ball": ball.tolist(),
                "mu_axis": (-mu_x.imag[:n // 2 + 1, 0, 0]).tolist()}
    print("D=%2d n=%3d H1=%.8f  4mu2=%.6f  cube tail R=D:%.6f R=2D:%.6f  [%.0fs]" % (
        D, n, tot[0] + tot[1] - tot[2] + tot[3], tot[2], cube[min(D, n // 2)], cube[min(2 * D, n // 2)], time.time() - t0), flush=True)
    json.dump(out, open("tails.json", "w"))

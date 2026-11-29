"""Pick chunk starts of the 48-point checkpoint for replay (fixed seed)."""
import random
import sys

count = 24**4
starts = list(range(0, count, 128))
rng = random.Random(20261129)
pick = sorted(set([0, starts[len(starts)//2], starts[-1]] + rng.sample(starts, int(sys.argv[1]))))
print(" ".join(f"--verify-chunk {s}" for s in pick))

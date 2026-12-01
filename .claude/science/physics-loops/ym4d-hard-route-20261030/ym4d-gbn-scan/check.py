"""Prepare the archived fit and first measured block for the C++ replay check."""
from pathlib import Path
import sys
import numpy as np

root=Path(__file__).resolve().parent/"data"
with np.load(root/"b230_L4_e04_train.npz") as train, np.load(root/"b230_L4_e04_test.npz") as test:
    np.savetxt(sys.argv[1],np.r_[train["a"],train["v"],test["held"][0,0]],fmt="%.17g")

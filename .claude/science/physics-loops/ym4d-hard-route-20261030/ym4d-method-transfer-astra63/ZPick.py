import ZEven as Be
import ZFix as Bo
import numpy as np
def choices(M):
 A=M.homogeneous()
 for k in ["012 divZ", "012 divT","012 tdiv","012 t","012 divT divZ","012 divT tdiv","012 divT divZ tdiv","012 divZ tdiv"]:
  B=M.combine({s:A[s] for s in k.split() if s in A})
  print(k,B.shape[0],np.linalg.matrix_rank(B))
if __name__=='__main__':
 choices(Be)
 choices(Bo)

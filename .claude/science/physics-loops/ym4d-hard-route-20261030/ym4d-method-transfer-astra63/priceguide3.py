from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from priceguide2 import *
model(.2033,.74,39,.8245,1)
for i in range(2,25):
 print(i,ret(0,i),ret(2,i),col(2,i),min(ret(2,i),ret(1,i)))
print('R 39',col(0,39))
print('spot',spot(1,2),value(1,2))

from extract import *
d=S.parent/'dl'
for f,n in [('spontaneous-magnetization-quantum-heisenberg-ferromagnet.pdf','Hferro.txt'),('irrationality-exponent-of-pi.pdf','pi.txt')]:
 extract(d/f/f,n)

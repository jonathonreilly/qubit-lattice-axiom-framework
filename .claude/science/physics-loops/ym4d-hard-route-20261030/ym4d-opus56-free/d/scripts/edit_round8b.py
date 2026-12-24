import os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new')
def rep(f,old,new,cnt=1):
    p=os.path.join(D,f); s=open(p).read()
    assert s.count(old)==cnt,(f,s.count(old),old[:70])
    open(p,'w').write(s.replace(old,new))
rep('sec8.md',"The bounds of the O(4) papers that I know lose a factor exp(C (beta log beta)^{1/2}) in the scale, which is too much there. Not done.",
"The stiffness iteration of the O(4) paper loses a factor exp(C (beta log beta)^{1/2}) in the scale, which is too much there. Its block transformation is sharp (at every depth the running coupling is known within a factor 2), but it is carried out for the partition function without charges; one would have to repeat it with a rotated line. Not done.")
print('ok')

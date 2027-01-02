from smallflips import *
def classify(t):
 bounds=[(min(x[i] for x,j in t),max(x[i]+int(i==j)for x,j in t))for i in range(4)]
 return tuple(x for x,y in bounds),tuple(y-x for x,y in bounds)
def desc(t):return (word(t),classify(t))
if __name__=='__main__':
 D=defaultdict(list)
 for t,m in paths(root,6):
  if t[-1]!=root or t[1]==t[-2] or not m:continue
  a,b=classify(m);r,s=classify(t)
  D[m].append((key(t),desc(t),desc(sorted(m)),t))
 print(Counter((len(m),classify(m)[1],len(v))for m,v in D.items()))
 for m,v in D.items():
  if len(m)==8 and (len(v)==8 or classify(m)[0]==(0,0,0,0)):
   print('mark',tag(sorted(m)),len(v))
   for i,j,k,t in v:
    print(j,'walk',tag(t))
 print(Counter((i,len(m),j[1][1],j[1]==k[1]) for m,v in D.items()for i,j,k,t in v))

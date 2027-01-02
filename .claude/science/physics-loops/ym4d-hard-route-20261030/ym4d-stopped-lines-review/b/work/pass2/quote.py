# usage: quote.py file line phrase [before after] : print context of a phrase in one line of a file
import sys,io
f,l,p=sys.argv[1],int(sys.argv[2]),sys.argv[3]
b=int(sys.argv[4]) if len(sys.argv)>4 else 300
a=int(sys.argv[5]) if len(sys.argv)>5 else 300
s=io.open(f,encoding="utf-8").read().split("\n")[l-1]
i=s.find(p)
print("NOT FOUND" if i<0 else s[max(0,i-b):i+len(p)+a])

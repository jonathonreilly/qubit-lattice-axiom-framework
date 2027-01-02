def rep(fn,pairs):
    s=open(fn).read()
    for a,b in pairs:
        n=s.count(a)
        if n!=1: print(fn,'count',n,'for',a[:90]); continue
        s=s.replace(a,b)
    open(fn,'w').write(s)
rep('rest.md',[("Round 55 adds that the saving on a strip does not survive waiting (G:236).","And in a gapless control model the saving on a strip is lost after waiting (G:236).")])
rep('data1.py',[('" Round 55 bounded the saving on strips only ("+q("G",236,"Fixed support of the initial word fails to give the same slack after waiting in a gapless control.")+")."',
 '" A strict saving was proved only for readings of one time slice in one strip (SL54 (2)). "+q("G",236,"Fixed support of the initial word fails to give the same slack after waiting in a gapless control.")')])

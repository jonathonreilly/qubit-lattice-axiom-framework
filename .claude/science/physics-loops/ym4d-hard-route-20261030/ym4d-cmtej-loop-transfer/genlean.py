exec(open('family.py').read().split('best=None')[0])
def lit(a):
    items=sorted((k,v) for k,v in a.items() if v!=0)
    return '[' + ', '.join('(((%d:Int),(%d:Int),(%d:Int),(%d:Int)),%d,(%d:Int))'%(z[0],z[1],z[2],z[3],m,v) for (z,m),v in items) + ']'
print('def potB : List ((Int×Int×Int×Int)×Nat×Int) :=\n  '+lit(pot(1,0,0,0)))
print('def potI : List ((Int×Int×Int×Int)×Nat×Int) :=\n  '+lit(pot(7,1,1,0)))

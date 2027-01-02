import re
keys1=["onebox","shear","patch","label","j9","packets","adjoint","colour","memory","reverse","logheat","vacuum","zeros","twist","mc35","local","swap","hyper","overlap","as53","aw54","splits","fourarc"]
keys2=["assign","ma57","annulus","surface","noise","signed","shifted","residual","seams","tubes","walls","power","doubling","fullseed","dense","labels","purity","bj","tp142","ratios","stopped","inverse","holes","polar","packet2","endpoint","strong","cells","aniso","numth"]
s=open('data1.py').read()
rep1=[("(entry 25) and 134-135 (entry 38)","(entry «assign») and 134-135 (entry «fullseed»)"),("see entry 41.","see entry «purity»."),("RB143i/MS143i (entry 45)","RB143i/MS143i (entry «stopped»)"),("same reason (entry 41)","same reason (entry «purity»)"),("CI62/FR62 (entry 29)","CI62/FR62 (entry «noise»)"),("at round 142 (entry 41)","at round 142 (entry «purity»)"),("AS53 (entry 20)","AS53 (entry «as53»)"),("loss constant (entry 21)","loss constant (entry «aw54»)")]
for a,b in rep1:
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
assert not re.search(r'entr(y|ies) \d',s), re.findall(r'.{30}entr(?:y|ies) \d+.{10}',s)
n=0
def add(m):
    global n
    k=keys1[n]; n+=1
    return '\ne("%s",\n  '%k
s=s.replace('def e(title,','def e(key,title,').replace('dict(title=title','dict(key=key,title=title')
s=re.sub(r'\ne\((?=")',add,s)
assert n==len(keys1),n
open('data1.py','w').write(s)
s=open('data2.py').read()
rep2=[("(entries 38, 39)","(entries «fullseed», «dense»)"),("to round 165i (entry 25)","to round 165i (entry «ma57»)"),("see entries 31, 32, 33, 51","see entries «shifted», «residual», «seams», «endpoint»"),("The rate (entry 28)","The rate (entry «noise»)"),("Later made a power (entry 36)","Later made a power (entry «power»)"),("for the force (entry 51)","for the force (entry «endpoint»)"),("But see entry 37:","But see entry «doubling»:"),("(DL133, entry 38)","(DL133, entry «fullseed»)"),("finite labels (entry 40)","finite labels (entry «labels»)"),("continued as entry 44","continued as entry «ratios»"),("entries 24 and 38","entries «assign» and «fullseed»")]
for a,b in rep2:
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
assert not re.search(r'entr(y|ies) \d',s), re.findall(r'.{30}entr(?:y|ies) \d+.{10}',s)
n=0
def add2(m):
    global n
    k=keys2[n]; n+=1
    return '\ne("%s",\n  '%k
s=s.replace('def e(title,','def e(key,title,').replace('dict(title=title','dict(key=key,title=title')
s=re.sub(r'\ne\((?=")',add2,s)
assert n==len(keys2),n
open('data2.py','w').write(s)
print('ok',len(keys1),len(keys2))

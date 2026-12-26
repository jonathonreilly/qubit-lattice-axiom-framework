import sys
L='record/library/'
refs=[
('plan-A-astra63.md',[855,1001]),('plan-B-astra63.md',[712,856]),('plan-F-astra63.md',[537,640]),('plan-F-reopened-astra63.md',[367,588]),('plan-repair-F-fable.md',[237]),('plan-S-astra63.md',[413,438]),
('plan-2514-R-astra63.md',[454,552]),('plan-2514-T-astra63.md',[494,622]),('plan-2514-repair-T-fable.md',[216,353]),('plan-2514-S-plus-astra63.md',[887]),
('plan-2524-I-astra63.md',[155,293,351,393,469]),('plan-2524-D-astra63.md',[37,354,580]),('plan-2524-U-astra63.md',[488]),
('plan-2533-J-astra63.md',[435]),('plan-2533-H-astra63.md',[296,331,436]),('plan-2533-M-astra63.md',[227,239,368]),
('plan-2545-V-astra63.md',[314,377,435]),('plan-2545-K-astra63.md',[343,456]),('plan-2545-S-astra63.md',[327,410]),
('plan-2553-A-astra63.md',[299,312,412,414]),('plan-2558-I-astra63.md',[528,603]),('plan-2558-J-astra63.md',[591,654]),
('plan-2564-S-astra63.md',[350,374,443,530]),
('plan-2569-E-astra63.md',[9,282,304,430,432]),('plan-2569-P-astra63.md',[11,393,403,605,607,645]),
('plan-2579-L-astra63.md',[554,563,644]),('plan-2583-R-astra63.md',[685,982,1259,1666]),
('next-plan-2569-astra63.md',[64,235,408,525]),('next-plan-2514-astra63.md',[78]),
]
w=int(sys.argv[1]) if len(sys.argv)>1 else 150
for f,ls in refs:
    try: T=open(L+f).read().split('\n')
    except Exception as e: print('MISSING',f,e); continue
    for n in ls:
        print('%s:%d| %s'%(f,n,T[n-1][:w].strip()))

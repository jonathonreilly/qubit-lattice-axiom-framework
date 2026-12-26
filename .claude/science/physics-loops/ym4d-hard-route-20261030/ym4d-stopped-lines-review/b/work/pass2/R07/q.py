import re,io,sys
lib='record/library/'; snap='record/ym4d-exercise-1208/committee-snapshot/'
B='record/ym4d-fresh-attack-astra63/build.md'; T='record/ym4d-method-transfer-astra63/transfer.md'
items=[
(lib+'cmteh-signedsusc-opus.md','fraction $\\log\\beta/(400c\\beta)\\to0$'),
(lib+'cmteh-wallfloor-astra62.md','signed condition (13)'),
(B,'Theorem 201 (bounded spread of the bare Wilson parameters)'),
(lib+'cmteh-wardnorm-opus.md','E_j(v,Y)'),
(lib+'cmteh-windowstep-astra62.md','negative integrated magnetic covariance of the two seam currents at fixed'),
(lib+'cmteh-windowstep-astra62.md','upper decay rate'),
(lib+'cmteh-checkmixture-astra62.md','any normalization'),
(lib+'cmteg-exit-opus.md','any normalization'),
(lib+'cmteh-checkmixture-astra62.md','has a different quantifier'),
(snap+'J-opus/report.md','class-supremum stiffness (Theorem K, checked)'),
(snap+'N-opus/report.md','Typical-field forms meet Theorem K'),
(lib+'cmteg-shortstep-fable.md','equivalently'),
(lib+'cmteh-checkwallcharge-astra62.md','equivalently'),
(lib+'cmteh-checkwallcharge-astra62.md','two implementations'),
(lib+'cmteg-shortstep-fable.md','two implementations'),
(lib+'cmtej-flux-average.md','Bounds loops by the deficit'),
('record/committee-Y/opus/report.md','I did not read Borgs and Seiler'),
(snap+'I-opus/index.md','reconvene with the corrected consumer'),
(snap+'dispatch-queue.md','arguably triggered'),
(lib+'cmtel-october-anchor.md','unsupplied input'),
(T,'In particular this supplies **(TC)**'),
(T,'been externally checked'),
(lib+'cmtei-checkthermalport-opus.md','not in the gap chain'),
(lib+'cmtei-checkthermalport-opus.md','gap chain'),
(lib+'cmtei-checkblocktest-opus.md','supremum b_m on'),
(snap+'J-opus/report.md','axial Gaussian lift'),
(lib+'cmtei-checkformL-astra62.md','Providing the row-2045 open-index sewing'),
(lib+'cmtei-littools-luna.md','No SU(2) inequality'),
(lib+'cmtei-littools-luna.md','116 (1988)'),
(lib+'cmtei-scalereach-astra62.md','one small chart'),
(lib+'cmtei-scalereach-astra62.md','small chart'),
(snap+'codex-K/brief-neutral-seed.txt','putative universal neutral seed'),
(T,'No inequality of the form (195)'),
(T,'I have no bound on the indicated exterior weight'),
(lib+'cmtei-checkformL-astra62.md','hanging the '),
(lib+'cmtei-littools-luna.md','Ultraviolet stability through constructive'),
(lib+'cmteg-shortstep-fable.md','a class not constructed here'),
('review.md','were settled in rows 2453 and 2456'),
('review.md','false at small coupling as stated'),
('review.md','false on boxes with a short time side'),
('review.md','Row 2274 is itself a second check of 2245'),
('review.md','neither proved nor refuted'),
]
for p,q in items:
    try: L=io.open(p,encoding='utf-8',errors='replace').read().split('\n')
    except Exception as e: print('MISSING',p); continue
    out=[]
    qq=q.replace('**','')
    for i,l in enumerate(L,1):
        ll=l.replace('**','')
        k=ll.find(qq)
        if k>=0: out.append('L%d: ...%s...'%(i,ll[max(0,k-90):k+len(qq)+110]))
    # two-line joins
    if not out:
        for i in range(len(L)-1):
            j=(L[i].strip()+' '+L[i+1].strip()).replace('**','')
            k=j.find(qq)
            if k>=0: out.append('L%d-%d(join): ...%s...'%(i+1,i+2,j[max(0,k-90):k+len(qq)+110]))
    print(p.split('/')[-1],'|',q[:60],'=>',(' || '.join(out[:3]) if out else 'NOT FOUND')); print()

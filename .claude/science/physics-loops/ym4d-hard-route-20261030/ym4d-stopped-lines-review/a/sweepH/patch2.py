def rep(fn,pairs):
    s=open(fn).read()
    for a,b in pairs:
        n=s.count(a)
        if n!=1: print(fn,'count',n,'for',a[:80]); continue
        s=s.replace(a,b)
    open(fn,'w').write(s)
rep('data1.py',[
 ('"Rounds 25-27, 52, 105-109. timeline25.md, tensor106.md (IC106), RU105, CF106."',
  '"Rounds 25-27, 52, 104-109. timeline25.md, offset104.md (OS104), tensor104.md (OW104), row105.md (RE105), wrap105.md (RU105), tensor106.md (IC106), critic106.md (CF106)."'),
 ('+". On the way','+". On the way') if False else
 ('q("P",354,"In two successive full-column colors, control the relative transverse data at the second placement after the first changes the actual staple fields."),',
  'q("P",354,"In two successive full-column colors, control the relative transverse data at the second placement after the first changes the actual staple fields.")+" Before that, in round 104: "+q("S",486,"bound the crossing probability for every cell union in OW104 (4) below by a fixed fraction of its smaller mass")+".",'),
 ('"The calibration lies at short distance: beta_m >= c m, far off asymptotic freedom (FA:572-592). There the theory looks like free photons."',
  '"The calibration lies at short distance: beta_m >= c m, far off asymptotic freedom (FA:572-592). There the theory looks like free photons. Later cell calibrations (WC104, MC106) have the same defect (S:404-406, 460-462)."'),
])
rep('data2.py',[
 ('"Rounds 67-99, 117i-129i. Settled by uniform129i.md (UC129i)."',
  '"Rounds 67-104, 117i-129i. Settled by uniform129i.md (UC129i). The attempts with a shared noisy field are entry «noisefield»."'),
 ('"Rounds 97-99. CG98, PR98, DG98, SB98, OL98, BR98, EH98, OC99, NL99."',
  '"Rounds 97-99. capture97c.md (CP97c), tiles97c.md (LC97c), common97c.md (CM97c), mixed97c.md (MS97c), and CG98, PR98, DG98, SB98, OL98, BR98, EH98, OC99, NL99. Listed open as connected-seams, local-seams, signed-seams, retained-exchange (S:772-787)."'),
 ('"Rounds 1, 55-60, 72. strong.md, ST55 (beta<50/243), CO57 (0.42), OA60 (0.72), HC72."',
  '"Rounds 1, 55-60, 72, 103. strong.md, ST55 (beta < 50/243), CO57 (0.42), OA60 (0.72), HC72, tensor103.md (TL103, beta <= 4/5)."'),
 ('"The record holds a larger range (0.816)."',
  '"The last step reached beta <= 0.8 for all states and all waits (TL103 (1)-(2), F/tensor103.md:5-19). "+q("S",506,"A perfect enumeration with the scalar charges of TL103 §6 still fails by $\\\\beta=0.813$.")+" The record holds a slightly larger range (0.816)."'),
 ('"Rounds 112-131. Files in P/gap--slow-sectors.md."',
  '"Rounds 112-131; earlier forms in round 56 (SW56, OP56, WA56, WT56; L/history/gap-through-ar60.md:976-996). Results in S:1-390."'),
])

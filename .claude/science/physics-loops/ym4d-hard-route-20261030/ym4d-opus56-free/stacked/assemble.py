import os
P='work/parts/'
rd=lambda f: open(P+f).read() if os.path.exists(P+f) else ''
s=''.join(rd(f).rstrip()+"\n\n" for f in ('00_head.md','10_check.md','20_theorems.md','30_proofA.md','40_proofB.md','45_proofEG.md','47_proofJ.md','48_proofK.md','50_rest.md'))
s=s.replace('@HOSTILE@',rd('60_hostile.md').strip() or '(to be written)').replace('@S1@\n',rd('s1.txt'))
s+="## 12. Log\n\n"+rd('70_log.md').rstrip()+"\n\n"+rd('99_result.md').strip()+"\n"
open('attack.md','w').write(s)

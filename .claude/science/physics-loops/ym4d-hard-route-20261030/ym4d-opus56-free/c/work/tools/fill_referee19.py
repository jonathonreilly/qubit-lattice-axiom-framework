# new LABEL and REFEREES blocks after the full reading by referee 19 (run once from work/)
import re
p='build/fill.txt'; s=open(p,encoding='utf-8').read()
def setblock(s,k,v):
    i=s.index("@@@"+k+"\n"); j=s.find("@@@",i+3); j=len(s) if j<0 else j
    return s[:i]+"@@@"+k+"\n"+v+"\n"+s[j:]
s=setblock(s,"LABEL","PROVED (complete argument written here). Every part was read line by line by several fresh hostile referees (subagents): the main text four times, Appendix A once, Appendix B four times (B.9 twice), Appendix C four times (versions 6, 7, 8 and 9) and its central parts three times more; at the end one more referee read the whole file from the beginning and went through every proof in this section twice. None found a fatal error or a gap in a proof, and all their points are taken in. No human expert has read any of it. A reader who wants to check one step first should take Lemma A.4 with Proposition A.5.")
s=setblock(s,"REFEREES","Fresh hostile referees (subagents) read every part: the main text four times, Appendix A once, Appendix B four times (B.9 twice), Appendix C four times and its central parts three times more; at the end one more referee read the whole file from the beginning and went through every proof twice. None found a fatal error or a gap in a proof; all their points are taken in (list at the end of section 18). What the last one found was in this summary, not in a proof: it claimed Theorems 4 and 5 for every volume, while they need longitudinal sides that are multiples of a fixed length. That is corrected above.")
open(p,'w',encoding='utf-8').write(s); print("ok")

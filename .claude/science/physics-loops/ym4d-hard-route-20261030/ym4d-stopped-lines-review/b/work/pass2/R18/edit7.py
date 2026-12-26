# corrections found after opening review.md; exact single replacements only
import sys
p='work/pass2/R18.md'
s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    n=s.count(a)
    if n!=1:
        print('COUNT',n,'for',a[:80]); sys.exit(1)
    s=s.replace(a,b)
rep('Status: written note by note; sections "Inventory table", "Candidates", "Near misses" and "Table check" are at the end.',
    'Status: finished. The inventory table stands in the section on row 2021. "Lines stopped or turned down", "Candidates", "Near misses" and "Table check" are at the end. Two table rows of the section on 2019 were corrected after I had opened `review.md`; they say so.')
rep('| DONE, row 2061 (`gap-scalelock-astra62.md`): from the cited estimates the reference length stays between fixed multiples of L^K; moving parameters suffice for the consumers |',
    '| DONE for the release\'s own running coupling, row 2061 (`gap-scalelock-astra62.md` L254): lock and ratio hold "at every late cutoff"; moving parameters suffice for the consumers. Not done for the coupling of the weak chain: it "remains open at its identification with a Wilson measurement" (L254; this clause added after opening `review.md`, section N3) |')
rep('`cmteu-campaign.md` L81 "Listed restatement; pays the electric half at most". No scale-doubling inequality was ever written down, here or later |',
    '`cmteu-campaign.md` L81 "Listed restatement; pays the electric half at most". **Corrected after opening `review.md` (its row for 2019):** a doubling map for one twist ratio u was written later, row 2431 (`cmtew-crux-fable-5-2.md` L236): u goes to [(1 - rho^4)/(1 + rho^4)]^4, rho = (1 - u)/(1 + u), if all sector purities equal 1; its single steps hold (check 2434, `cmtew-crux-fable-5-2-check.md` L50-L51). '
    'It is not usable alone: "a theorem needs lower bounds on the purities P_+ and P_v on the intermediate shapes, that is the neutral trace in every magnetic sector". By my reading it uses nothing of the group but a central element of order two, so it is not the "extra non-abelian inequality" (L259) the note asks for. I found none |')
rep('(i) Over-scope use was common before row 2036 and is rare after it: in the later notes I found only items 3, 10, 13, 20 and 21.',
    '(i) Over-scope use was common before row 2036 and is rare after it: in the notes written after it I found only items 3, 13 (its second source), 20 and 21, and a repeat of item 14 in row 2431. Item 10 dates from the same day, before the pass.')
open(p,'w',encoding='utf-8').write(s)
print('ok',len(s.splitlines()))

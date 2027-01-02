import sys
p='work/pass2/R18.md'
s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    n=s.count(a)
    if n!=1:
        print('COUNT',n,'for',a[:90]); sys.exit(1)
    s=s.replace(a,b)
rep('Items 2, 7, 8 and 9 concern rows that are not mine but rest on an inventory entry of this batch.',
    'Items 2, 4, 7, 8 and 9 concern rows that are not mine but rest on an inventory entry of this batch.')
rep('are the lower five-SE ends of a LOWER test whose threshold is 1, for one fixed frame (L101-L107)',
    'are the lower five-SE ends of a LOWER test whose threshold is 1 (L15, L23), for one fixed frame (L101-L107)')
rep('The later row on 2029-2191 (L693) says that W6 "was tested later ... where its uniform form fails"; the check of that test limits it to',
    'The later row on 2029-2191 (L693) says "They were tested later: W6 in 2391/2406, where its uniform form fails"; the check of that test limits it to')
rep('for the release\'s own coupling (`gap-scalelock-astra62.md` L254; the review says so itself in N3).',
    'for the release\'s own coupling (`gap-scalelock-astra62.md` L254; the review says so itself in N3, and adds that row 2456 claims the rest, author only).')
rep('the review has since re-derived the theorem of row 2055 itself (its Item 4 and test T7), so the first proposal is settled.',
    'the review has since re-derived the theorem of row 2055 (test T7) and done the U(1) half (test T5); for the SU(2) half it knows no tool (Item 4). By test T7 the input (F) should itself fail at late cutoffs (argued there), so I see nothing owed.')
rep('**Rows I agree with, after comparison:** 1927/1929 (K2-TWIN used within its scope), 1947-1952, 1953-1960 (the list of exceptions is the one of check 2023, W10), 1967-1990, 2029-2191 apart from point 8, 2033-2056, 2392/2407 and 2393/2412, 2396/2415 and 2397/2416.',
    '**Rows that lean on an inventory entry and stay within its scope, as far as I compared them:** 1927/1929 (G3), 1947/1950 and 1948/1952 (G5), 1953/1958 and 1959/1960 (W10; check 2026 L94 adds "other tangents" and "local auxiliary variables" to the exceptions listed there), 1967/1983 to 1990 (L4), 2033 to 2056, 2375/2386 to 2395/2414, 2392/2407 and 2393/2412, 2396/2415 and 2397/2416. '
    'I did not compare the other rows of the table.')
open(p,'w',encoding='utf-8').write(s)
print('ok',len(s.splitlines()))

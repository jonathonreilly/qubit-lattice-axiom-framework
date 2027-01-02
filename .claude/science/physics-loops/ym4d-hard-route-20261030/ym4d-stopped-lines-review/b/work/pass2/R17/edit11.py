import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a))
    s = s.replace(a, b)
rep('(F) forces every neutral level above 2.39/b, that is 6.0√σ, while the lightest mass is 3.78√σ (section 9). So (F) fails there also without any bad end slice.',
    '(F) forces every neutral level above 2.39/b, that is at least 6.0√σ, while the lightest measured mass is 3.78√σ (section 9). So (F) fails at those lengths whatever test T7 says.')
rep('`review.md:184` (table of stops for a bad reason, "Change of plan, withdrawn later")',
    '`review.md:184` (section 1.4, "Stops that were wrong in form", entry "Change of plan, withdrawn later")')
open(p, 'w', encoding='utf-8').write(s)
print('ok', len(s))

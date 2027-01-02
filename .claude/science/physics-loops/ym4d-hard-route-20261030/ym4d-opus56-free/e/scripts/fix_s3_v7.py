import io,sys
p='work/section3-v7.md'
s=io.open(p,encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old)
    if n!=cnt: sys.exit('expected %d, found %d: %r'%(cnt,n,old[:90]))
    s=s.replace(old,new)
rep('So the left side of Corollary 1 is at most eta for large R, and eta is arbitrary. QED','So with eta = eps_L/e the left side of Corollary 1 is at most eps_L/e for large R. QED')
rep('''| the public theory is made from this record | Comparators/Existence/Solution.lean, line 60 |
''','''| the public theory is made from this record | Comparators/Existence/Solution.lean, line 60 |
| the two-point function used in the crux below is a limit of Wilson lattice expectation values at two points, first in the lattice spacing, then in the volume, and it is the mean over the vacuum sectors | public theorem: YangMills/FiniteVolume.lean, line 40 (fixedPeriod); Existence.lean, line 27 (pointwise); CorrelationHierarchy.lean, line 135 (mixture) |
''')
rep('''*The crux in this form.* The infinite-volume limit of the construction is a mixture of vacuum sectors, and its two-point function S'(t) is the limit of the functions of the periodic boxes. By Corollary 5 the
mass gap (in at least half of the sectors) follows from one inequality for one number:
''','''*The crux in this form.* The infinite-volume limit of the construction is a mixture of vacuum sectors. Let S'(t) be its two-point function of T_{0j} at Euclidean time distance t. By Corollary 5 a mass gap in at least half
of the sectors follows from one inequality for one number:
''')
rep('''> **(VT-crux)** For one infinite-volume limit of the construction there is one distance t_0 >= 1 with S'(t_0) <= (c/2) t_0^{-8a}, where S' is the two-point function of T_{0j} at Euclidean time distance t_0.
''','''> **(VT-crux)** For one infinite-volume limit of the construction there is one distance t_0 >= 1 with S'(t_0) <= (c/2) t_0^{-8a}.
''')
rep('''*What a finite computation could do (ARGUED).* S'(t_0) is a limit of lattice expectation values. If all sectors have a common gap m''','''*What a finite computation could do (ARGUED).* If all sectors have a common gap m''')
io.open(p,'w',encoding='utf-8').write(s)

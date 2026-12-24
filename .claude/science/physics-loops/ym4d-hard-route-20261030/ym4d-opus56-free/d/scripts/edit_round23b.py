import io
P='work/new/'
def rd(f): return io.open(P+f,encoding='utf-8').read()
def wr(f,s): io.open(P+f,'w',encoding='utf-8').write(s)
def sub(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:80])
    return s.replace(a,b)
s=rd('sec0.md')
a="Sections 1 to 6 contain the statements and proofs, Section 7 the referee log, Section 8 the failed and blocked lines, Section 9 what is weak."
b="""*Where to start reading.* Theorem 1 (Section 1) and Theorem 2 (Section 2) are self-contained and elementary. The line that keeps one physical size fixed, with constants free of the cutoff, is: B.1 (what is taken from the release; a mistake in this transcription would be the most serious one in this file), Theorem 7 (Sections 5.2 and 5.3), Theorem 8 (B.2 to B.9), and B.11 to B.14 for the continuum limit. Theorems 3, 4 and 6 with Appendix A do not depend on that line, nor it on them.

"""+a
s=sub(s,a,b)
wr('sec0.md',s)
print('ok')

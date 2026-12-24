import io
p="work/pass2/R18.md"
s=io.open(p,encoding='utf-8').read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:90])
    s=s.replace(a,b)
rep("every half-side cube contains a complete four-link erasure (L160)","every half-side cube contains a complete four-link erasure (L164)")
rep("which is a vanishing physical length (L166-L176)","which is a vanishing physical length (L166-L174)")
rep("the check adds that the range is infinite-dimensional and that E[R | readings] has mean exactly the purity, so that use is the seed again.",
    "the check adds that the common range has infinite rank (L71) and that E[R | readings] has mean exactly the purity (L84), so that use is the seed again.")
rep("But every step holds in 5D SU(2) at weak coupling (the check, section 6), where no gap is expected. So marks alone cannot give a gap.",
    "But the marks are nonzero in 5D too (check L88, L110), and by my own reading the local construction and the union bounds go through there at any fixed large beta, where no gap is expected. So marks alone cannot give a gap.")
rep("**(b) The rank sign (10) of `redo-2022-8.md` L179-L185 (inventory K8, G1; row 2396, check 2415).**","**(b) The rank sign (10) of `redo-2022-8.md` L177-L183 (inventory K8, G1; row 2396, check 2415).**")
rep("the bound \"must hold at every retained rank\" (L185)","the bound \"must hold at every retained rank\" (L183)")
rep("a negative average \"at one rank would reject (1) for that cube\" (L185)","a negative average \"at one rank would reject (1) for that cube\" (L183)")
io.open(p,'w',encoding='utf-8').write(s)
print("ok")

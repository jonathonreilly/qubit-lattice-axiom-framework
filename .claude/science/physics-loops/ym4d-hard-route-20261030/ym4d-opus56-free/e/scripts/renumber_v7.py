import io,sys
def edit(p,pairs):
    s=io.open(p,encoding='utf-8').read()
    for old,new in pairs:
        n=s.count(old)
        if n!=1: sys.exit('%s: found %d times: %r'%(p,n,old[:100]))
        s=s.replace(old,new)
    io.open(p,'w',encoding='utf-8').write(s)
edit('work/v6-part1.md',[('| App. A | A version of the bootstrap','| 10 | A version of the bootstrap')])
edit('work/section3-v7.md',[
('version of Appendix A, which uses translations only.','version of section 10, which uses translations only.'),
('''Almost every vacuum sector has a gap if the pressure of the Wilson theory at low temperature T, divided by T^4, tends to zero in a lower logarithmic mean over T. The condition contains nothing but partition functions
   of the original lattices.''','''Almost every vacuum sector has a gap if the pressure of the Wilson theory at low temperature T, divided by T^4, tends to zero in a lower logarithmic mean over T (precise form: (BN.1), (BN.2)). The condition contains nothing but
   partition functions of the original lattices.'''),
('''(b) BS. In a gapless sector the logarithm''','''(b) BS, under the coarse extra bound (BS.1). In a gapless sector the logarithm'''),
('''(c) BT to CF. A gap follows if''','''(c) BT to CF, under a compactness hypothesis at fixed period. A gap follows if'''),
])
edit('work/v6-appA.md',[('## Appendix A. A version that uses translations only (PROVED; superseded by section 3)','## 10. A version that uses translations only (PROVED; superseded by section 3)')])
edit('work/v6-part10-11.md',[
('## 10. Referee reports and second pass','## 11. Referee reports and second pass'),
('## 11. What is weak or unchecked, and the next step','## 12. What is weak or unchecked, and the next step'),
('on the first version of section 3, now Appendix A.**','on the first version of section 3, now section 10.**'),
])
print('ok')

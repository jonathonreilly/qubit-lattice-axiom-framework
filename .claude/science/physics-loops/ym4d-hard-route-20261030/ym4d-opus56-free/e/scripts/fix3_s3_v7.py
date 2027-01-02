import io,sys
def edit(p,pairs):
    s=io.open(p,encoding='utf-8').read()
    for old,new in pairs:
        n=s.count(old)
        if n!=1: sys.exit('%s: found %d times: %r'%(p,n,old[:100]))
        s=s.replace(old,new)
    io.open(p,'w',encoding='utf-8').write(s)
edit('work/section3-v7.md',[
('''4. The record continues from AQ to GD (another 11,000 lines, unrefereed; I read AR to AU, BC, BD, the end of GC and GD, the headings and the checkpoint file). Under further assumptions it derives what a gapless alternative must look like on long windows of
   scales: either a limit with divergent normalisation or a four-dimensional conformal theory with a stress tensor. Its own verdict is that nothing in the reconstruction excludes either.
''','''4. The record continues from AQ to GD (another 11,000 lines, unrefereed; I read AR to AY, BC, BD, BN to BR, the end of GC and GD, parts of BS to CF, the headings and the checkpoint file). Under further assumptions it derives what a gapless alternative must look
   like on long windows of scales: either a limit with divergent normalisation or a four-dimensional conformal theory with a stress tensor. Its own verdict is that nothing in the reconstruction excludes either.
5. *Three more criteria in the same run that FINISH.md does not report* (its author's marks; not refereed; I read the statements and checked only the proof of (AV.1)).
   (a) AV, AX and BN to BR. Almost every vacuum sector has a gap if the pressure of the Wilson theory at low temperature T, divided by T^4, tends to zero in a lower logarithmic mean over T. The condition contains nothing but partition functions
   of the original lattices. Its core is an exact inequality at finite cutoff. Let T be the normalised transfer operator, let the spatial torus consist of n equal cells with even sides, and let A_i be operators on the links strictly inside one cell with
   sum_i A_i A_i* <= 1. Then ( sum_i Tr(T^{L-r} A_i* T^r A_i)/Tr T^L )^n <= Tr T^r/Tr T^L. I went through its proof (reflections in vertex planes) and found no failing step.
   (b) BS. In a gapless sector the logarithm of the number of states with energy density up to K v^4 is at least c v^3 per unit volume, already among the states with zero momentum and trivial electric character, for most scales v.
   (c) BT to CF. A gap follows if a certain conditional mutual information between one plaquette and the links at distance L is o((a/L)^3). For distances 1 << L/a <= beta^theta the run proves that it is exactly of the order (a/L)^3.
   The constants in (a) to (c) inherit the very small constants of AQ. Like (VT-crux), these are statements that hold if there is a gap, and none of them is proved for Yang-Mills.
'''),
])
edit('work/v6-part10-11.md',[
('''1. Register Theorem AQ of run 2467 in FINISH.md, with this check. Then have the later parts of that run refereed, first the ones on the entropy and on a single plaquette (BI-BL, DS-DV), because they connect the criterion
   with lattice quantities.
''','''1. Register Theorem AQ of run 2467 in FINISH.md, with this check. Then have the later parts of that run refereed, first the pressure criterion (AV-AX and BN-BR), because it is stated with the partition functions of the
   original lattices, then BS-CF (section 3.5, remark 5).
'''),
])
edit('work/v6-part6-9.md',[
('''sections A-C, E, I, J, N.1, W, X, AL to AU, BC, BD, the end of GC and GD, the headings of the rest, and CHECKPOINT.md of the same run;
''','''sections A-C, E, I, J, N.1, W, X, AL to AY, BC, BD, BN to BR, parts of BS to CF, the end of GC and GD, the headings of the rest, and CHECKPOINT.md of the same run;
'''),
])
print('ok')

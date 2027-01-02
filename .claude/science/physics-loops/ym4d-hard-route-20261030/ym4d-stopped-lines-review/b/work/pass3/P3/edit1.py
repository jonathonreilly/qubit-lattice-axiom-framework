p="work/pass3/P3/report.md"
s=open(p,encoding="utf-8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60])
    s=s.replace(a,b)
rep("WRONG as stated, harmless. Sure: 85%","WRONG as stated, harmless. Sure: 92%")
rep("- It also contradicts section 1 of the review itself: L27-L30 say that Theorem T of row 1332 reads exactly such a rate, (A1) with C_U l^4 q^K, and gains nearly the power 3/2 of the true scale.",
"- It also contradicts section 1 of the review itself. The row calls (A1) of row 1332 \"the same estimate\". (A1) is eps_K <= C_U l^4 q^K (`gap-shrink-box-fable.md` L155), that is p = 4. With the expected q = L^(-2) (delta = 2) it lets l grow up to d_A^(1/2), so the box up to d_A^(3/2). That is the power 3/2 of L27.")
rep("- One point to add: at exactly w = 11/(6 pi)",
"- The larger slack of row 2573 (any power below 2, L30) does not open the torus either: it needs w > pi/(2 p kappa) with p < 2, so more than 11/(12 pi), and that is the height at which torus zeros are expected (S19).\n- One point to add: at exactly w = 11/(6 pi)")
rep("- T9: whole table; 10^(6.6 x 10^11).",
"- T6: the one number for Z_2 (n = 2, beta = 0.45): own heat bath -99.4 +- 0.9 (cold start) and -96.4 +- 1.6 (hot start) against -99.2 +- 0.4 (`z2_check.py`).\n- T8: F(2), F(3), F(4) = -0.21994, -0.50965, -0.79146 from an own one-loop determinant (`t8_gauss2.py`), equal to the raw output used. First table, s = 2, own Monte Carlo (`t8_mc2.c`, `t8_mc2.out`): c = -0.914(2), -0.996(3), -1.086(6) at b = 4, 8, 24, against -0.910(5), -1.004(8), -1.10(4); it extrapolates to about -1.13, in line with 1.140.\n- T9: whole table; 10^(6.6 x 10^11).")
open(p,"w",encoding="utf-8").write(s)

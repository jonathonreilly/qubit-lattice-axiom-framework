p = "work/pass3/P5/report.md"
s = open(p, encoding="utf-8").read()
a = s.index("2. The comparison is used at more places")
b = s.index("## What was read, and what was not")
new = """2. The comparison is used at more places than the three named. With changes: (158) L3534; an improved form at fixed h, L4451-4475; cubes instead of slices, L7500; (469) L8767, with (1+s)^3 in place of 1+s;
   polynomial bounds in further parameters, L12026 and L12210; products with extra factors, L15354-15356. As a quoted result: L9599, L9616, L11602. I looked at these places only for the hypotheses of the
   comparison (log m = O(X), X <= C m^{80}, separation, moments): as far as stated there they are met, and (1+s)^3 needs only higher fixed moments. I did not check the arguments around them, in particular
   not (463)-(468).
3. (483) uses the comparison only through (458)-(459) -> (460) -> (461) L8606, which enters at L9066 and L9107. The other input of (483) from XLVI-XLIX, (463)-(468) and (470)-(482), rests on estimates for one state and on
   the response statements, not on the two-copy comparison (L8991 says so for XLIX); (469) does use it but is not used for (483). A fault in (463)-(468) would also bring down (483); I did not check them.

"""
s = s[:a] + new + s[b:]
s = s.replace("L8640-9031 (only for the use of the comparison), L9031-9238 (as context, not checked).",
              "L8640-9031, L9031-9238, L9585-9620, L11596-11606, L12000-12036, L12196-12214, L15330-15362 (only for the use of the comparison, not checked).")
open(p, "w", encoding="utf-8").write(s)

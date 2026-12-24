p = "work/pass3/P5/report.md"
s = open(p, encoding="utf-8").read()
a = s.index("2. The comparison is used at more places")
b = s.index("## What was read, and what was not")
new = """2. The comparison is used at more places than the three named: (158) L3534; an improved form at fixed h, L4451-4475; L7500; (469) L8767 with (1+s)^3 in place of 1+s; the proof of (459) again
   at L9599, L9616, L11602, L12008-12032, L12210, L15354-15355. I looked at each of these places only for the hypotheses of the comparison (log m = O(X), X <= C m^{80}, separation, moments): as far as
   stated there they are met. The change to (1+s)^3 needs only higher fixed moments. I did not check the arguments around them, in particular not (463)-(468).
3. (483) uses the comparison only through (458)-(459) -> (460) -> (461) L8606, which enters at L9066 and L9107. XLVI-XLIX, also below (483), use estimates for one state and the readings (409)-(410), not the two-copy
   comparison (L8991 says so for XLIX).

"""
s = s[:a] + new + s[b:]
s = s.replace("L8640-8790 (only for the use of the comparison), L9031-9238 (as context, not checked).",
              "L8640-9031 (only for the use of the comparison), L9031-9238 (as context, not checked).")
open(p, "w", encoding="utf-8").write(s)

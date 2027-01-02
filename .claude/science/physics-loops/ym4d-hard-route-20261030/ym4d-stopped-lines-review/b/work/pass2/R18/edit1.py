import io
p="work/pass2/R18.md"
s=io.open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80])
    s=s.replace(a,b)
rep("| Not taken up under these names (search: fat cube, fat domain, admissible class, typical exterior, whole block; rows after 2036). Fixed coupling |",
    "| Fat domains, admissible classes, intact blocks: not found (search: fat cube, fat domain, admissible class, intact block, whole-block). Typical exteriors: `gap-exercise-fable-2128.md` L52 (\"The typical exterior passes where the worst one fails\"), then the annealed rows below. Fixed coupling |")
rep("| Path sum: the same rows 2135-2138. Weighted drift: not found (search: weighted drift, Lyapunov, drift condition) |",
    "| Path sum: the same rows 2135-2138. Drift: rows 2033, 2039 (F:2118, F:2124) prove a link-local three-slice drift theorem, author only; its Wilson input at the calibrated couplings is open and \"has the content of the crux\" (F:2118); GUIDE 2042 undecided |")
rep("| L86 (F9) | \"Keep the lack of a validated map and comparison as the missing input.\" | Not taken up |",
    "| L86 (F9) | \"Keep the lack of a validated map and comparison as the missing input.\" | Not found (search: validated map, computer-assisted fixed point, fixed-point theorem or map for the block or RG step). No map is named |")
rep("| Not found (search: hereditary, Weitz, tree recursion, ratio contraction). No recursion is written down; group-blind and fixed coupling |",
    "| No recursion found (search: hereditary, Weitz, tree recursion, ratio contraction). Literature row 2153 (F:2242): \"no source gives a uniform zero-free neighbourhood of a positive Wilson-coupling segment beyond the cluster-expansion domain\". Group-blind and fixed coupling |")
rep("| Calibrated block: 2390/2405. Direct bound: 2375/2386, first unproved step the signed bound deciding u - 2C_pi. The constraint family for the two-pin moment: not found |",
    "| Two-pin moments: 2375 put disconnected pins at every displacement into the system and a vector outside the window survives (`redo-b8-bgsd.md` L13); 2390 bounds them by a score inequality (`redo-2022-2.md` L70-L79). Calibrated block: fails at beta 2, open at 4 and 8. Stronger spatial SD systems: open. UV or fixed box |")
rep("| Not found (search: weighted Bochner, measure weight). Fixed coupling, group-blind |",
    "| Not found for the layer (search: Bochner, measure weight). Row 2040 has a \"Super-Bochner\" bound for one invariant bridge, beta <= 19/50, unchecked. Fixed coupling |")
rep("| Not found (search: enlarged space, auxiliary slices, range one). UV |",
    "| No return found (search: enlarged space, auxiliary slices, range-one representation, local auxiliary); `gap-effkp-astra62.md` L34 covers one local auxiliary form for the exit only. UV |")
rep("| Not found as a search for such a condition (search: matched marginal, constructed law, 1962, 1963) |",
    "| No such condition was looked for (search: matched marginal, constructed law, rows 1962, 1963); the obstruction itself is used in scope (`gap-crux-skeleton-combined.md` L1001) |")
rep("**Over-broad uses it lists itself:** L97-L117",
    """**What the registry did with it.** `test-registry-2022.md` L42-L68 (row 2374) listed every S5 family as owed. Check 2388 struck F1, F2, F3, F5, F9, F10, F11 and F12 from the owed list (`test-registry-2022-check.md`, "Headings the corrected tests do
not leave owed"). For F5, F9, F11 and F12 its reason is that no proof had been rejected by the false sentence, for example "The class stays open because the hypothesis is missing" (F12). So these four were never tried after the correction. They were
not refuted either. None of them names an inequality, so none can be started as it stands.

**Over-broad uses it lists itself:** L97-L117""")
io.open(p,'w',encoding='utf-8').write(s)
print("ok")

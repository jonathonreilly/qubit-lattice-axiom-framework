import io
p="work/pass2/R18.md"
s=io.open(p,encoding='utf-8').read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:90])
    s=s.replace(a,b)
rep("four later briefs still say \"must avoid\" (table of stops, 21); UV","four later briefs still say \"must avoid\" (table of stops, 20); UV")
rep("| STEP-1: rows 2029-2057, conditional. (VIR-band): never resumed after 1949 as a proof attempt | Yes, but both are the signed order-one step of the seed |",
    "| STEP-1: rows 2029-2057, conditional. (VIR-band): no direct attempt found after row 1949 (search: VIR-band, VIR_K). Relatives came much later: (ACT) of row 2572 is \"EQUIVALENT to a seed at every coupling of the range\" (check 2573, F:2681); line R-2583 (rows 2583-2586, 2589) asks for a bound on the speed of the occupied levels, open | Yes, but both are the signed order-one step of the seed |")
rep("| Not redone. \"Descent\" was tried in the campaign (`cmteu-campaign.md` L87, row 2350), check 2352 \"NOT CERTIFIED\" | Yes, but it is the order-one step of the seed. Near misses (d) |",
    "| Not redone in this form. \"Descent\" became the campaign's choice (`cmteu-campaign.md` L87, L104, row 2350); check 2352 \"NOT CERTIFIED\" (F:2443). `next-plan-2583-astra63-check.md` L164 compares it with line R-2583: \"opposite direction\" | Yes, but it is the order-one step of the seed. Near misses (d) |")
rep("| Rows 2534, 2535: the finite-box seed at large N contains the gap | Yes. Near misses (e) |",
    "| Rows 2534, 2535: the finite-box seed at large N contains the gap (by hand, not checked by another model) | Yes. Near misses (e) |")
a=s.index("| 21 | S5 (F12), G1 |"); b=s.index("| 22 | W10, W6 |")
s=s[:a]+s[b:]
rep("| 22 | W10, W6 |","| 21 | W10, W6 |")
rep("in the later notes I found only items 3, 10, 13, 20, 21 and 22. Later planning notes","in the later notes I found only items 3, 10, 13, 20 and 21. Later planning notes")
rep("(ii) Of the 22 items, thirteen do not bear on the limit at all (fixed coupling or ultraviolet: 1, 3, 4, 6, 8-13, 17, 20, 22). (iii) The items that do bear on it (2, 5, 7, 14, 15, 16, 18, 19, 21) were",
    "(ii) Of the 21 items, thirteen do not bear on the limit at all (fixed coupling or ultraviolet: 1, 3, 4, 6, 8-13, 17, 20, 21). (iii) The eight items that do bear on it (2, 5, 7, 14, 15, 16, 18, 19) were")
rep("(iv) The only one where a PROVED tool on the calibrated trajectory at physical size was left lying is item 16.",
    """(iv) The only one where a PROVED tool on the calibrated trajectory at physical size was left lying is item 16.

**Of the same kind, without citing an inventory entry:** `cmteu-campaign.md` L81 (row 2350, class M4) sets aside twist and vortex free energies and decimation as "Listed restatement; pays the electric half at most" and adds "Rows 778-799, 1025-1029 not opened." The verdict itself has
support in checked later rows (2239, 2263, 2264, 2292), so I see no loss; but the old rows were not consulted.""")
io.open(p,'w',encoding='utf-8').write(s)
print("ok",len(s.split('\n')))

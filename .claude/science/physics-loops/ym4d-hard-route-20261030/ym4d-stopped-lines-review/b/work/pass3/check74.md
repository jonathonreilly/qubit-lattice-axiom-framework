# Check of (74) of row 2459, with the recursion (43) to (52)

File: `record/ym4d-two-slab-astra63/solution.md` (author: an OpenAI model). Reader: Claude Opus 5.6, the author of `review.md`. One reader, one pass, by reading and re-deriving. Nothing was compiled or computed.
24 December 2026.

**Why.** (117) of the same file (L2363-2371) was checked by three readers from three other providers (rows 2460, 2461, 2462), each "given (74)". None of them went through (74) and the recursion under it: `check-2459-b1-fable.md`
L13 and L17 ("which I did not read in full"), `check-2459-b1-grok.md` L5 ("Inputs not re-proved"), `check-2459-b1-settle-carbon.md` L146 ("CITED").

**Read.** L190-263, L265-286, L858-1063, L1092-1217, L1583-1716, L1746-1763, L1825-1851, L1955-2024. The statement for a single source site with extra pins is L1755-1759, the density bound L1761, the form with uniforms in place of
tags L1841-1845.

**Result: no gap found**, given the inputs listed at the end.

## What (74) says
One blocking step h -> h-1. U is the fine field, V' the coarse one. Condition on V' on any set of coarse bonds. Then, in the mean over the actual values of these pins, a set A of fine bonds is independent of everything (fine bonds D,
unpinned coarse bonds) at distance s, up to C Vol exp(-b^(-C) s) in total variation. The one-site form has no factor Vol and allows extra pins on fine sites.

## Steps, each re-derived

1. **Forest gauge** (L1601). The site gauge is the identity at the coarse centres, so the block kernel is unchanged by it (it transforms by the gauge restricted to the centres). The fine density is gauge invariant. So the tree values
   are independent Haar given the rest. Holds.
2. **Small fields and the predictor** (L1603). An average over H^o(1) nonnegative prices bounds each of them by H^o(1) times the average. The identity is a competitor in both minimisations. So frames, connectors and predictor lie within
   H^o(1) xi of the identity in the axial gauge. Holds.
3. **Linear form (75)** (L1605-1616). For the quadratic score, reversing a path changes the sign, so the averages a_x add up to zero and the pinned minimiser is eta_x = a_0 - a_x. The excess of the score is at least H^(-o(1)) times the
   squared error (pairs with the centre). An error xi^3 in the score gives xi^(3/2) in the minimiser. Holds.
4. **Coercivity (76), (77)** (L1618-1629). For a gradient d phi the frame is phi_x - phi_0 and every connector is the difference of phi at the two centres. On a box, v is a gradient up to curls. A link inside a cell is then bounded by
   curls, a link between two cells by the coarse value and curls. Only finite boxes are used, so no global obstruction enters. Holds.
5. **Gaussian comparison (78), (79)** (L1632-1666). In the variables Dx the drift is monotone with constant lambda/2, because the ball penalties have scalar weights per ball. This gives 2 L_F |D(q-q')| / lambda. (79): coupling to the
   outside decays like e^(-v_0 (R - rho)) at depth rho, the weight like e^(-alpha rho), and there are at most C R^4 variables. The change of the law at the centre is a tilt by a linear function on a ball of radius H^(1/2). Holds.
6. **Marks and (81)** (L1668-1686). A violation of (80) needs a fine plaquette or a noise above H^(1/4)/sqrt b nearby, because the predictor and the comparison along tree paths cost only a factor H^o(1). By (13) such a plaquette costs
   H^(1/2 - o(1)) in the exponent, a coarse one above H^(1/2)/sqrt b costs H^(1 - o(1)). Each witness serves H^o(1) sites. Each copy has the true law when the pins are averaged. Holds.
7. **Bad region and (47)** (L1688-1692, L1132-1152). For fixed Y all constraints are local with range H^o(1), so the four crossed configurations are feasible. If (48) held for a subset of Y, both groups would meet one component of the bad
   region, which is excluded. Then every term of (26) decays, with rate 1/H^o(1) and a prefactor polynomial in b. For a good site the same argument with one copy gives a change of log g of o(R^-10), because every mark is farther than D_1.
   Holds.
8. **One-site test** (L1696-1710). Within 8R of a good site all coarse bonds are pinned and small, so one gauge, constant on cells, makes all links H^C/sqrt b. In that region the support is exactly the product of the balls (80), since
   the resulting plaquettes, O(H^(1/2)/sqrt b), stay below the threshold t^-2, which is of order H/sqrt b. The density is the Gaussian (82) up to o(R^-10): the errors are H^C b^(-1/2) from the action and H^C b^(-1/4) from (75). Then (79) with
   R = H^2 gives a variation far below R^-10. Holds.
9. **Recursion (49), (50)** (L1154-1180). (49) follows from splitting both laws into their normalised common part and a rest of mass d_TV. A bond at distance between R and 2R from the source set E is good, because at most one component lies
   within 2R of the source and it was absorbed in E. For farther bonds (47) applies with separation at least l_i - R. Holds.
10. **Counting (51), (52) and the end** (L1182-1217, L1712-1716). The sets chosen along a branch are disjoint, since a component is pinned after it has been used. The sum of the branch weights with exp((T - C_2 D_1 K')/R) is at most one, by
    induction. If T - C_2 D_1 K' < s/4 then K' >= c s/D_1, and this event costs C Vol exp(-c s/D_1), because log D_1 = O(log b) is much smaller than H^(1/3). In the conditional case one stops at distance 10R from the target, so that all
    tested sites have their 8R neighbourhood pinned. The passage from two copies to one uses that the copies are independent given the pins. Holds.
11. **One source site, extra pins** (L1755-1759). With the source site added to the tree the count starts at that site, so the factor Vol drops out. Step 8 allowed common interior pins, step 7 arbitrary feasible common pins. Holds.
12. **Density bound** (L1761). Tags are summed out first, then H^o(1) noise factors change by at most e^(C b) each. Holds.
13. **Uniforms in place of tags** (L1843-1845). The weight stays a product of local factors, now positive. On a good ball the predictors do not depend on the uniforms. Holds.

## Inputs, and who read them
- (13)-(16): re-proved by Carbon (row 2464, `check-2459-a-carbon.md` L31), checked by Fable (row 2460, `check-2459-a-fable.md` L33, L203-207).
- (18), (19), the repair lemma, (20)-(27), (30): Carbon (`check-2459-a-carbon.md` L58-68).
- (37), the expansion of the action: Fable and Carbon (rows 2460, 2464), as part of (29).
- The facts about the block maps (finite range, independent random inputs, gauge covariance): `check-2459-a-carbon.md` L26-29, read from the Lean source, not compiled.
- The hypotheses "represented SU(2) history" and schedule S: not checked here. For the November release see check A of section 1.5 of `review.md`.

## What follows for (117)
(74) -> (91), (92), (95), (96) -> (117) has now been read at every step by at least one reader who is not from the author's provider: (74) here; (91), (92) by Fable and Grok; (95), (96) by Fable (`check-2459-b1-fable.md` L74-80); (117) by Fable, Grok
and Carbon. Fable and I are both Anthropic models.

## Limits
One reader. Constants and exponents were followed only as far as the orders in b, H and R. I did not re-prove the inputs above. The result is conditional on the hypotheses of the file. It says nothing about the gap: it concerns finer
fields given the next coarser field, not the decay of the coarse field itself.

# Sheet 3: running of the wall stiffness past every power of beta

Output folder: `work/pass2/attack/item3/`

Setting. SU(2) Wilson action with bare coefficient b on a slab of height s over a periodic spatial cube of side s, both walls flat. H_b(s) is the second derivative of -log Z in the total holonomy put
on one wall. Source: `record/library/cmtel-wallrunning.md` (row 2312), its check `cmtel-checkwallrunning-opus.md` (row 2317), and `cmtek-crossover-openai.md` (row 2298).

Proved on file: H_beta(p) - H_beta(r) = g_1 log(r/p) + O(1) between p = beta^(1/30) and about r = beta^(1/15), with g_1 = 11/(3 pi^2).

Proposed step. Prove inequality (9) of row 2312: with s = ceil(exp(sqrt(beta))), the derivative I_s(b) = dH_b(s)/db - 1 satisfies I_s(b) >= -C (1 + log s)^2 / b^2 for every b in [beta, s^16].
By (10) of the same note this extends the logarithmic fall of the stiffness to s = exp(sqrt(beta)), past every power of beta.

Claimed use. Control of the running of one observable over a range no fixed-order expansion on file reaches, as a first piece of a controlled descent from the cutoff to the physical scale.

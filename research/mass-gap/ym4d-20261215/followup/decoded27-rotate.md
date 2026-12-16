# Intrinsic fractional full-field and neutral isotropic marks (KT27R)

R27, 16 December 2026 UTC, same-lineage addition to KT27. Removes the prior pressure/folding premise from the **fractional** full and neutral signed-action mark estimates; weaker than SR22.1 full attenuation. No rotation of a general compressed decoder sector.

Use actual uncompressed PT20.1 on all periodic sides >=4, homogeneous beta>0 and orientation cube fugacities a_c in [0,1]. Let S and D be any deterministic sets of distinct faces and cubes. Let S_i,D_i consist of those containing axis i, i=0,1,2,3. Every face appears twice, every cube thrice. Read i as time. KT27.4 for G=I, with remaining spatial multiplier unchanged by these marks, gives in the SAME normalized full Q,

    E_Q[1_(D_i bad) exp(2theta beta sum_(S_i) h_f^b)]
      <= prod_(c in D_i) a_c * (1-2theta)^(-3|S_i|/2),  0<=theta<1/2.

Each rotated path trace is precisely the same probability-Haar/bit partition before marks. Fourfold Holder on factors 1_(D_i bad) exp(theta beta sum_(S_i) h/2), using indicator idempotence and double face coverage, gives

    E_Q[1_(D bad) exp(theta beta sum_S h_f^b)]
      <= (prod_(c in D) a_c^(3/4)) (1-2theta)^(-3|S|/4). (KT27R.1)

No independent axis samples; the 3/4 fugacity powers and fractional attenuation are the paid Holder costs. At beta>1 take theta=(1-1/beta)/2. The transported cube identity and triangle/Jensen of F20.1--2 give at least alpha=6-3sqrt3 action per bad cube; at most four incidences per face. Take S the union of their boundaries, |S|<=6|D|. Then

    Q(all D bad) <= prod_(c in D) a_c^(3/4) *
                    [beta^(9/2) exp(-alpha(beta-1)/8)]^|D|. (KT27R.2)

With v=beta^(9/2) exp(-alpha(beta-1)/8), the rooted connected K-subset count <=14^(2(K-1)) gives root long-component probability <=(14²v)^K. Mixed horizontal-root components have at least two horizontal edges; summing all complete connected supports >=K therefore retains eta^(3/2), integrable against d eta/eta. Choose fixed K large enough at any fixed exponential box scale. Stationary fixed-cutoff limits use actual trace projection; no uniform mixing. F20.4 separated sources now cost p_K=C(K+1)^4 beta^(9/2) exp(-alpha(beta-1)/2), since their combined action >=alpha l on <=6l distinct faces. Thinning and nearest-closed winding half-error geometry unchanged. At K=floor(beta^(1/4)) F20.8's functional bound C N[exp(-c beta^(5/4))+exp(-c n beta^(1/4))] follows with smaller constants. FF20.1's all-block pinch thus has the same conclusion conditional on PT20.1 and deterministic F20 geometry, no H17/S19 pressure premise. This does not choose the individual zero block's top or prove within-zero spatial weak mark bounds.

For ordinary Wilson omit bits, same proof D empty:

    E_W exp(theta beta sum_S h) <= (1-2theta)^(-3|S|/4). (KT27R.3)

For flat-neutral original-time-0 Wilson, use the exact positive mixture of eight electric twists with equal reference preweights; Z_neutral>=Z_W/8. Signed action h includes the applicable center signs. For each twist sigma and axis i, choose coordinate cut representatives of its closed binary class. A change of representative is a Haar-preserving central link relabeling, preserving every effective signed action including marks. Every twist involving i is now a flat-sign unitary U on the closing crossing; remaining tangential twist orientations are independent of i-time, hence a single repeated positive spatial multiplier M_sigma_rem. Weaken only S_i faces to q beta, q>0; KT27.2 on actual rotated gauge-projected kinetic crossing and fixed multiplier gives 0<=B_j<=q^(-3|S_i at j|/2) B. Closing flat U has norm one, commutes with all central crossed convolutions and the flat-invariant tangential multiplier. Common-period Schatten Holder bounds the actual marked signed numerator by

    |Tr(product_j B_j U)| <= q^(-3|S_i|/2) Tr B^P_i
                           = q^(-3|S_i|/2) Z_sigma_rem(beta).

Here the last trace has **all original uniform couplings**, not the inhomogeneous marked model. Uniform twists can be removed successively by A19.4's elementary norm-one seam trace argument: read each remaining incident axis while tangential twists repeat in its spatial multiplier; |Tr B^P U|<=Tr B^P, positive B. This yields Z_sigma_rem(beta)<=Z_W, no pressure estimate. We do NOT compare arbitrary normalized fixed twist paths to ordinary, or claim a rotated twist remains all-electric. Average the eight marked numerators with true reference preweights and divide by Z_neutral, obtaining

    E_neutral exp(2theta beta sum_(S_i) h_signed) <= 8(1-2theta)^(-3|S_i|/2).

Fourfold Holder on those functions of the SAME neutral mixture now yields

    E_neutral exp(theta beta sum_S h_signed) <= 8(1-2theta)^(-3|S|/4). (KT27R.4)

The factor 8 is OUTSIDE the full marked face power. AN26's multiple independent seams in the window gaps collapse to one by its exact central relabeling; all window marks preserved, so same estimate. AB24/AC24 fractional mark trace roots can use theta<1/2 from this rather than folding; factor 8 disappears in roots. Other good-run proofs AG26/HC26/AE26/CP26 that specifically use theta=1/2 must retune to e.g. 1/4; all fixed positive mark exponents shrink but stay positive. No claim to have rechecked their full proofs or removed other assumptions.

Source records as KT27 (distinct OpenAI and Alpöge primary/mirror limitations). The fractional shared multiplicity calculation uses actual common normalized path, not a number-theoretic theorem. Independent full copies add log moment costs and require separate preparations. KT27 massless/cap controls remain; no physical gap or matched construction, no general group result. Same-lineage finite diagnostic decoded27-rotate.py tests incidence, common-measure Holder and noncommuting marked seam trace. Next: actual individual compressed spatial-weak estimates and collective heat, not arbitrary rotation of G.

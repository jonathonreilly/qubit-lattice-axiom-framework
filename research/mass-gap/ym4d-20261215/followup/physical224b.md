# PS224b. Keeping the distances in the exterior estimate

27 December 2026 UTC. Same-family working extension of [PS224](physical224.md) on exactly its inputs. Independent review is open. Write
$$
 R=\lfloor\beta^{1/(2a)}\rfloor,\quad h=\lfloor R^\eta\rfloor,\quad
 \epsilon\asymp R^{-a},\quad v=\epsilon\sqrt R,\quad \rho=Rv,\quad q=4-a .
$$
In PS224 (1) replace $R^{-3/16}$ by $R^{-\delta}$, and in (3), (6) replace $R^{-33/16}$ by $R^{-q}$. Use the large-chart argument on $R^{x_0}\le t\le R$. Here $\delta$ denotes the saving, separate from the fixed cutoff fraction in PS224.

| Choice | $1/(2a)$ | $a$ | $\eta$ | $x_0$ | $\delta$ |
| --- | --- | --- | --- | --- | --- |
| Keep the two distances in the tail | $19/73$ | $73/38$ | $6/19$ | $5/6$ | $1/4$ |
| Also sum one inner term first and use near-point norms | $21/80$ | $40/21$ | $8/21$ | $6/7$ | $4/21$ |
| Keep one quadratic intact during projection | $4/15$ | $15/8$ | $1/2$ | $3/4$ | $3/8$ |

The spectral, information and ordered scalar consequences in PS224 §6 hold at the respective $R$, with their same additional hypotheses. Here are the changes to the proof.

**Start of §2.** Use $d_0=\lfloor R^{1/2}\rfloor$ in the initial block comparison. The transfer per block costs $O_p(\epsilon R d_0^2)=O_p(\sqrt{d_0})$, giving the first link bound $w=R^{-(a-3/4)}$ including the remainder $\epsilon^2R^2$. From $B=Rw$ repeat the rough step three times at this $w$. In powers of $R^{-1}$ the exponent of $B$ increases by $a-7/4$ each time up to the exponent of $w$, by the displayed step in PS224 §2 and its dyadic transfer. Thus $B=R^{-1/2}$ is allowed since $4(a-7/4)\ge1/2$. The segment estimate restores $v$ and three more rough steps give (2). The same argument at $B=v$ bounds **each** sum for one fixed shift, orientation, equation term and selected color in the expansion of $N_i$ by $O_p(v)$. The power inequality is applied to each such sum before adding them.

**Outer sum in §3, all choices.** Only for $N_{\rm far}$ keep the bound of [PS223a (7)](physical223a.md) at both sites in the coefficient part of $L_2$. Put
$$
 m_i=|w_i|\sqrt{1+|i-x|}\le C(h+|i-x|)^{-5/2}.
$$
We have $\sum m_i\le CR^{3/2}$ and $K*m(y)\le C(h+|y-x|)^{-3/2}$. Indeed at distance $s>2h$ the two balls of radius $s/2$ contribute at most $Cs^{-5/2}s+Cs^{-3}s^{3/2}$ and the outer dyadic shells sum geometrically. For $s\le2h$ split at $4h$ instead. Summing on each coordinate run gives $\sum_i m_iW_{ji}\le Ch^{-1/2}$. Since $g_i=O_p(\epsilon m_i)$ and $D_i^b g_j=O_p(\epsilon^2m_j W_{ji})$ in the selected color $b$, this term costs
$$
 O_p(\epsilon^3 R^{3/2} h^{-1/2})
$$
in place of $O_p(\epsilon^3 R^2/h)$. Its square root is $O(R^{-q})$. The other square root $\epsilon/\sqrt h$ has precisely order $R^{-q}$ since $2a+\eta/2=4$. For the averaged residual and change of tree retain the old term $\epsilon^3R^2/t=O(R^{-2q})$.

**Inner sum in §3.** The first choice allows the original bound because $3a>23/4$. For the second and third, separate the two parts of $D_\ell^d g'_j$ in $L'_2$. The derivative on $c_j$ costs $O_p(\epsilon v W_{j\ell})$ by (4) in its own selected color. With $g'_\ell=O_p(v^2T_\ell)$, (5) bounds this contribution by $O_p(\epsilon v^4R^2\log(2R))$. The other contribution equals
$$
 \sum_{\ell,i} g'_\ell w_i(D_\ell^d b_i)
             \left(\sum_j k_{ji}c_jF_j^d\right).
$$
The parentheses are exactly one of the separated sums of $N_i$ at the auxiliary cutoff on the same tree. Keep this $O_p(v)$ norm before applying Hölder. The remaining factors are independent of the index $j$. The arbitrary-color bound $D_\ell^d b_i=O_p(\epsilon W_{i\ell})$, $\sum_\ell T_\ell W_{i\ell}\le C\log(2R)$ and $\sum |w_i|\le CR$ give $O_p(\epsilon v^3R\log(2R))$. Both bounds are $o(R^{-2q})$. For all choices the unchanged inner terms satisfy
$$
 v^3R^2+\epsilon v^2R^2+\epsilon vR=O(R^{-q}),\qquad
 (v^4+v^6R^2)\log(2R)=o(R^{-2q}).
$$
This proves the modified (3). Two steps of the same smooth estimate in §4 suffice since $v\rho^2=O(R^{-2})$. In (6) the mixed errors $vt^{-3}+\epsilon t^{-4}$ are still $O(R^{-2}t^{-2})$.

**Projection in §5.** The first choice gives $\epsilon^2 h^4v=O(R^{-4})$ directly. For the second, at each point $i$ within $Ch$ of the mark use the first power inequality for $N_i$ at cutoff $r$ on the marked tree. Now $d_j\le C(h+|j-i|)$ for the local lengths and $\sum_j K(j-i)^2d_j\le Ch$. Use the original bounds with $H_j=O_p(v)$ for the other terms. Hence
$$
 N_i=O_p\left(Rv^2+\epsilon\rho+\epsilon\sqrt h+
                     v^2+\sqrt{\epsilon v^2R}\right)=O_p(R^{-12/7}).
$$
For near $i,j$ this gives
$$
 H_i=O_p(R^{-12/7}),\qquad D_i^bF_j^d-P_{ij}^{bd}=O_p(R^{-12/7})
$$
in every color. Indeed $t^{-2}\le R^{-12/7}$ handles both the compact average and removed pair. The direct generator mismatch costs $O_p(\epsilon\sqrt h)$ and the path contribution $O_p(\epsilon)$ by bounded path sums. All polynomial points of $B$ in (9) are within $Ch$ by coordinate peeling. Thus the representative of $\epsilon^2B$ after removing a constant costs $O_p(\epsilon^2h^4R^{-12/7})=O_p(R^{-4})$. No enlarged support enters this replacement.

For all three choices the near estimate in §5 still gives $N_{\rm near}=O_p(\epsilon)$. The discarded tail costs $O_p((t^{-2}+\epsilon)R^{-q})$, within $O_p(R^{-2}t^{-2})$. For the first two choices the cubic correction uses the original estimate since $a-2\eta+x_0\ge2$. The errors of (8) and (9) obey the same targets. Finally $R_0\asymp R^{a/2}$ in PS223a §9 gives the small-$t$ saving because $\min(a-2x_0,3a/4-x_0)\ge\delta$.

**Third choice, projection with one quadratic intact.** Use the original PS224 bounds $H_i=O_p(v)$ and $D_i^cF_j^d-P_{ij}^{cd}=O_p(v)$ near the mark. By [PS223 §4](physical223.md) the first-order quadratic $Q=Q_b$ in (9) is a bounded sum of terms
$$
 \sum_i\sum_{s\in\Gamma(i)} c_{is} F_i^u F_s^d,\qquad
 |c_{is}|\le CK(i-x),\quad |i-x|\le Ch,
$$
where the sum runs over local sites $i$ and, for each, a bounded list of coordinate segments or points $s$ of total length $O(h)$. The three colors $u,d,b$ are distinct by the cross product. Thus when treating $X^bQ$ the direct flat generator in $D_i^u X^b$ vanishes. Its error is $O_p(vt^{-3}+\epsilon t^{-2})$ by the direct mismatch and the same weighted path estimate as in §5. The cubic contribution consequently costs $O_p(\epsilon h^2(vt^{-2}+vt^{-3}+\epsilon t^{-2}))=O_p(R^{-2}t^{-2})$.

For $Q^2$, apply the identity just to $F_i^u$ keeping the second $Q$ intact. Terms $H_i^u F_s^d Q$ and $(D_i^u F_s^d)Q$ cost $O_p(h^2v)$ after summation since $Q=O_p(1)$ and $u\ne d$. In $F_s^d D_i^u Q$ now expand the second quadratic with indices $j,z$ and $z\in\Gamma(j)$. For either differentiated site $y=j,z$ use, suppressing color indices,
$$
 D_i F_y=P_{iy}-P(a_r^i,\delta_y)+O_p(vK(i-y)+\epsilon W_{yi}).
$$
This follows by splitting the direct and path terms as in PS224 §4. For $P_{iy}$ or $K(i-y)$ the absolute sum with the two coefficient arrays costs $O(h^2)$. Indeed $|P_{iy}|\le CK(i-y)$ by PS223 §2. Sum over $s$ at cost $O(h)$, then over $i$ using $K*K(y-x)\le C(1+|y-x|)^{-2}$. At $y=j$ this is summable against $K(j-x)$ and $z$ costs $O(h)$. At $y=z$ sum first on the segments at bounded cost and then over $j$ at cost $O(h)$. In the $P_{iy}$ term project the two untouched fields to their free mean plus $O_p(v)$ by PS224 §5. For the path term use $\sum_i K(i-x)W_{yi}\le C$, and for the removed pair use $\sum_i K(i-x)|P(a_r^i,\delta_y)|\le Ct^{-2}$ by Cauchy, translation invariance and $\|P\|_{2\to2}\le1$. In both cases the remaining $s,j,z$ sums cost $O(h^3)$.

Consequently $\epsilon^2Q^2$ has a representative equal to a constant plus
$$
 O_p(\epsilon^2 h^2 v+\epsilon^3 h^3+\epsilon^2 h^3t^{-2})
       =O_p(R^{-2}t^{-2}).
$$
The rest of $B$ in (9) has coefficient first norm $O(h^2)$, so its projected error with prefactor is $O_p(\epsilon^2 h^2v)$. This proves (10) also at the third choice.

The [exact power checks](physical224b.py) include these budgets and the original terms that miss them. They test arithmetic only. At the third choice $v^3R^2$ in the first inner coefficient and $\epsilon/\sqrt h$ in the outer estimate both have order $R^{-q}$. A further gain could come from summing the inner $H$ term before taking norms. The estimates do not reach logarithmic running or settle an interacting match, the unselected vacuum or its physical gap.

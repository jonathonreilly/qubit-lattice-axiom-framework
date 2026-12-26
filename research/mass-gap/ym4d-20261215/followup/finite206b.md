# FG206b. An extensive signed loss with a finite alphabet at each cutoff

26 December 2026 UTC. Working result for the actual isotropic four-dimensional pure SU(2) Wilson weight and the doubled-circle normalization in [SW205b](walls205b.md). This extends the group calculation of [the point comparison](point206b.md). The angular cells below are fixed independently of the volume and period at each cutoff. The loss occurs after averaging **all** records. It rules out an absolute estimate that would allow the following grouped readings. It makes no such claim for every ordering or for estimates retaining the sign.

## 1. Schedule and claim

Use $\beta\asymp\log m$, $s=mL$, $V=s^3$, $B\sim C_*m\log L$ even, $b=\lceil m\log(2m)\rceil$, $r=R\log(2m)$ and $h=c_0 e^{-r}/(\sqrt\beta b^{3/2})$ as in SW205b. The positive constants are fixed below. First take unbounded admissible sides at each sufficiently large fixed $m$. Write $Z_B$ for the period-$B$ integral with probability Haar and face cost $\beta(1-\operatorname{Tr}U_p/2)$. Keep both spatial halves, all temporal integrations and the original Perron divisor. For a partition of wall data let $\mathcal Y$ be the sum of square roots of the unnormalized $2B$ masses with the **same label** on both lifts.

Use the six-edge spatial stars of [SS206b §1](sign206b.md) at all spatial corners (first layer of each of three intervals). They have disjoint plaquette neighborhoods for the stated $b$. Group $d$ successive corners along direction one, dropping fewer than $d$ leftover corners on each such line. There are $M\asymp V/(d b^3)$ groups for large sides at fixed $d$. A group at one time contains $6d$ oriented spatial links. All faces touching them lie entirely on the walls, including those crossing the time seam.

Use a fine partition into cells of chord diameter $\le h$, paired under negation, with paired representatives. First display all wall cells, except that the list of $6d$ cells at each group and time is displayed modulo one simultaneous negation. This is a finite grouped partition. It keeps all relative signs. Choose a representative list for each pair of lists, identically on the two lifts. At these representatives and the other displayed links put
$$
 J_{gt}=\beta\sum_{p\in\mathcal P(g,t)}
                      \operatorname{Tr}U_p/2 ,
$$
where $\mathcal P(g,t)$ consists of the $6d$ temporal faces joining the group's links at $t$ to those at $t+1$, with periodic closure. Select $g$ if $|J_{gt}|\ge 2d\beta$ for **all** $t$. This does not depend on the chosen representatives of the sign orbits, with the underlying fine-cell representatives fixed. Reveal the remaining signs of unselected groups. Call the result the intermediate partition. Reveal all selected signs to reach the full fine display. The schedule is deterministic given the earlier labels. Trivial bits can pad a finished branch. The number of bits is still $O_{R,d}(VB/m)$ since the signs and relative signs use at most the original number of binary entries apart from fixed coding overhead. The grouped readings include products of signs. They need not be prefixes in a tree of individual raw-link readings.

Choose $d$ fixed so that $d\liminf_m\beta/\log m>2$. For any sufficiently large fixed $R$ the signed change obeys
$$
 \frac{2}{V}\log\frac{\mathcal Y_{\rm fine}}{\mathcal Y_{\rm int}}
 \ \le\ -\frac{c_d}{b^3}
       \exp[-C_d B(e^{-d\beta/2}+e^{-2d\beta})]
       + C_d B b^{-4}\exp[-c_d(1+r)B/b].                          \tag{1}
$$
In particular the sum of absolute log changes per spatial volume cannot have any common positive physical exponential rate for this schedule. At fixed $m$ the prefactor $b^{-3}$ is constant as $L\to\infty$, and $m e^{-d\beta/2}\to0$. The fine partition still approximates $Z_B$. Since $D_B=2\log Z_B-\log Z_{2B}\ge0$, there must be compensating positive contributions before the final sign stage.

## 2. A positive comparison at each selected record

Fix an intermediate record $z$ with selected set $S(z)$. For each selected group and time, integrate the spatial links in the chosen representative cells with Haar, introducing the missing sign as a separate sum. The spatial plaquettes are unchanged by this sign because at a star they contain two such edges. For a circle of length $l=B,2B$ the affected temporal factors, after summation over the signs of one selected group, are exactly
$$
 \prod_{t=0}^{l-1}(2e^{-6d\beta}\cosh J_{gt})\,
                 \left(1+\prod_{t=0}^{l-1}\tanh J_{gt}\right),       \tag{2}
$$
now using the actual representative-cell variables. Expand each exponential in the sign product. Only the empty and complete cycles have even incidence. This identity sums $2^l$ sign choices against the unrenormalized cell integrals. It does not tie signs at the two lifts. Contributions for distinct groups multiply.

Omit the parentheses in (2) at every selected group and call the resulting positive integrals $Y_0(z),W_0(z)$ at $B,2B$. With actual variables the change in $J_{gt}$ from its value at the cell representatives is at most $24d\beta h$. For large $m$ every selected interaction has magnitude at least $d\beta$ and the same sign on both lifts even at a seam. Thus for the true repeated mass,
$$
 W(z)\ge W_0(z)(1+w)^{|S(z)|},\qquad
                       w=\tanh(d\beta)^{2B}.                        \tag{3}
$$
This is why unselected groups had their signs read first. Merely approximating every plaquette by its representative in the action would cost order $\beta h B$ in log per group, much larger than $w$ at long periods.

For each fixed $z$,
$$
   e^{-\Delta_d}Y_0(z)\le\sqrt{W_0(z)}\le e^{\Delta_d}Y_0(z),\qquad
   \Delta_d=C_d VB b^{-4}e^{-c_d(1+r)B/b}.                            \tag{4}
$$
Here is the justification for applying [SW205b §3](walls205b.md) to the modified integrals. Once the representative lists are chosen, all restrictions are products of individual cells. Each extra log factor $\log\cosh J_{gt}$ depends only on $O_d(1)$ wall links and on at most two consecutive time layers. Its mixed variation in any two distinct links is $O_d((\beta+\beta^2)h^2)$ by the multilinear plaquette bound and $|(\log\cosh)'|,|(\log\cosh)''|\le1$. Here the bound on the derivatives is applied to the scalar function, and link differences can be interpolated along chords in the closed unit ball. Subtract its constant and single-link changes. A block meets $O_d(b)$ such terms since groups occupy successive corners and one time interval has length $\le2b$. The number of neighboring blocks is bounded by a constant depending only on $d$, and a step of this graph still changes the time interval by at most one. Total log residual incident to a block, including the unchanged crossing plaquettes, is at most
$$
 C_d[b^3\beta+b(\beta+\beta^2)]h^2
          \le C_d c_0^2(1+(1+\beta)/b^2)e^{-2r}.
$$
Choose $c_0$ small for fixed $d$, or increase the lower cutoff. The symmetric block influence majorant then has row sum at most $e^{-2r}/4$. The conditional probability comparison in SW205b (3) works with these same residuals, including after any further within-block restrictions. The graph distance between the lifts is at least $B/(2b)$. Refine one entire block at a time and sum the log costs. At point precision the modified factors lie entirely on displayed walls and repeat, so the doubled density is the square of the short one. **Freeze the selected set** during this refinement of a fixed record. This proves (4) without charging the number of subcells.

## 3. The common-period average

For any function $H$ of $S$,
$$
        \sum_z H(S(z))Y_0(z)=Z_B E_B H(S).                          \tag{5}
$$
Indeed start with the actual single-period integral (2). For each selected group flip the temporal seam link at each of its $d$ centers by the center element $-1$. This maps records bijectively, preserves the selected set and Haar, and changes the sign of all the $6d$ temporal half traces at that seam. No other face changes. In particular it preserves the cosh factor and negates that group's product of tanh factors. Average over all subsets of selected groups. This removes exactly those parentheses on the short circle. A common seam sign on the two lifts would preserve their product in (3).

By (3)–(5) and Jensen,
$$
 \log(\mathcal Y_{\rm int}/Z_B)
 \ge -\Delta_d+\tfrac12\log(1+w)\,E_B |S|.
$$
Also $\log(\mathcal Y_{\rm fine}/Z_B)\le\Delta_d$ by the same block comparison without the extra factors. For each group the short-circle probability of being selected is at least $(1-C_d e^{-d\beta/2})^B$. To see it, require the *actual* sum of the $6d$ temporal half traces at one time to be at least $3d$, at every time. This implies selection by the cell error. The one-step failure requires total plaquette deficit exceeding $3d$, hence exceeding $d$ in some spatial orientation. For each orientation the simultaneous half-coupling moment and the even-time Hölder argument are given in [the group estimate](point206b.md), taking $VB$ sufficiently large at each fixed cutoff. This lower bound uses neither independence across the groups nor independence in time. Sum over groups, use $\log(1+w)\ge w/2$ and $\log\tanh(d\beta)\ge-C e^{-2d\beta}$. This proves (1).

**Decision.** Retire absolute comparisons that allow such grouped stages. A proof might still use a specially chosen raw order, or keep enough of the common-period sign cancellation. The [ordinary one-row test](paths206b.md) has no negative covariance term and avoids these sign groups. Its physical decay is open. [Finite checks](finite206b.py) verify adaptive selection, seam cancellation and the extensive loss in finite angular boxes. This is a control of a proposed proof step, with no gap claim for either continuum problem.

# OE204. Consecutive eighth degrees with one lower degree anywhere

26 December 2026 UTC. OpenAI Codex. Working extension of [IE204](isolated204.md) at cce0721b5. Same pure four-dimensional Wilson model and notation, $s\ge10$ even, $V=s^3$, $n\ge2$, $\beta\ge2$. No independent check. We replace the symmetric fields in IE (3) by an ordered choice. Only one fourth or sixth degree is needed on the circle, regardless of the number of eighth degrees or their positions. This still leaves a term with no such cut.

## 1. Result on the signed heat

Use the enlarged list $\Phi$, the matrix $W$, the independent Gaussian end fields with the floor in IE §1, and $q=C\log^{7/2}(2\beta)/\beta$. Denote extraction by $L_{i,e}$ for $e=4,6,8$ and evaluation at one by $E_i$. Define
$$
 D_i^{(8)}=E_i-L_{i,4}-L_{i,6},\qquad
 D_i^{(10)}=D_i^{(8)}-L_{i,8}.
$$
For the single interpolation below let $U$ be the signed log of [HM204 §1](harmonics204.md), and set
$$
 B_{J,e}=\left(\prod_{i\in J} L_{i,e_i}\prod_{i\notin J} E_i\right)U,\qquad
 A_{J,e}=\left(\prod_{i\in J} L_{i,e_i}\prod_{i\notin J} D_i^{(10)}\right)U .
$$
Use $J\subseteq[n]$ with $l=|J|$ and $e\in\{4,6,8\}^J$. Call a selection anchored if it contains a four or six. For **every anchored selection**
$$
                 |\mathbb E B_{J,e}|\le C V [C q(n/l)^2]^l .          \tag{1}
$$
Consequently for large $\beta$, $k=\lceil n/\log\beta\rceil$,
$$
 \begin{split}
   \sum_{\rm anchored,\ l\ge k}|\mathbb E A_{J,e}|&\le C V e^{-n/2},\\
   K&=\mathbb E\prod_i D_i^{(8)} U
       +\sum_{\rm anchored,\ l< k}\mathbb E A_{J,e}
       +O(V e^{-n/2}) .                                             \tag{2}
 \end{split}
$$
Expectations refer to fields only. To see this from (1), expansion of the complementary remainders can only add labels, so each term stays anchored. A specified labeled superset of size $l$ appears at most $2^l$ times, and there are at most $3^l\binom nl$ of them. Sum the geometric upper as in [GM204 §3](gaussian204.md). All the unanchored selections together give exactly the first term of the second line. Each $D_i^{(a)}$ has the real Taylor formula with derivative $a$ and weight $(1-t)^{a-1}/(a-1)!$ by contact and parity. The physical answer at all marks one is exactly the unmodified Wilson $K$ at $n,2n,3n$.

## 2. A single choice of fields, without knowing the extracted degrees

Keep the base fields of IE §2 with factor $1-z_i^8$. We first describe additions for each **set** $S$ of intervals, independent of the degrees. For $|S|<2$ take no additions. For $|S|\ge2$, index its cuts cyclically, in positive time order. Cut at $S$. The resulting independent open pieces contain full Wilson steps everywhere inside, with the base end fields of their two bounding cuts at full strength. In this auxiliary computation the pieces are fixed as their adjacent marks vary. Write $P_i$ for the piece **ending** at cut $i$, so the next piece starts there. Each piece can consist of a single row.

Here are auxiliary laws on a linear list of distinct successive pieces. Construct them by placing pieces on the left of an already constructed suffix, starting with the last individual piece. To join $P_i$ on the left to such a suffix, let $X,Y$ be the two inner lists of square traces, $a$ the mean of $X$ in $P_i$ alone and $b$ the mean of $Y$ in the suffix as constructed. Set $p^-=(Q^{-1}h_i^-)_X$ as in IE and use the log addition
$$
        R_i(a,b)=-\alpha z_i^4(1-z_i^4)
                         [ b^t X + (a+p^-/2)^t Y] .                  \tag{3}
$$
Multiply the two probability laws by $K_{z_i}(x,y)\exp R_i(a,b)$ and normalize, using IE's notation for the temporal crossing. This finishes that stage. At $z_i=0$ the pieces on the two sides are independent. The right-hand field $h_i^+$ is already included in the suffix. The left-hand score $p^-$ is independent of the entire suffix. These facts are the reason for using the asymmetric coefficient one half.

To prescribe the addition at $i\in S$ on the circle, take $a$ from its own $P_i$ and compute $b$ by this linear rule on the list of **all other pieces**, starting at the piece after $i$ and stopping just before $P_i$. Call the resulting (3) $R_{i,S}$. Set it zero for $i\notin S$. Use zero also in the cases $|S|<2$ above. This finite construction has no self-consistency equations. It does not require specifying an anchor in advance.

Finally add to the base log weight at each step and each lift
$$
        \sum_{S\subseteq[n]}
         \left(\prod_{j\in S}(1-z_j^{12})\prod_{j\notin S}z_j^{12}\right)
                    R_{i,S}.                                        \tag{4}
$$
This specifies one interpolation for all extractions. It is a mathematical existence construction with an exponential subset count, not a proposed efficient estimator. At the corner for $B_{J,e}$, modulo $z_j^{10}$ for every $j\in J$ and at $z_j=1$ elsewhere, (4) uses just $S=J$. The powers 12 let us hold the set fixed through the required orders. These additions depend only on endpoint measurements of the path being weighted, with coefficients computed using other integrals. At the physical point every addition vanishes. At a zero cut the kernel is constant and the row weights repeat, so the log comparison vanishes. As in HM §2, contact follows first with all row fields arbitrary and then by substitution. Every function of a mark used as a field coefficient is even and its first possible nonconstant degree at zero is four. This follows recursively since it is true of the temporal kernel and of (3) at its own mark. In particular there is no contamination at degrees four and six. Positivity and compact integration give analyticity near the real cube at fixed fields. At fixed finite sizes the auxiliary means are bounded, the scores linear, and differentiating a normalized positive integral gives expectations of products of derivatives of log weights. Induction on the finite recursion bounds each fixed real derivative by a polynomial in the field norms with size-dependent coefficients. This suffices for field integrability, without a uniform analytic radius.

## 3. Eliminate the chain starting from the left

In the coefficient for $S=J$ we may freeze the base end fields at their value at each marked zero. The change is of order eight at that cut and multiplies contact of at least four, treating the actual row fields first as independent parameters. The prescribed additions (4) use the fixed auxiliary pieces throughout. Now extract all the lower degrees first by GM §3. Evaluate the field coefficients at zero in these variables. One obtains a cyclic trace with the corresponding norm-bounded projections, and the endpoint cross covariances of the intervening open chains.

These chains are exactly the linear constructions in §2. Indeed from any internal eighth-degree cut, the auxiliary suffix stops affecting its first marginal at the next lower-degree cut, whose crossing is constant and whose addition is zero. This follows by backwards induction from that break. If the next lower degree immediately precedes the starting piece in cyclic order, the prescribed list already ends at the break. Thus there is no dependence through another chain. The chains use disjoint end fields, even with one-row pieces. With just one lower cut the two ends of the single chain still have independent fields.

For a chain of $m$ pieces let $C$ be its covariance matrix from first to last row for the list $\Phi$, at all its remaining marks. Let $\bar C_r$ denote the field average of the analogous matrix of a single piece of $r$ rows. We claim for piece lengths $r_1,\ldots,r_m$
$$
      \mathbb E\left[\prod_{\rm internal\ i}L_{i,8}\right] C
             =\bar C_{r_1} W\bar C_{r_2} W\cdots W\bar C_{r_m}.        \tag{5}
$$
Here the extraction acts on $C$ before averaging. For $m=1$ this is the definition. Otherwise hold every mark of the suffix at arbitrary real values. The first crossing separates an independent left piece and this entire suffix at its mark zero. Everything in the suffix is independent of the left variables, including its own prescribed coefficients. Apply the normalized covariance expansion [IE (5)–(6)](isolated204.md) with coefficient zero on the left linear shift by the right score, and one half on the right shift by the left score. The nonlocal part is then
$$
             \frac{\alpha^2}{2}\sum_{p,q}
                (T_{pq}U_{pq}-c_p p_q^- U_{pq})
$$
in IE notation with the right readings on the whole suffix. Averaging over the left fields alone kills this expression. In fact $\mathbb E_{\rm left}(c_p p_q^-)=\mathbb E_{\rm left} T_{pq}$ by Gaussian integration by parts on the **single piece**, whose only field dependence is an ordinary linear tilt. No derivative acts on a prescribed addition at another crossing. The other part of IE (5) gives $\bar C_{r_1} W C_{\rm suffix}$ at the actual remaining marks, by (1) there. Thus we can extract the next eighth coefficient after this averaging. This proves (5) inductively.

Combining the independent chain averages in the trace, every piece contributes at most $q r_i^2$ in operator norm and each internal join at most $\|W\|\le C$. The dimensions are bounded by $C V$. There are $l$ pieces whose lengths sum to $n$, proving (1).

## 4. What fails on closing the last link

If all specified degrees are eight there is no lower-degree projection to produce an open chain. The omitted last link in the auxiliary list can then be a varying eighth-degree crossing. The suffix in (5) need no longer be independent of the left fields for the full cyclic law. Even with constant fields there are genuine second selections from the log, as in the two-state calculation in GM §4. An estimate of the first term in (2) cannot be inferred from (5). Nor does the estimate of the anchored tail of (2) bound the short anchored sum with tenth derivatives. These two signed quantities together still need a subvolume upper at logarithmic time.

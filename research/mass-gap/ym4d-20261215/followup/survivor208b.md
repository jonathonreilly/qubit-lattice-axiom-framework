# SV208b. Where a normalized Wilson state can survive after a wait

26 December 2026 UTC. Working argument on the ordinary isotropic four-dimensional Wilson SU(2) model of [TM138](tails138.md) and [TB208b](tube208b.md). This uses TM138 (1) for the prices under the original law, and the elementary paired-sign construction of TB208b §§3,6–8. It does not require its rectangle input. We prove a bound on the residual after observing walls. A common signal carried by the walls remains possible.

## 1. Geometry and claims

Use probability Haar, plaquette cost $\beta |1-U_p|^2/2$ in unit quaternions, $\beta\ge1$, both spatial halves, all temporal links and the actual Perron divisor. On the stationary infinite-time cylinder at **finite** spatial side $s$ write $P$ for the positive self-adjoint transfer in the stationary row law $\pi$, obtained by Perron conjugation. Let $X_j$ denote the full spatial row at time $j$. For any real unit $v\in L^2(\pi)$ put
$$
 \epsilon_h(v)=1-\langle v,P^h v\rangle
               =\tfrac12 E(v(X_h)-v(X_0))^2.
$$
There is no amplitude, support, smoothness or lower overlap hypothesis. This includes every nonzero input normalized **after** any prior number of transfer steps, with no charge for that wait. The constants below are absolute.

Take a cubic grid of mesh $r+1$ dividing $s$, $r\ge2$, $s\ge4(r+1)$, $M=(s/(r+1))^3$. In each closed cell $\{0,\ldots,r+1\}^3$ the private spatial links have at least one endpoint in $\{1,\ldots,r\}^3$. The private temporal links are those based there. The remaining links are the grid wall. There are $E_r=3(r+1)r^2$ private spatial links per cell and row. Each face meets at most one private cell. Take integer $n\ge\beta$, the clean buffers $[-n,0]$ and $[0,n]$, and $W$ the grid walls through both buffers, including both outer spatial wall rows. No auxiliary display is needed for these claims. All wall values in this note are raw, with probability understood under the stationary law.

For a cell and a buffer, sum the action of all faces in that closed cell and buffer, including both spatial end rows and wall faces. Call a cell good when on **each** buffer there exists a filling of the private variables (including its end rows) with action at most $A n r^3$. The two fillings may differ. Here $A$ is sufficiently large and fixed. This is determined by $W$ alone, by continuity and compact minimization. For every specified cell the failure probability is $\le C e^{-cnr^3}$. Let $W^+$ include $W$ and the central private spatial links of every bad cell. Use $W_\infty^+$ for the same augmentation of the grid walls through all times. There are no unrecorded failure deletions.

For
$$
                   n\ge C_0\exp(C_0 r^6)
$$
we obtain the following estimates.

* For $D=W_\infty^+$ there is an absolute $C$ such that for **all** spatial sides as above,
$$
             E\operatorname{Var}(v(X_0)\mid D)\le C\epsilon_n(v).   \tag{1}
$$
* For the finite observation $D=W^+$ the same bound holds when
$$
                 M\exp[-c n e^{-C r^6}]\le c_0.                   \tag{2}
$$
* Under (2), for the unaugmented finite walls,
$$
 E\operatorname{Var}(v(X_0)\mid W)
       \le C\epsilon_{4n}(v)+CM e^{-cnr^3}.                         \tag{3}
$$
More precisely the probability of any bad cell under the path law tilted by $|v(X_0)|^2$ is at most $C\epsilon_{4n}(v)+CM e^{-cnr^3}$. For the mean fraction of such cells the same upper holds with $M$ replaced by one, even without (2).

The infinite observation in (1) is intentional. Formula (3) has no extra link readings and needs the stated aspect. None of the formulas proves a contraction for the wall component.

## 2. A charged buffer for every pinned exterior

Fix the wall of a good cell on one buffer of $n$ steps and fix **arbitrary** spatial end rows. The conditional law of the private links is the Wilson law with these pins, even if the rest of the path outside the buffer has been specified. Denote its full cell action, including the constant face costs used in the definition, by $S$. Then
$$
         E[\exp(S/2)\mid \text{wall and exterior}]
                    \le\exp(C_A n r^3).                              \tag{4}
$$
This estimate does not use any probability comparison between upper and lower row pins.

Use temporal gauge from the left, identity on the boundary and at both spatial endpoints. All private temporal links except those in the last step become identity. Conditional on the first $n-1$ sets of transports the spatial changes are Haar translations at free rows, and the last transports are Haar translated too. The action is unchanged and the discarded coordinates integrate to one. Apply this also to a low-action witness, using its own transports.

For the denominator restrict every one of the $(n-1)E_r$ free spatial links to a chordal ball of radius $\beta^{-1/2}$ around the framed witness. On faces away from the end rows and last step, chord subadditivity and the triangle inequality bound the actual action by twice the witness action plus an absolute constant per face. All faces meeting a changed end row or the last step cost at most $C\beta r^3$ in total. Leave the last transports unrestricted. Thus the denominator in temporal gauge is at least
$$
         (c\beta^{-3/2})^{(n-1)E_r}
              \exp[-C_A n r^3-C\beta r^3].
$$
The ball volume follows from the three-sphere area element. For the numerator at half coupling keep just the first $n-1$ temporal layers of plaquettes at private spatial edges. Integrate the spatial rows backwards. Each newly integrated link occurs in its own retained plaquette against a fixed unit quaternion once later layers have been integrated, including at a boundary vertex with given transport. The one-link integral is at most $C\beta^{-3/2}$ by the same area element. Hence the numerator is at most $(C\beta^{-3/2})^{(n-1)E_r}$. The powers cancel and $n\ge\beta$ gives (4). Endpoints of an adjacent buffer, records outside, or a common wall over extra times do not change the proof.

## 3. Opposite signs through a good cell

Use two independent completions given the wall data of interest, and at every privately switched time use the following spatial coordinate frame. At vertex $(x,y,z)$ in the interior set $g$ equal to the straight axial transport from $(0,y,z)$ to this vertex. At the boundary take identity. Keep the raw spatial links, changing the private temporal links to $g_t U^0_t g_{t+1}^{-1}$ as in TB208b §3. Write $V_e=g_x U_e g_y^{-1}$ with $x,y$ now denoting endpoints. The two replicas have the same wall. At any row
$$
 \sum_{e\text{ private}}|V_e^{(1)}-V_e^{(2)}|^2
    \le C r^3\sum_{l=1,2}\sum_{p\text{ spatial in cell}}|1-U_p^{(l)}|^2 .
                                                                    \tag{5}
$$
Here is the count. Axial links other than the last ones become identity. Compare a transverse link to its base edge at axial position zero transported along the two axial rails. After the gauge change the interior rails disappear and any boundary rail is fixed by the wall. The error is at most the sum of the $\le r$ plaquette chords in that strip. Each such face occurs for at most $r$ endpoints in its transverse family. For a final axial link at transverse location $(y,z)$ the transformed variable is an entire axial line product. Compare to the parallel line at $(0,z)$, joining their ends on the two boundary faces. All three comparison runs are in the wall. Each rectangle uses at most $(r+1)r$ faces, and each face enters for at most $r$ choices of the terminal $y$ at this $z$. Peeling rows of plaquettes gives the sum of their chords by bi-invariance. Cauchy and the two common wall comparisons give (5).

Use all $n$ temporal interfaces on each side of the spatial row at time zero. The central observable is on spatial links only. The target row $X_n$ is in the outer block. The earlier block owns the transformed temporal links on an interface, and both tested spatial rows remain raw. No raw temporal link straddling a switch is tested. In the stationary law one may first use a long ordinary circle, or condition outside a larger finite segment with the central and outer rows inside. Only the two replicas' **entire outer blocks** are exchanged, including exterior data and temporal links before the first candidate. Their paired boundary masses are invariant under this exchange. In infinite time this follows as well by the ordinary conditional law of the finite buffers given the exterior, leaving the two exterior marginals as product reference. Conditioned walls couple no private cells within the finite buffers.

For a switched good cell $i$ let $S_i^K$ be the sum of the magnitudes of its paired Ising couplings on both arcs, as defined by the aligned versus crossed products in TB208b §3. The triangle estimate there and (5) give
$$
         S_i^K\le C r^3\sum_{l=1,2}(S_{i,-}^{(l)}+S_{i,+}^{(l)}).
$$
For a specified subset $I$ of good cells, (4) implies
$$
 E\left[\exp\left({c\over r^3}\sum_{i\in I}S_i^K\right)
                         \mid D\right]\le\exp(C n r^3|I|) .          \tag{6}
$$
Indeed further condition on the spatial rows at $-n,0,n$ and all exterior data. The remaining private integrals on the selected buffers factor. Such conditioning is used only to bound the moment **after** establishing the sign law with no conditioned private endpoint in a switched cell. The same proof applies if $D$ contains the central variables in bad cells, which are held out of the switches.

For clarity, on a single cycle of signs the conditional correlation of the central and outer signs, given unordered block pairs, is
$\theta_i=(p_i+q_i)/(1+p_iq_i)$, with $p_i,q_i$ the products of the signed $\tanh K_t$ along its two arcs. This follows by expanding the two possible matchings at each edge of the cycle. The magnitude is at most $|p_i|+|q_i|$. A box with $S_i^K\le A' n r^6$ has $|\theta_i|\le 2\exp[-cn e^{-C r^6}]$ by counting the at least $n/2$ moderately priced switches on each arc, increasing constants. At every array
$$
           (1-|\theta_i|)^{-1}\le\exp(2 S_i^K/n)
$$
by adding hyperbolic angles and comparing each product with its smallest factor in modulus. By (6) the event that all boxes in $I$ exceed their thresholds has conditional probability $\le\exp(-cn r^3 |I|)$, taking $A'$ large. Its cost even multiplied by $\prod_{i\in I}4/(1-|\theta_i|)$ is at most $\exp(-c' n r^3 |I|)$ by Cauchy and (6), since the square of the exponential product has moment at most $\exp(C r^6 |I|)$ by Jensen when $n\ge C r^3$.

## 4. Tensorization and the full state

First use $D=W^+$. Switch only the good cells. All bad-cell variables not already fixed may be placed together in the exterior block. Conditional on unordered pairs, the good central signs are independent given the common exterior sign, with means $\pm\theta_i$. Using replica one for the central data and replica two for the outer data realizes their product given $D$. The likelihood-square comparison of [TB208b §8](tube208b.md) therefore bounds their conditional chi-square by
$$
 E\left[\prod_{i\text{ good}}
         (1+4\theta_i^2/(1-\theta_i^2))-1\mid D\right]
   \le \exp\{CM\exp[-cn e^{-C r^6}]\}-1 .                          \tag{7}
$$
Indeed the product is the squared likelihood integral under the reversed exterior sign. Projection to actual data decreases it by Jensen. To obtain the upper bound expand into subsets, then expand each subset according to which couplings exceeded the preceding threshold. The exceptional subset costs the last estimate in §3. On its complement $|\theta_i|\le1/2$ by the lower bound on $n$, giving a factor $C\exp[-cn e^{-Cr^6}]$ for each remaining index. This yields (7) by the binomial formula. In particular (2) makes the conditional maximal correlation of the two rows at most $1/2$, uniformly over the observed data: test the density difference against two centered normalized functions under the conditional product. If there is no good cell the central row is known.

For $D=W_\infty^+$, the private tube histories across cells are conditionally independent. Here this assertion follows at each fixed finite $s,r,\beta$. Fix the walls forever, first conditioning also on the exterior of $[-J,J]$. Inside, the transfer between private spatial rows of a single cell integrates its temporal transports and has density between $e^{-C\beta r^3}$ and one after omitting wall constants. Include the spatial multiplier of the arrival row. A forward transition with any fixed later endpoint and the intervening positive future weight therefore minorizes a common probability measure by $e^{-C\beta r^3}$, using that future weight normalized. This remains true at the last free row using the fixed terminal kernel in the future weight. Iterating contracts variation by $(1-e^{-C\beta r^3})$ per step. The same argument in reverse controls a change of the right endpoint. Hence the joint law of a fixed interior pair of rows becomes insensitive to both endpoints as $J$ grows, for each fixed wall. Finite-buffer products converge to a product even after mixing the exterior endpoints: the total discrepancy on a fixed finite array is bounded by the sum of these vanishing bounds. This proves the conditional product statement needed here. Revealing the bad central data, selected by the wall, preserves the product.

Apply the one-cell argument of (7) to every good tube with its entire wall given, leaving that tube's outer variables free. It bounds each conditional maximal correlation by $1/2$. Bad tubes have known central values. For a product law the conditional expectation operator on row functions is the tensor product of the individual ones. Split each space into constants and their orthogonal complement. Every nonconstant tensor summand contains a centered factor, so the operator norm on their orthogonal sum is at most $1/2$ **independently of the number of tubes**. Thus (1) needs no restriction (2).

Finally set $F=v(X_0)$, $H=v(X_n)$. Conditional maximal correlation at most $1/2$ implies
$$
 E[(F-H)^2\mid D]\ge\tfrac12
       (\operatorname{Var}(F\mid D)+\operatorname{Var}(H\mid D)).
$$
Taking expectations proves (1) and its finite counterpart. In fact this conditional comparison applies to any two square-integrable row functions, with the actual conditional norms, so rare directions are included.

## 5. Removing the extra readings at a controlled aspect

Here is a price for a bad cell under the **square** of an arbitrary state. First, under ordinary stationarity, (1) of [TM138](tails138.md) at $u=1/4$ and Markov bound the probability that the action of one actual filling exceeds $A n r^3$ by $e^{-c n r^3}$ after increasing $A$. This proves the ordinary price since an actual filling is admissible.

For the state-dependent price use the long segment $[-2n,2n]$. Denote by $S^*$ the sum of the indicated cell faces on all these steps, with half spatial weight at the two ends and full inside. Let $T'$ be the one-step transfer weakening these same cell couplings, both spatial and temporal, by the factor $1-u$ with $u=1/4$. Keep all constants in the action. Then
$$
       \|T'\|/\|T\|\le e^{C r^3}.                                  \tag{8}
$$
Indeed apply TM138 on the ordinary torus to the repeated set, take the $j$th root of the ratio of traces of powers and send the even time length $j$ to infinity at fixed side. The modified transfer is still compact symmetric with a positive kernel and positive semidefinite by the link crossing expansion and gauge projection. Its spatial halves match. The constants in (8) are independent of $s$ even though the individual Perron values are not.

Writing $\Omega$ for the unit Perron vector, the stationary path formula thus gives
$$
 E[|v(X_{-2n}) v(X_{2n})|e^{u S^*}]
 =\langle |v|\Omega,(T'/\|T\|)^{4n}|v|\Omega\rangle
 \le e^{C n r^3}.
$$
For any set of $J$ cells, the event $A_J$ that one is bad implies an actual filling exceeds the threshold on at least one cell. Dominate by the corresponding union and apply the last bound separately, choosing the threshold constant $A$ accordingly. This bounds $E[1_{A_J}|v(X_{-2n})v(X_{2n})|]$ by $C J e^{-cnr^3}$. For real $a,b,c$, averaging $a^2\le2(a-b)^2+2b^2$ and its partner with $c$ gives $a^2\le(a-b)^2+(a-c)^2+2|bc|+(b-c)^2$. With $a=v(X_0)$, $b=v(X_{-2n})$, $c=v(X_{2n})$ this yields
$$
               E[1_{A_J}|v(X_0)|^2]
                 \le C\epsilon_{4n}(v)+C J e^{-cnr^3},             \tag{9}
$$
by positivity and stationarity. The displacement cost occurs once, after the union. Apply with all cells and separately one cell at a time.

On $A_M^c$ the records $W,W^+$ agree, and $A_M$ itself is $W$-measurable. On $A_M$ use the predictor zero. The optimal squared error given $W$ therefore costs at most the finite-wall result plus (9), proving (3).

## 6. Orders and adverse cases

For $\beta(m)\asymp\log m$ take $r+1$ the largest power of two at most $(c_*\log m)^{1/6}$ with $c_*$ sufficiently small. Take $n=\lceil h m\rceil$ for any fixed $h>0$. For all large $m$, (1) holds on every admissible side. Equation (3) holds for example when $\log s=o(\sqrt m)$. For $n$ comparable to $m\log L$, $s=mL$ dyadic and $L\to\infty$ first at each sufficiently large $m$, (2) also holds. In this last regime the error in (3) uses the **longer** loss $\epsilon_{4n}$, which need not follow uniformly from smallness of any one fixed-physical-time loss. At $n$ proportional to $m$ the latter does suffice, since $1-x^k\le k(1-x)$ on $[0,1]$. For the finite-wall comparison (7) only, extra local displays as in TB208b can be retained off the clean buffers. Enlarge the center or outer blocks to contain their entire supports. Include the starting frames of wall vertices, preserve whole likelihoods and, in bad cells, disclose the entire tested central block. The proof of (4) then still uses unobserved private buffers. The stationary state-dependent price (9) here is for raw row functions.

A common static binary label on every wall and both rows would pass (1) with zero loss. A product of independent tube channels with a single poorly mixing tube illustrates why a mean bad fraction alone cannot justify omitting its exact reading for a normalized test concentrated there. These are controls outside Wilson theory. The estimates do not prove a lower on the remaining wall component, a mass gap or vacuum simplicity.

**Checks.** The [finite diagnostic](survivor208b.py) tests transfer normalization, the product conditional comparison and the obstruction from a rare exceptional component. It does not prove the required analytic estimates or verify TM138. Working proof, independent review open.

In the finite weighted-transfer test the first candidate vector had squared stationary norm $8/5$. The diagnostic rejected it. The replacement $(11/5,-1/5)$ has exact norm one and the corrected tests passed.

# LM173i. Keep the loop signal past the old motion scale

22 December 2026 UTC. OpenAI Codex. Working proof, independent verification open. Take the full finite law, $\epsilon,K,J$ and torus sizes of [JM173i](adapt173i.md). Keep exactly the three-vector $Q$ in [LM152i (6)–(8)](motion152i.md), with the dyadic paths there. The new ingredient is a comparison in the **fourth** direction inside an estimate of a three-dimensional reading. The reading itself still uses only one spatial row.

## 1. Bounds

In temporal gauge on any proper interval of length $l$ one has
$$
                      E|Q(X_l)-Q(X_0)|^2\le C l/J.                 \tag{1}
$$
Let $\mathcal D_\alpha$ be the full extension in JM, including the factor $\epsilon/J$, with $r=J$. Use the gauge of the original interval and compare colors using that fixed frame. On the positive side $0\le l\le J$,
$$
 \left\|\mathcal D_\alpha Q(X_l)-(1-l/J){\bf e}_\alpha\right\|_2=o(1),
 \qquad
 |D_\alpha Q(X_0)|\le C .                                          \tag{2}
$$
In (2) the derivative is on the row word at fixed gauge, with no derivative of a temporal path. In particular for a radial scalar function of $Q$ it computes the ordinary derivative before any gauge fixing.

We use the one-crossing polynomial inequality LM (3), the word bound LM (4), and the straight and detour estimates in [FM171i §§1–2](moment171i.md). As explained in JM §2 these particular proofs work in the present range. For the original frame bounds JM uses their fourth-moment estimates. Here only second norms are needed.

## 2. First average the root of the inner loop in a new direction

Recall that $C_z$ in LM is an average of imaginary parts of translated side-$J$ squares in plane 13, brought back by a two-dimensional dyadic connector. Put $A_z=C_z-\operatorname{Ad}_{[z,z+Je_2]}C_{z+Je_2}$. The original bound $\|A_z\|_2\le C\epsilon\sqrt J$ makes the outer connector too expensive. We show
$$
                       E|A_z|^2\le C\epsilon^2 J^{1-1/20}.           \tag{3}
$$

Let $h=\lfloor J^{1/20}\rfloor$. Write $\bar C_z$ for the average over $0\le i<h$ of $C_{z+i e_4}$ brought back along the straight length-$i$ connector, where 4 denotes time. By LM (3) applied in direction 4,
$$
                   \|C_z-\bar C_z\|_2\le C\epsilon\sqrt h .
$$
Indeed the squared first derivative sum of $C_z$ has expectation at most $C(1+\epsilon^2 J^{3/2}\log(2J))$, by retaining the imaginary loop when a connector is differentiated as in LM §3. The sum over orders at least two in the crossing bound is at most $C\epsilon^4 J\log(2J)$. The two estimates also apply at $z+Je_2$.

Now apply the same one-crossing inequality in direction 2 to $\bar C_z$. It is a polynomial on the transverse row in directions 1, 3, 4. Differentiated square edges have squared loads summing to $C/h$ at most since the copies at distinct fourth coordinates are disjoint. The other terms of the first derivative retain the small imaginary square and have expected squared norm at most $C\epsilon^2 J^{3/2}(h+\log(2J))$, by their total squared loads. The total higher-order crossing cost is at most $C\epsilon^4J(h+\log(2J))$ by LM (4). Both extra costs are absorbed by the leading $C\epsilon^2/h$ in the crossing estimate. Thus
$$
 \|\bar C_z-\operatorname{Ad}_{[z,z+Je_2]}\bar C_{z+Je_2}\|_2
                         \le C\epsilon\sqrt{J/h}.
$$
Taking the triangle inequality already proves (3). There is no replacement of the long 2-connector by its translates. In both applications the norm of the open-path difference is gauge invariant, so the two choices of temporal direction are consistent on the original torus.

## 3. Overlap of two outer paths

Use $\epsilon Q=\operatorname{avg}_z\operatorname{Ad}_{W_z} A_z$ in the three-dimensional spatial row. A derivative of the outer connector in its polynomial extension keeps $A_z$ by linearity. Its squared load sum is bounded by LM (6). The inner words have squared load sum $O(1/J)$ by translation over $z$ as in LM after (8). Thus
$$
 E\|\partial(\epsilon Q)\|_{\rm HS}^2
               \le C(J^{-1}+\epsilon^2 J^{1-1/20})\le C/J .
$$

For the second derivative and higher it matters that **two** edges must match. Sample two independent words from the absolute-weight list (normalized to probability). Count their common edge occurrences with multiplicity, ignoring orientation, by $L$. Then $EL=O(1)$ and
$$
                              E L^2\le C\sqrt J.                     \tag{4}
$$
Indeed split each list of occurrences after the outer dyadic stages through size $\sqrt J$, including both traversals of those stages. There are at most $C\sqrt J$ early occurrences, all edge multiplicities bounded. Matches involving an early occurrence contribute $O(\sqrt J)$ to the second moment by the first moment. For matches with both occurrences late, the squared load sum is at most $C/\sqrt J$. At dyadic scale $a>\sqrt J$ each connector edge has probability at most $C/a^2$ and the total load is $O(a)$ by LM (6). Sum the square roots of these bounds on the squared load sums and include the inner terms. Thus the expected late count is $O(1/\sqrt J)$, and its maximum is $O(J)$. This gives (4).

In degree $k\ge2$, expanding the squared derivative norm as in LM (4) now costs at most $C^k E L^k\le C^k J^{k-2}\sqrt J$ at unit inputs. Consequently the full higher-order contribution for $\epsilon Q$ in a single step is at most $C\epsilon^4\sqrt J\le C\epsilon^2/J$. Applying LM (3) proves (1).

## 4. Response

At row zero the LM §4 insertion calculation applies unchanged, with error $C\epsilon J^{3/4}$. Concretely only the first side of the undisplaced square is active among square sides, with mask one. Transporting the insertions to the root changes the common color in second norm by $O(\epsilon J^{3/4})$ by dyadic sorting and rectangle comparison. A differentiated connector retains the imaginary square, at most that same order in second norm. The deterministic bound follows by word length. On row $l$ the same calculation with the **original** LM axes gives the tapered answer, comparing the root frames via the original straight temporal line. Gauge fixing that line in the calculation leaves both radial functions and their derivatives unchanged. By JM §3 the change in any direction-1 velocity in units $\epsilon/J$ has second norm at most $C\epsilon K$. On the other links the added velocities in those units cost at most $C\epsilon K^2$ in second norm. Summing along $O(J)$ occurrences and restoring the factor $1/\epsilon$ of $Q$ gives $O(\epsilon K^2)$ in addition to the sorting error. This proves (2) uniformly. None of these estimates controls long times by a free-field approximation.

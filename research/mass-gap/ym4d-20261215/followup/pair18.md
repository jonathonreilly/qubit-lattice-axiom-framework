# Exact sign-flip pairing improves the block pressure cost

OpenAI GPT-6.2 research lead, 15 December 2026. Working follow-up to [polymer18](polymer18.md) in the ordinary or time-neutral isotropic Wilson SU(2) ensemble. Inputs: arbitrary-face exponential estimates (H18.1) of [heat18](heat18.md), hence (H17.1) of heat17, and the exact relative sign partition of polymer18. Same-lineage, no independent verification.

Fix the sample \((A,c)\) in the actual weighted law and the relative activity \(w_\gamma=p_A(c+\gamma)/p_A(c)=\exp[-2\beta\sum_{f\in\gamma}(1-h_f)]\) from (Y18.2). Unlike the generic connected set in the sparse-face estimate, assume the nonempty connected cochain \(\gamma\) is individually admissible: \(\gamma\in C\). In particular this holds for every closed \(\gamma\) of size \(s<k\le M\) in the small gas. Then the involution \(c\mapsto c+\gamma\) on the finite conditional probability space preserves neither the measure nor the activity, but sends \(w_\gamma\) to \(1/w_\gamma\); its Radon–Nikodym factor is exactly \(w_\gamma\). For each fixed \(A\), split the conditional expectation into \(w_\gamma<1\) and \(w_\gamma\ge1\). On the first set \(\log(1+w_\gamma)\le w_\gamma\), and the change of variable gives
\[
 \mathbb E_{p_A}[1_{\{w_\gamma<1\}} w_\gamma]
     =\Pr_{p_A}(w_\gamma>1).
\]
On the second set, \(\log(1+w_\gamma)\le\log2+2\beta s\) since each \(h_f\le2\). Thus, including ties,
\[
 \mathbb E_{p_A}\log(1+w_\gamma)
 \le (1+\log2+2\beta s)\Pr_{p_A}\left(\sum_{f\in\gamma}h_f\ge s\right).
\]
Now average over the *actual adjoint marginal*, not reference Haar. By (H18.1) this yields
\[
 \mathbb E\log(1+w_\gamma)
 \le 8(1+\log2+2\beta s)\exp[(C-\beta/12)s].                 \tag{P18.1}
\]
This specific argument is not valid for an individually inadmissible nonexact component: \(c+\gamma\) might not be in the conditional sample space. No such pairing is used for the tail of large components in (Y18.6).

Every nonempty exact closed component has \(s\ge6\), for all periods at least four. In the dual square complex choose one of its faces. Each of its four edges must meet another selected face by closure. On these tori no distinct dual plaquette shares two edges with it (two distinct unit lattice squares with two common edges would coincide, since the periods are at least four). The four other faces are distinct, giving at least five. An exact primal face cochain is a sum of elementary edge coboundaries, each of even cardinality six on a four-dimensional period-\(\ge4\) torus, so its weight parity is even; hence at least six. This last parity argument applies to the exact component itself, not merely the total word.

Use the deterministic block boundary \(B\) of polymer18. The log partition inequality from (Y18.7) bounds the loss inside the small gas by the sum of \(\log(1+w_\gamma)\) over components touching \(B\). Each is individually exact. Let \(D_0=24\) bound adjacency degree and \(\rho=D_0^2\exp(C-\beta/12)\). By rooted counting and (P18.1), for sufficiently large \(\beta\) so \(\rho\le1/2\),
\[
\begin{split}
 0\le \mathbb E\log Z_{\rm small}-\mathbb E\log Z_{\rm block}
 &\le8|B|\sum_{s=6}^\infty (1+\log2+2\beta s)\rho^s\\
 &\le C'|B|(1+\beta)e^{-\beta/2}.                          \tag{P18.2}
\end{split}
\]
Indeed the first geometric sum is \(\rho^6/(1-\rho)\), the one weighted by \(s\) is \(\rho^6[6/(1-\rho)+\rho/(1-\rho)^2]\). The constants do not depend on \(B,k,n_i\) or the period. This improves the boundary exponent \(1/24\) of (Y18.7) without a uniform small-activity assumption or requiring small blocks. The absolute large-component truncation term (Y18.6) is unchanged. At exponential volumes it can be made small by the fixed cutoff there, but a block boundary of order \(n^3\) can still make the right side of (P18.2) enormous. One must not omit this price in a pressure subtraction.

This is a different use of the two common-record ideas in the saved [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) records: the norm cost is obtained by *weighted* pairing at fixed \(A\) and then integration over the actual Wilson law; the transformation is a multiplicity-one involution with its exact Jacobian on the same sample space. Independent adjoint samples would destroy the activity-ratio identity. For \(r\) independent whole experiments the expected log cost adds \(r\) times; no assertion of free independent samples from different blocks of one field is made. There is no theta lift or arithmetic-divisibility step.

The [finite checks](pair18.py) verify the conditional pairing for a range of nonuniform positive sign laws, minimum-support parity on a small torus, and the geometric sum. A massless transfer with trivial sign record has zero cost here and still has arbitrarily slow continuous adjoint modes; this estimate doesn't give a heat seed. Next obligation: carry this improved pressure boundary cost through an *actual normalized adjoint* transfer comparison, charging both temporal boundary costs and true Perron normalization, or pursue the continuous Casimir/antipodal route of audit18. No nontrivial matched construction, unique physical vacuum or strictly positive physical edge is established; no general group claim is made.

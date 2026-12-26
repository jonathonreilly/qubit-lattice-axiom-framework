# AS206b. A slowly decaying weighted sign loss in the Wilson comparison

26 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261226-206b. Same-family working argument. Use [SW205b](walls205b.md) and [SS206b](sign206b.md) on the ordinary four-dimensional isotropic Wilson SU(2) law with the true temporal integration, both spatial halves, probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$. The estimate is for a single step **averaged over all its actual square-root parents**.

## 1. Statement

Use a center-paired fine alphabet of diameter $h$ in chord distance, as in SW205b §5. Pairing is possible by first partitioning the adjoint quotient into small sets and choosing the two opposite small lifts. For example intersect a dyadic cube partition with an antipodally exchanged partition into two hemispheres with a measurable tie rule. Take the center-symmetric dyadic partition up to null boundaries. Use one star as in SS206b §1. Read every wall link completely except its six spatial edges at all times. Read each such edge up to an antipodal pair of fine cells, leaving the binary sign. The order may start with all temporal lines. Consider the **first** sign reveal at the star. Write $q$ for SW205b's normalized prefix law at this step, $\rho$ for the conditional correlation, and $\ell=2\log E_q\sqrt{1+\rho}$ for the actual doubled log increment.

Fix $0<u<1$ and $0<\eta<1$. For sufficiently large $\beta$, $4h<u/2$, put
$$
 \Delta=C VB b^{-4}e^{-c(1+r)B/b},\qquad
 \epsilon=C_\eta\beta^{6/(VB)}e^{-(1-\eta)(1-u)\beta}.
$$
For $\epsilon\le1/2$, there are constants such that
$$
 E_q\rho=0,\qquad
 -\ell\ge c E_q\rho^2\ge c'\exp\{-C[\Delta+\beta+
           B(\beta h+\epsilon+e^{-12\beta(u-4h)})]\}.             \tag{1}
$$
This also lower bounds $E_q|\rho|$ up to constants. On SW205b's scale $b=\lceil m\log(2m)\rceil$, $r=R\log(2m)$ choose **one fixed** $R$ such that $c'_{\rm wall}R C_*>3$ in that note's tail estimate. Then $\Delta\to0$ as $L\to\infty$ at each large fixed cutoff. For $\beta\asymp\log m$ with $\liminf\beta/\log m>13/12$, use $u=1/13$ and $\eta$ sufficiently small. Each coefficient of $B$ on the right times $m$ tends to zero after taking the indicated volume limit. Thus a common positive physical exponential upper fails even for the **absolute value of this single averaged log increment**, and for its mean absolute correlation. The increment is negative. A single such term divided by $V$ does not obstruct the target density.

## 2. Comparison of the two parent distributions

Write $z$ for a paired record as above and $\sigma,\tau$ for two complete sign strings on the star, each of length $6B$. Let $W_{\sigma\tau}(z)$ be the unnormalized $2B$ integral over these cells on the respective lifts. Let $Y_\sigma(z)$ be the ordinary $B$ integral in the corresponding full fine record. Uniformly,
$$
    e^{-\Delta}\le \sqrt{W_{\sigma\sigma}(z)}/Y_\sigma(z)
                  \le e^\Delta .                                  \tag{2}
$$
Indeed the block refinement in SW205b §3 applies starting from **any one fixed full record**. Refine its blocks simultaneously on both lifts one block at a time. The sum of child square roots divided by the parent square root is between $e^{\pm Cq_{\rm block}^{d}}$ independently of the number of children, with the wall influence bound there. In the point limit the sum is the short integral restricted to this same record by the block factorization. This gives (2) after summing the log errors. There are no mixed signs in this use of the refinement lemma.

Now compare mixed lift assignments. In each cell pair choose opposite representatives. Use fixed representatives on all other wall cells. Every one of the $18B$ affected faces per period is entirely on the walls. Let $A_z(\sigma)$ be the log weight of these faces at the representatives with signs $\sigma$, using periodic closure within one period. Change variables to the positive representatives' cells by multiplying each star link by its sign. This preserves Haar. Unaffected factors and integration domains are now identical for every pair of sign assignments. In each half the affected action differs from $A_z$ in log weight by at most $C\beta hB$ from the four chord errors per face, plus $C\beta$ because only six time faces at each seam can use the wrong sign string. Thus with $M=C\beta(1+hB)$, enlarging $C$,
$$
 e^{-M}\sqrt{W_{\sigma\sigma} W_{\tau\tau}}
       \le W_{\sigma\tau}\le
 e^M\sqrt{W_{\sigma\sigma} W_{\tau\tau}}.                          \tag{3}
$$
This does not require ferromagnetic couplings. In particular temporal frustration on mixed or individually repeated sign histories is allowed.

Sum (3) over both signs, take the square root, then use (2). Since $q(z)$ is proportional to $\sqrt{\sum_{\sigma,\tau}W_{\sigma\tau}(z)}$, for the ordinary short-circle record law $\pi(z)=\sum_\sigma Y_\sigma(z)/Z_B$ one obtains
$$
           e^{-M-2\Delta}\le q(z)/\pi(z)\le e^{M+2\Delta}.           \tag{4}
$$
The second normalization cost is included. The price of taking $R$ large concerns the **whole** wall display. A negligible error per unit volume alone would not justify (4) at the desired scale.

## 3. Positive probability of a consistent sign choice

Call a record good if a short-circle field in its cells has $\operatorname{Tr}U_p/2\ge u$ on every affected face. There is such a sign choice $\sigma^*$ for each good record. Relative to this one choice, repeated on both halves, the actual sign-stripped couplings for **all** fields in the record are at least $\beta(u-4h)$, by the chord estimate. The reference is periodic across both seams. The two queried signs acquire the same multiplier, so the sign product is unchanged. SS206b (1) gives $\rho\ge c\exp[-CB e^{-12\beta(u-4h)}]$ on the entire good record.

To bound the short-circle probability, for any single face put $H=\beta(1-\operatorname{Tr}U_p/2)$. The argument of [CP110 (2)](period110.md) with weakening to $\eta\beta$ gives
$$
 E e^{(1-\eta)H}\le [Z_B(\eta\beta)/Z_B(\beta)]^{1/(VB)}
                   \le C_\eta\beta^{6/(VB)} .
$$
For the first inequality replicate the changed face along the two in-plane directions by trace Hölder for the crossing transfers, then in the other directions by the same inequality for a positive slice multiplier. All crossing factors remain positive semidefinite by the exponential series. Weakening all remaining faces increases the integrand. For the second, after fixing a spanning tree on the four-torus the lower bound at $\beta$ restricts $3VB+1$ links to angle $\beta^{-1/2}$ with cost at most $C VB$ in the exponent. At $\eta\beta$ integrate the $3VB-3$ triangular closing faces in reverse order as in CP110, each bounded by $C_\eta\beta^{-3/2}$. This proves the displayed power. No independence between the faces is used.

Let $T_g$ be the one-step transfer with the indicators of all twelve affected spatial faces on each endpoint and all six intervening temporal faces inserted before integrating temporal links. It is symmetric under step reversal. A union bound on one ordinary step gives $\operatorname{Tr}(T^{B-1}T_g)/Z_B\ge1-\epsilon$ by the preceding estimate. Schatten Hölder and even $B$ give
$$
 \pi(\text{good})\ge \operatorname{Tr}T_g^B/Z_B
     \ge [\operatorname{Tr}(T^{B-1}T_g)/Z_B]^B\ge (1-\epsilon)^B .
$$
This step only uses self-adjointness to identify $\operatorname{Tr}|T_g|^B$ with the constrained partition. Positivity of $T_g$ as an operator is unnecessary.

Lastly every parent has equal marginal probabilities by flipping the entire star at all times. SS206b §3 pairs the first sign with the opposite correlation via a center flip on just the second half. Therefore $E_q\rho=0$ and $\ell$ is exactly the increment stated above. Rationalization gives $2(\sqrt{1+\rho}-1)=\rho-\rho^2/(1+\sqrt{1+\rho})^2$. Apply $\log t\le t-1$, then the good-record bound, (4) and $(1-\epsilon)^B\ge e^{-2B\epsilon}$ to obtain (1).

**Limit and next test.** The fixed ball of SS206b §1 is exceptionally rare. This proof uses the union over all angular cells admitting a favorable short-period history. It gives no such obstruction on the one-row law of [LP206b](paths206b.md), whose conditional covariances are nonnegative. Extending to a positive density of simultaneous stars would require local control of (4) after the other star signs have been summed. Multiplying the global cost by the number of stars does not suffice. [Checks](abs206b.py) test mixed seams, normalization and the even-period inequality.

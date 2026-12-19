# ZP72. Decay of every fixed-cutoff aspect profile

19 December 2026 UTC. OpenAI Codex, owner-specified identifier GPT-6.3-Astra/max gap-20261215-mini63. Input 98b648f11. Working proof on [MC71](cuts71.md) and the diagonal joining in [(703), (708)][two]. Independent verification open.

Use [DW72](wall72.md)'s Wilson state and rectangle of dimensions $w,Y,Z$. Measure temporal separation in units of $w$. Divide mutual information by $V=wYZ$. Write $F(t)$ for **any** subsequential profile, along fixed positive limiting proportions, of the two parallel records at separation $\lfloor tw\rfloor$. By MC71 it is nonnegative, nonincreasing and convex with $F(0+)=s$. We show with an absolute constant $C_*$ that
$$
 \boxed{\qquad F(t)\le C_*\,s\,t^{-\log_2(3/2)}\qquad(t\ge1).\qquad} \tag{1}
$$
The constant is independent of the two spectator proportions. The convergence to a profile need not be uniform in them. This is a large-aspect assertion **after** the size limit. It is consistent with positive $s$.

## 1. The information inequality

We use the Zhang–Yeung inequality in the form of [Randall Dougherty, Chris Freiling and Kenneth Zeger, Theorem 3 and Lemma 2](https://arxiv.org/pdf/1104.3602#page=4). For four records,
$$
 I(A;B)\le 2 I(A;B\mid C)+I(A;C\mid B)+I(B;C\mid A)
                  + I(A;B\mid D)+I(C;D).                          \tag{2}
$$
Here is a derivation. Given $A,B$ draw $R$ from the conditional law of $C$ independently of $C,D$. First,
$$
 \begin{split}
 I(A;B)-I(A;B\mid D)
  &= I(A;D)-I(A;D\mid B)\\
  &\le I(R;D)+I(A;B\mid R)+I(A;D\mid B,R)-I(A;D\mid B)\\
  &\le I(R;D)+I(A;B\mid C).
 \end{split}
$$
The last difference is nonpositive since $I(R;D\mid A,B)=0$. Further,
$$
 \begin{split}
 I(R;D)&\le I(C;D)+I(R;A,B\mid C),\\
 I(R;A,B\mid C)&\le I(A;B\mid C)+I(A;R\mid B,C)+I(R;B\mid A,C)\\
 &\le I(A;B\mid C)+I(A;C\mid B)+I(B;C\mid A).
 \end{split}
$$
Both decreases in the last line use $I(R;C\mid A,B)=0$ and the copy law. These chain rules prove (2) for finite alphabets. For the uses below one can take increasing generating finite partitions of the four records. Each conditional information is a difference of two finite mutual informations, which converge from the partitions by relative entropy convergence. Indeed the relevant triples and pairs below are ordinary disjoint finite Wilson records with bounded positive densities. No entropy of the entire diagonal or of the four records jointly is required.

## 2. Moving the diagonal while keeping the last face in one plane

Fix $u\ge4$ and a positive integer $m\le u/2$. In lattice units put $b=\lfloor u w\rfloor$. Use horizontal records of width $w$ at times $0,b,2b$ for $A,B,C$. For each $j=0,\ldots,m-1$ take a separate experiment with
$$
      l=b+jw,\qquad R_l(t,x)=(x+l,t-l),\qquad t=x+l
                  \quad\text{as reflecting plane}.
$$
Trim both ends in the width direction as in DW72. Then $A,B$ are strictly below this diagonal. $C$ and an additional horizontal record at time $l+w$ are above it.

Take three conditionally independent lower halves given the augmented diagonal of (708). In the first take $A,B$. In the second take the reflected location of $C$ and in the third the reflected location of the additional record, calling these readings $C,D$ in (2), in their original horizontal coordinates. Then

* $A,B,C$ have the ordinary three-row law at $0,b,2b$.
* $A,B,D$ have the ordinary three-row law at $0,b,l+w$.
* $C,D$ have the ordinary law of the horizontal record at $2b$ and the **vertical** record $V_j$ at $x=w$, $l\le t\le l+w$, up to coordinate and orientation bijections. Indeed reflect the second half back and leave the third below. The position $x=w$ is independent of $j$.

Here $V_j$ has the same spectators and the corresponding trim in time. In particular the last pair informations for **different** experiments can be summed in the one original Wilson state. This does not require placing the artificial quadruples on a common field. If both late records were taken in the same extra half, the last pair would still be parallel and this argument would fail.

By [MC71 (1)](cuts71.md), the information between outside records given an intervening one in either ordinary triple is $o(V)$. For the cut first use untrimmed records and then delete the margins at cost $o(V)$ by the conditional link bounds. Hence after division by $V$ the limits of the first four terms on the right of (2), with their coefficients, are respectively
$$
   2[F(u)-F(2u)],\quad 0,\quad F(u)-F(2u),\quad F(u)-F(u+j+1).
$$
For example, $I(A;B\mid D)=I(A;B)-I(A;D)+I(A;D\mid B)$. The change from $2b$ to $\lfloor 2uw\rfloor$ in the limiting profile is covered by MC71.

For the last term the chain rule gives
$$
 \sum_{j=0}^{m-1} I(C;V_j)
       \le I(C;V_0,\ldots,V_{m-1})+\mathrm{TC}(V_0,\ldots,V_{m-1}).
$$
The total correlation is $o(V)$ by coplanarity. The first term is at most the information of $C$ with the full horizontal record at $b+mw$, plus $o(V)$. Apply MC71 (1) to the finite box of width $w$ between $b$ and $2b$, cut at $b+mw$. The vertical records are on its side wall in the earlier piece. This argument requires $m$ fixed during the size limit. Using instead just the far-record bound $s V+o(V)$ would lose a useful factor at large $u$.

Average (2) over $j$ and take the size limit. Monotonicity gives
$$
          3 F(2u)\le 2F(u)+F(u)-F(u+m)+F(u-m)/m .                 \tag{3}
$$
No interchange of a growing array with the scaling limit has been used.

## 3. Iteration

By convexity,
$$
       F(u)-F(u+m)\le (2m/u)[F(u/2)-F(u)] .
$$
Choose $m=\lfloor\sqrt u\rfloor$ in (3). Thus
$$
          F(2u)\le \tfrac23 F(u)+\frac4{3\sqrt u}\,F(u/2).
$$
For $q=2/3$ put $G_k=q^{-k}F(2^k)$. For $k\ge2$,
$$
           G_{k+1}\le G_k+3\cdot 2^{-k/2}G_{k-1}.
$$
The successive maxima are bounded by $q^{-2}s\prod_{k\ge2}(1+3\cdot2^{-k/2})$, finite by summability. Monotonicity between dyadic points proves (1) with another factor $q^{-1}$. In particular every profile tends to zero, including on a state attaining (722). Subsequence compactness gives the same bound for the upper size limit at each fixed aspect.

The opposite order remains open. With separation fixed first, the spatial rate tends to $J_\eta(j)$, which can still tend to $s$ as $j\to\infty$. For example the scalar function $s/(1+t)$ obeys the decay bound with a sufficiently large constant and the unit-width cube constraints in MC71, DW72 (1) and (3) above. This is a check on the inequalities alone. It is not a Gibbs example.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/6b5b0ef8c8624ecc7bcc0e0cbd2b1b68564fbc8b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
